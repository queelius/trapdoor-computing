#!/usr/bin/env python3
"""Independent exact-fraction/raw-XOR checks; imports no study helpers.

Reduced widths check algebra, not native hash quality or builder realizability.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
from pathlib import Path
import random


def sign(mask, value):
    return 1 - 2 * ((mask & value).bit_count() % 2)


def xor_words(words, start, tail, width):
    result = words[start]
    for bit in range(width):
        if tail >> bit & 1:
            result ^= words[start + bit + 1]
    return result


def constraints_fourier(constraints):
    """Solve augmented GF(2) rows, then expand independent row characters."""
    pivots = {}
    for mask, rhs in constraints:
        while mask:
            bit = mask.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = (mask, rhs)
                break
            other, value = pivots[bit]
            mask ^= other
            rhs ^= value
        else:
            if rhs:
                return {}
    coefficients = {0: F(1, 1 << len(pivots))}
    for mask, rhs in pivots.values():
        coefficients.update({h ^ mask: c * (-1 if rhs else 1)
                             for h, c in list(coefficients.items())})
    return coefficients


def leaf_coefficients(words, start, width, output_bits, prefix):
    constraints = []
    for index, value in enumerate(prefix):
        bit = output_bits - 1 - index
        mask = sum(((words[start + j + 1] >> bit) & 1) << j
                   for j in range(width))
        constraints.append((mask, value ^ ((words[start] >> bit) & 1)))
    return constraints_fourier(constraints)


def decode(value, output_bits, prefixes):
    for leaf, prefix in enumerate(prefixes):
        if all(((value >> (output_bits - 1 - i)) & 1) == bit
               for i, bit in enumerate(prefix)):
            return leaf
    raise AssertionError("Incomplete decoder")


def span_coordinates(words):
    values = {0: 0}
    rank = 0
    for word in words:
        if word not in values:
            values.update({value ^ word: coordinate | (1 << rank)
                           for value, coordinate in list(values.items())})
            rank += 1
    return values, rank


def tv(left, right):
    return sum((abs(left.get(v, 0) - right.get(v, 0))
                for v in left.keys() | right.keys()), F(0)) / 2


def sqrt_upper(value):
    scale = 1 << 40
    square = (value.numerator * scale * scale + value.denominator - 1) // value.denominator
    root = isqrt(square)
    if root * root < square:
        root += 1
    return F(root, scale)


def model(words, features, width, output_bits, prefixes):
    population = len(features)
    starts = len(words) - width
    p = {s: F(sum(qs == s for qs, _ in features), population)
         for s in range(starts)}
    j = {(s, h): F(sum(sign(h, tail) for qs, tail in features if qs == s), population)
         for s in range(starts) for h in range(1 << width)}
    raw = Counter(xor_words(words, s, tail, width) for s, tail in features)
    raw = {v: F(n, population) for v, n in raw.items()}
    coordinates, rank = span_coordinates(words)
    uniform = {v: F(1, len(coordinates)) for v in coordinates}
    decoded = defaultdict(F)
    ideal = defaultdict(F)
    for v, mass in raw.items():
        decoded[decode(v, output_bits, prefixes)] += mass
    for v, mass in uniform.items():
        ideal[decode(v, output_bits, prefixes)] += mass
    coefficients = {(s, leaf): leaf_coefficients(words, s, width, output_bits, prefix)
                    for s in range(starts) for leaf, prefix in enumerate(prefixes)}
    reconstructed = {leaf: sum((c * j[s, h] for s in range(starts)
                                for h, c in coefficients[s, leaf].items()), F(0))
                     for leaf in range(len(prefixes))}
    assert all(reconstructed[v] == decoded[v] for v in reconstructed)
    # Partition identity holds coefficient by coefficient, including absent starts.
    for s in range(starts):
        for h in range(1 << width):
            assert sum(coefficients[s, v].get(h, 0) for v in reconstructed) == (h == 0)
    geometry = defaultdict(F)
    for s in range(starts):
        for tail in range(1 << width):
            geometry[xor_words(words, s, tail, width)] += p[s] / (1 << width)
    b_square = F(0)
    residual_square = F(0)
    for a in range(1, 1 << rank):
        g = F(0)
        residual = F(0)
        signed = F(0)
        for s in range(starts):
            sigma = sign(a, coordinates[words[s]])
            h = sum(((a & coordinates[words[s + bit + 1]]).bit_count() % 2) << bit
                    for bit in range(width))
            signed += sigma * j[s, h]
            if h:
                residual += abs(j[s, h])
            else:
                g += sigma * p[s]
        actual = sum(mass * sign(a, coordinates[v]) for v, mass in raw.items())
        assert actual == signed
        assert abs(actual - g) <= residual
        b_square += min(F(1), abs(g) + residual) ** 2
        residual_square += residual ** 2
    a_bound = min(1 - F(1, 1 << rank), sqrt_upper(b_square) / 2,
                  tv(geometry, uniform) + sqrt_upper(residual_square) / 2)
    assert tv(raw, uniform) <= a_bound
    return {"p": p, "j": j, "c": coefficients, "decoded": decoded,
            "ideal": ideal, "a": a_bound, "rank": rank}


def compare(before, after, leaves, same_mapper=True):
    delta = defaultdict(F)
    feature_j = {}
    for which, state, multiplier in ((0, before, -1), (1, after, 1)):
        tag = 0 if same_mapper else which
        for (s, h), value in state["j"].items():
            key = (tag, s, h)
            if key in feature_j:
                assert feature_j[key] == value
            feature_j[key] = value
        for (s, v), coefficients in state["c"].items():
            for h, coefficient in coefficients.items():
                delta[tag, s, v, h] += multiplier * coefficient
    g = {v: sum((c * feature_j[tag, s, h]
                 for (tag, s, leaf, h), c in delta.items() if leaf == v and h == 0), F(0))
         - (after["ideal"][v] - before["ideal"][v]) for v in range(leaves)}
    radius = {v: sum((abs(c) * abs(feature_j[tag, s, h])
                      for (tag, s, leaf, h), c in delta.items() if leaf == v and h), F(0))
              for v in range(leaves)}
    leaf_bound = sum(abs(g[v]) + radius[v] for v in range(leaves)) / 2
    subset_bound = F(0)
    for mask in range(1, 1 << (leaves - 1)):
        subset = {v for v in range(leaves) if mask >> v & 1}
        collapsed = defaultdict(F)
        for (tag, s, v, h), c in delta.items():
            if v in subset and h:
                collapsed[tag, s, h] += c
        value = abs(sum(g[v] for v in subset)) + sum(
            abs(c) * abs(feature_j[key]) for key, c in collapsed.items())
        subset_bound = max(subset_bound, value)
    error = {v: (after["decoded"][v] - before["decoded"][v])
                - (after["ideal"][v] - before["ideal"][v]) for v in range(leaves)}
    error_norm = sum(abs(value) for value in error.values()) / 2
    assert error_norm <= leaf_bound
    assert error_norm <= subset_bound
    assert subset_bound <= leaf_bound  # Complement/partition cancellation proves dominance.
    actual = tv(before["decoded"], after["decoded"])
    ideal = tv(before["ideal"], after["ideal"])
    bound = min(F(1), before["a"] + after["a"], leaf_bound, subset_bound)
    assert abs(actual - ideal) <= bound
    for v in range(leaves):
        residual = sum(c * feature_j[tag, s, h]
                       for (tag, s, leaf, h), c in delta.items() if leaf == v and h)
        assert g[v] + residual == error[v]
    return {"actual": actual, "ideal": ideal, "prediction_error": abs(actual - ideal),
            "leaf_bound": leaf_bound, "subset_bound": subset_bound, "combined_bound": bound}


def canonical_solution(rows, rhs, cells, output_bits):
    """Independent brute-force solution, no Gaussian elimination implementation."""
    rowspace = {0}
    for row in rows:
        rowspace |= {value ^ row for value in tuple(rowspace)}
    pivots = {(row & -row).bit_length() - 1 for row in rowspace if row}
    free_mask = sum(1 << cell for cell in range(cells) if cell not in pivots)
    words = [0] * cells
    for bit in range(output_bits):
        solutions = [candidate for candidate in range(1 << cells)
                     if not candidate & free_mask
                     and all(((row & candidate).bit_count() % 2) == ((value >> bit) & 1)
                             for row, value in zip(rows, rhs))]
        assert len(solutions) == 1
        for cell in range(cells):
            words[cell] |= ((solutions[0] >> cell) & 1) << bit
    return words, pivots


def check_nested_solutions(rng):
    rank_unchanged = 0
    dependent_systems = 0
    one_deletion = 0
    zero_pivot_word = 0
    for case in range(600):
        cells = rng.randrange(2, 7)
        rows = tuple(rng.randrange(1 << cells) for _ in range(rng.randrange(1, 10)))
        planted = tuple(rng.randrange(8) for _ in range(cells))
        rhs = tuple(xor_words((0,) + planted, 0, row, cells) for row in rows)
        before, old_pivots = canonical_solution(rows, rhs, cells, 3)
        delete_count = 1 if case % 2 else rng.randrange(1, min(3, len(rows)) + 1)
        removed = set(rng.sample(range(len(rows)), delete_count))
        after, new_pivots = canonical_solution(
            tuple(row for i, row in enumerate(rows) if i not in removed),
            tuple(value for i, value in enumerate(rhs) if i not in removed), cells, 3)
        assert new_pivots <= old_pivots
        freed = old_pivots - new_pivots
        assert len(freed) <= delete_count
        delta = tuple(a ^ b for a, b in zip(before, after))
        allowed, _ = span_coordinates(tuple(before[i] for i in freed))
        assert all(value in allowed for value in delta)
        _, delta_rank = span_coordinates(delta)
        assert delta_rank <= len(freed)
        if not freed:
            assert before == after
            rank_unchanged += 1
        if len(rows) > len(old_pivots):
            dependent_systems += 1
        if delete_count == 1:
            one_deletion += 1
            if freed:
                value = before[next(iter(freed))]
                assert set(delta) <= {0, value}
                if value == 0:
                    assert before == after
                    zero_pivot_word += 1
    return {"systems": 600, "rank_unchanged": rank_unchanged,
            "dependent_consistent_originals": dependent_systems,
            "single_deletions": one_deletion, "freed_zero_word_no_change": zero_pivot_word}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("/tmp/fixed-geometry-theory-checks.json"))
    args = parser.parse_args()
    constraint_cases = 0
    for count in range(4):
        for constraints in product(tuple(product(range(4), range(2))), repeat=count):
            coefficients = constraints_fourier(constraints)
            for tail in range(4):
                indicator = int(all(sign(mask, tail) == (-1 if rhs else 1)
                                    for mask, rhs in constraints))
                assert sum(c * sign(h, tail) for h, c in coefficients.items()) == indicator
            # Independent direct Walsh transform, avoiding the elimination algorithm.
            for h in range(4):
                expected = sum(F(sign(h, tail), 4) for tail in range(4)
                               if all(sign(mask, tail) == (-1 if rhs else 1)
                                      for mask, rhs in constraints))
                assert coefficients.get(h, 0) == expected
            constraint_cases += 1
    prefixes2 = ((0,), (1, 0), (1, 1))
    laws = (tuple(product(range(2), range(2))), ((0, 0),),
            ((0, 0), (0, 1), (1, 1)))
    exhaustive_pairs = 0
    improved = 0
    first_improvement = None
    for features in laws:
        states = [model(words, features, 1, 2, prefixes2)
                  for words in product(range(4), repeat=3)]
        for before in states:
            for after in states:
                result = compare(before, after, len(prefixes2))
                exhaustive_pairs += 1
                if result["subset_bound"] < result["leaf_bound"]:
                    improved += 1
                    if first_improvement is None:
                        first_improvement = result
    rng = random.Random(421343)
    prefixes3 = ((0,), (1, 0), (1, 1, 0), (1, 1, 1))
    randomized_pairs = 0
    changed_mapper_pairs = 0
    unequal_span_pairs = 0
    for case in range(400):
        width = 3
        cells = 6
        features = tuple((rng.randrange(cells - width), rng.randrange(1 << width))
                         for _ in range(rng.randrange(1, 24)))
        words0 = tuple(rng.randrange(8) for _ in range(cells))
        words1 = tuple(rng.randrange(8 if case % 2 else 2) for _ in range(cells))
        before = model(words0, features, width, 3, prefixes3)
        after = model(words1, features, width, 3, prefixes3)
        compare(before, after, len(prefixes3))
        randomized_pairs += 1
        unequal_span_pairs += before["rank"] != after["rank"]
        changed_cells = rng.randrange(4, 8)
        changed_features = tuple((rng.randrange(changed_cells - width), rng.randrange(1 << width))
                                 for _ in features)
        changed = model(tuple(rng.randrange(8) for _ in range(changed_cells)),
                        changed_features, width, 3, prefixes3)
        compare(before, changed, len(prefixes3), same_mapper=False)
        changed_mapper_pairs += 1
    # Stable geometry/rank does not control an arbitrary coefficient law.
    before = model((0, 1), ((0, 0),), 1, 1, ((0,), (1,)))
    after = model((1, 0), ((0, 0),), 1, 1, ((0,), (1,)))
    stable_counterexample = compare(before, after, 2)
    assert stable_counterexample["actual"] == 1
    assert stable_counterexample["ideal"] == 0
    # Treating a changed mapper as identical would cancel every coefficient,
    # even though raw words are identical and the observed law changes maximally.
    changed_before = model((0, 1), ((0, 0),), 1, 1, ((0,), (1,)))
    changed_after = model((0, 1), ((0, 1),), 1, 1, ((0,), (1,)))
    mapper_counterexample = compare(changed_before, changed_after, 2, same_mapper=False)
    assert mapper_counterexample["actual"] == 1
    assert mapper_counterexample["ideal"] == 0
    rejected = False
    try:
        compare(changed_before, changed_after, 2, same_mapper=True)
    except AssertionError:
        rejected = True
    assert rejected
    # Empty prefix is the constant indicator; partition implies zero deletion bound.
    empty0 = model((0, 1), ((0, 0),), 1, 1, ((),))
    empty1 = model((1, 0), ((0, 0),), 1, 1, ((),))
    assert compare(empty0, empty1, 1)["combined_bound"] == 0
    nested_checks = check_nested_solutions(rng)
    result = {"status": "pass", "constraint_systems": constraint_cases,
              "exhaustive_layout_pairs": exhaustive_pairs,
              "randomized_same_mapper_pairs": randomized_pairs,
              "randomized_changed_mapper_pairs": changed_mapper_pairs,
              "randomized_unequal_rank_pairs": unequal_span_pairs,
              "subset_strict_improvements_exhaustive": improved,
              "first_subset_improvement": first_improvement,
              "stable_mapper_rank_counterexample": stable_counterexample,
              "changed_mapper_cancellation_counterexample": mapper_counterexample,
              "changed_mapper_reuse_rejected": rejected,
              "nested_zero_free_solution_checks": nested_checks,
              "scope": "Synthetic exact algebra only; no native helpers, builds, or hash-quality inference."}
    args.output.write_text(json.dumps(result, default=str, indent=2) + "\n")
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
