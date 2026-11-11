#!/usr/bin/env python3
"""Independent weighted-law audit: no author-checker or study helper imports.

Local Fourier coefficients come from full truth tables. Output characters come
from deduplicated ambient restrictions rather than a span-coordinate solver.
These are synthetic algebra checks, not additional native study fixtures.
"""

import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
from pathlib import Path
import random


def chi(mask, word):
    return 1 - 2 * ((mask & word).bit_count() % 2)


def span(generators):
    result = {0}
    for value in generators:
        result |= {x ^ value for x in tuple(result)}
    return tuple(sorted(result))


def lookup(words, start, tail, width):
    value = words[start]
    for bit in range(width):
        if tail & (1 << bit):
            value ^= words[start + bit + 1]
    return value


def decode(word, output_bits, prefixes):
    matches = [i for i, prefix in enumerate(prefixes)
               if all(((word >> (output_bits - bit - 1)) & 1) == target
                      for bit, target in enumerate(prefix))]
    assert len(matches) == 1
    return matches[0]


def tv(left, right):
    return sum((abs(left.get(x, 0) - right.get(x, 0))
                for x in left.keys() | right.keys()), F(0)) / 2


def ceiling_sqrt(value, scale=10**15):
    # Independent minimal integer majorant, using a floor before the root.
    root = isqrt((value.numerator * scale * scale) // value.denominator)
    if root * root * value.denominator < value.numerator * scale * scale:
        root += 1
    result = F(root, scale)
    assert result * result >= value
    assert not root or F(root - 1, scale) ** 2 < value
    return result


def push(law, output_bits, prefixes):
    result = {v: F(0) for v in range(len(prefixes))}
    for word, mass in law.items():
        result[decode(word, output_bits, prefixes)] += mass
    return result


def state(words, weighted_rows, width, output_bits, prefixes, coverage):
    starts = len(words) - width
    total = sum(weighted_rows.values())
    assert total > 0
    law = {q: F(weight, total) for q, weight in weighted_rows.items() if weight}
    p = {s: sum((mass for (start, tail), mass in law.items() if start == s), F(0))
         for s in range(starts)}
    j = {(s, h): sum((mass * chi(h, tail) for (start, tail), mass in law.items()
                      if start == s), F(0))
         for s in range(starts) for h in range(1 << width)}
    raw = defaultdict(F)
    for (s, tail), mass in law.items():
        raw[lookup(words, s, tail, width)] += mass
    space = span(words)
    ideal = {word: F(1, len(space)) for word in space}
    geometry = defaultdict(F)
    for s in range(starts):
        for tail in range(1 << width):
            geometry[lookup(words, s, tail, width)] += p[s] / (1 << width)

    coefficients = {}
    for s in range(starts):
        outputs = [decode(lookup(words, s, tail, width), output_bits, prefixes)
                   for tail in range(1 << width)]
        for v, prefix in enumerate(prefixes):
            coeff = {h: sum((F(chi(h, tail), 1 << width)
                             for tail, observed in enumerate(outputs) if observed == v), F(0))
                     for h in range(1 << width)}
            coefficients[s, v] = {h: c for h, c in coeff.items() if c}

            # A second, coset-based calculation checks the stated rank formula.
            rows = [sum(((words[s + bit + 1] >> (output_bits - k - 1)) & 1) << bit
                        for bit in range(width)) for k in range(len(prefix))]
            rowspace = span(rows)
            satisfying = [tail for tail, observed in enumerate(outputs) if observed == v]
            if satisfying:
                representative = satisfying[0]
                expected = {h: F(chi(h, representative), len(rowspace)) for h in rowspace}
                assert coefficients[s, v] == expected
                coverage['consistent_affine_indicators'] += 1
                coverage['dependent_affine_indicators'] += len(rowspace) < (1 << len(rows))
            else:
                assert not coefficients[s, v]
                coverage['inconsistent_affine_indicators'] += 1
        for h in range(1 << width):
            assert sum(coefficients[s, v].get(h, 0) for v in range(len(prefixes))) == (h == 0)

    # Deduplicate ambient characters by their full restriction to the span.
    restrictions = {}
    for ambient in range(1 << output_bits):
        restrictions.setdefault(tuple(chi(ambient, word) for word in space), ambient)
    representatives = [a for restriction, a in restrictions.items() if any(x != 1 for x in restriction)]
    assert len(representatives) == len(space) - 1
    energy = residual_energy = decoder_envelope = F(0)
    for a in representatives:
        g = residual = F(0)
        for s in range(starts):
            h = sum(((a & words[s + bit + 1]).bit_count() % 2) << bit for bit in range(width))
            if h:
                residual += abs(j[s, h])
            else:
                g += chi(a, words[s]) * p[s]
        b = sum((mass * chi(a, word) for word, mass in raw.items()), F(0))
        assert g == sum((mass * chi(a, word) for word, mass in geometry.items()), F(0))
        assert abs(b - g) <= residual
        envelope = min(F(1), abs(g) + residual)
        energy += envelope ** 2
        residual_energy += residual ** 2
        for v in range(len(prefixes)):
            indicator_character = sum((F(chi(a, word), len(space)) for word in space
                                       if decode(word, output_bits, prefixes) == v), F(0))
            decoder_envelope += abs(indicator_character) * envelope / 2
    assert 4 * tv(raw, ideal) ** 2 <= energy
    assert 4 * tv(raw, geometry) ** 2 <= residual_energy
    raw_bound = min(1 - F(1, len(space)), ceiling_sqrt(energy) / 2,
                    tv(geometry, ideal) + ceiling_sqrt(residual_energy) / 2)
    actual_decoded = push(raw, output_bits, prefixes)
    ideal_decoded = push(ideal, output_bits, prefixes)
    decoder_bound = min(raw_bound, decoder_envelope)
    assert tv(actual_decoded, ideal_decoded) <= decoder_bound
    for v in actual_decoded:
        assert actual_decoded[v] == sum((c * j[s, h] for s in range(starts)
                                        for h, c in coefficients[s, v].items()), F(0))
    coverage['states'] += 1
    coverage['absent_starts'] += sum(not value for value in p.values())
    coverage['zero_rank_states'] += len(space) == 1
    return dict(c=coefficients, j=j, p=p, actual=actual_decoded, ideal=ideal_decoded,
                decoder_bound=decoder_bound, space=space)


def pair(before, after, shared, coverage):
    delta = defaultdict(F)
    features = {}
    for i, model in enumerate((before, after)):
        tag = 0 if shared else i
        sign = 2 * i - 1
        for key, value in model['j'].items():
            full = (tag,) + key
            if full in features:
                assert features[full] == value
            features[full] = value
        for (s, v), local in model['c'].items():
            for h, coefficient in local.items():
                delta[tag, s, h, v] += sign * coefficient
    leaves = tuple(before['ideal'])
    g = {v: before['ideal'][v] - after['ideal'][v] for v in leaves}
    for (tag, s, h, v), coefficient in delta.items():
        if not h:
            g[v] += coefficient * features[tag, s, h]
    assert sum(g.values()) == 0
    for tag, s, h in features:
        if h:
            assert sum(delta[tag, s, h, v] for v in leaves) == 0
    errors = {v: after['actual'][v] - before['actual'][v]
              - after['ideal'][v] + before['ideal'][v] for v in leaves}
    for v in leaves:
        assert errors[v] == g[v] + sum((c * features[tag, s, h]
                                        for (tag, s, h, leaf), c in delta.items()
                                        if leaf == v and h), F(0))
    norm = sum(abs(value) for value in errors.values()) / 2
    leaf_bound = (sum(abs(value) for value in g.values())
                  + sum(abs(c) * abs(features[tag, s, h])
                        for (tag, s, h, v), c in delta.items() if h)) / 2
    subset_bound = F(0)
    for mask in range(1, (1 << len(leaves)) - 1):
        subset = [v for v in leaves if mask & (1 << v)]
        event_bound = abs(sum(g[v] for v in subset))
        event_bound += sum(abs(sum(delta[tag, s, h, v] for v in subset)) * abs(value)
                           for (tag, s, h), value in features.items() if h)
        subset_bound = max(subset_bound, event_bound)
    assert norm <= subset_bound <= leaf_bound
    actual = tv(before['actual'], after['actual'])
    ideal = tv(before['ideal'], after['ideal'])
    error = abs(actual - ideal)
    combined = min(F(1), before['decoder_bound'] + after['decoder_bound'], subset_bound)
    assert error <= combined
    coverage['pairs'] += 1
    coverage['changed_mapper_pairs'] += not shared
    coverage['unequal_span_pairs'] += before['space'] != after['space']
    coverage['strict_subset_improvements'] += subset_bound < leaf_bound
    coverage['signed_norm_above_one'] += norm > 1
    return dict(actual_tv=actual, ideal_tv=ideal, prediction_error=error,
                signed_error_norm=norm, leaf_bound=leaf_bound, subset_bound=subset_bound)


def random_prefixes(rng, output_bits):
    leaves = [()]
    for unused in range(rng.randrange(6)):
        possible = [leaf for leaf in leaves if len(leaf) < output_bits]
        if not possible:
            break
        leaf = rng.choice(possible)
        leaves.remove(leaf)
        leaves.extend((leaf + (0,), leaf + (1,)))
    return tuple(sorted(leaves))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path('/tmp/fixed-geometry-independent-math.json'))
    args = parser.parse_args()
    coverage = defaultdict(int)
    prefixes = ((0,), (1, 0), (1, 1))
    weighted = {(0, 0): 1, (0, 1): 2, (1, 0): 7, (1, 1): 0}
    states = [state(words, weighted, 1, 2, prefixes, coverage)
              for words in product(range(4), repeat=3)]
    for before in states:
        for after in states:
            pair(before, after, True, coverage)

    rng = random.Random(10132026)
    for case in range(240):
        width = rng.randrange(1, 5)
        cells = width + rng.randrange(1, 4)
        output_bits = 4
        prefixes = random_prefixes(rng, output_bits)
        weights = {(s, tail): rng.randrange(18) if s != 1 else 0
                   for s in range(cells - width) for tail in range(1 << width)}
        weights[0, 0] = 1
        before = state(tuple(rng.randrange(16) for j in range(cells)), weights,
                       width, output_bits, prefixes, coverage)
        after = state(tuple(rng.randrange(16 if case % 2 else 4) for j in range(cells)), weights,
                      width, output_bits, prefixes, coverage)
        pair(before, after, True, coverage)
        changed_weights = {q: rng.randrange(24) for q in weights}
        changed_weights[0, 0] = 1
        changed = state(tuple(rng.randrange(16) for j in range(cells)), changed_weights,
                        width, output_bits, prefixes, coverage)
        pair(before, changed, False, coverage)

    # Successful nested zero-free solves: two independent training equations,
    # then deletion of the first. Query identities can be distinct while rows
    # coincide; this is a synthetic mapper, not an assertion about the native hash.
    before_words, after_words = (1, 1, 0), (0, 1, 0)
    assert before_words[0] == before_words[1] == 1
    assert after_words[1] == 1 and after_words[0] == after_words[2] == 0
    nested_before = state(before_words, {(0, 0): 1}, 1, 1, ((0,), (1,)), coverage)
    nested_after = state(after_words, {(0, 0): 1}, 1, 1, ((0,), (1,)), coverage)
    nested = pair(nested_before, nested_after, True, coverage)
    assert nested['prediction_error'] == 1
    assert nested_before['space'] == nested_after['space'] == (0, 1)

    # Explicit witness showing the uncapped signed-measure norm can exceed one.
    prefixes = ((0,), (1, 0), (1, 1))
    unequal_before = state((2, 2, 1), {(0, 0): 1}, 1, 2, prefixes, coverage)
    unequal_after = state((0, 2, 0), {(0, 0): 1}, 1, 2, prefixes, coverage)
    unequal = pair(unequal_before, unequal_after, True, coverage)
    assert unequal['signed_error_norm'] == F(5, 4)

    result = dict(status='pass', coverage=dict(coverage),
                  nested_single_deletion_counterexample=nested,
                  unequal_span_signed_norm_witness=unequal,
                  scope='Exact weighted synthetic laws; direct Walsh tables and ambient character restrictions; no native guarantee or speed claim.')
    args.output.write_text(json.dumps(result, default=str, sort_keys=True, indent=2) + '\n')
    print(json.dumps(result, default=str, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
