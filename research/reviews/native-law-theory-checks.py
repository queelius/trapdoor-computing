#!/usr/bin/env python3
"""Independent raw-XOR finite checker; no experiment/production imports.

Only integer word XOR and Fraction counting are used. Reduced bands exhaust
local algebra; 64-word witnesses separately test the literal forced-bit layout.
This is not an implementation of the native builder or its hash.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import argparse


def parity(value):
    return value.bit_count() & 1


def span(words):
    values = {0}
    for word in words:
        values |= {value ^ word for value in values}
    return tuple(sorted(values))


def functionals(space, width):
    seen = set()
    result = []
    for a in range(1 << width):
        values = tuple(parity(a & x) for x in space)
        if any(values) and values not in seen:
            result.append(a)
            seen.add(values)
    assert len(result) == len(space) - 1
    return tuple(result)


def tv(p, q):
    return sum(abs(p.get(x, 0) - q.get(x, 0)) for x in p.keys() | q.keys()) / 2


def raw(words, start, tail, band):
    result = words[start]
    for j in range(1, band):
        if tail >> (j - 1) & 1:
            result ^= words[start + j]
    return result


def measure(words, band, queries, width):
    # Repeated (start,tail) features are distinct equiprobable query identities.
    space = span(words)
    uniform = {x: F(1, len(space)) for x in space}
    counts = Counter(raw(words, s, c, band) for s, c in queries)
    law = {x: F(n, len(queries)) for x, n in counts.items()}
    by_start = {s: tuple(c for b, c in queries if b == s)
                for s in sorted({s for s, _ in queries})}
    weights = {s: F(len(cs), len(queries)) for s, cs in by_start.items()}
    geometric_law = Counter()
    for s in by_start:
        tail_space = span(words[s + 1:s + band])
        for tail_output in tail_space:
            geometric_law[words[s] ^ tail_output] += weights[s] / len(tail_space)
    controls = []
    for a in functionals(space, width):
        bias = sum(p * (-1) ** parity(a & x) for x, p in law.items())
        geometric = F(0)
        residual_envelope = F(0)
        predicted = F(0)
        active = F(0)
        for s, cs in by_start.items():
            mask = sum(parity(a & words[s + j]) << (j - 1) for j in range(1, band))
            sign = (-1) ** parity(a & words[s])
            beta = sum((-1) ** parity(mask & c) for c in cs) / F(len(cs))
            predicted += weights[s] * sign * beta
            if mask:
                residual_envelope += weights[s] * abs(beta)
                active += weights[s]
            else:
                geometric += weights[s] * sign
        assert predicted == bias
        assert abs(bias - geometric) <= residual_envelope
        assert abs(bias) <= abs(geometric) + residual_envelope
        assert abs(bias) >= max(F(0), abs(geometric) - active)
        controls.append((a, bias, geometric, residual_envelope, active))
    delta = tv(law, uniform)
    geometric_delta = tv(geometric_law, uniform)
    actual_vs_geometry = tv(law, geometric_law)
    residual_energy = sum(e * e for _, _, _, e, _ in controls)
    error_energy = sum((b - g) ** 2 for _, b, g, _, _ in controls)
    assert 4 * actual_vs_geometry * actual_vs_geometry <= error_energy <= residual_energy
    assert delta <= geometric_delta + actual_vs_geometry
    assert 4 * max(F(0), delta - geometric_delta) ** 2 <= residual_energy
    exact_energy = sum(b * b for _, b, _, _, _ in controls)
    envelope_energy = sum((abs(g) + e) ** 2 for _, _, g, e, _ in controls)
    assert 4 * delta * delta <= exact_energy <= envelope_energy
    kappa = 1 - F(1, len(space))
    assert 4 * delta * delta <= min(4 * kappa * kappa, exact_energy)
    assert min(4 * kappa * kappa, exact_energy) <= min(4 * kappa * kappa, envelope_energy)
    assert delta >= max((abs(b) / 2 for _, b, _, _, _ in controls), default=F(0))
    for x in space:
        inverse = (1 + sum(b * (-1) ** parity(a & x)
                          for a, b, _, _, _ in controls)) / F(len(space))
        assert inverse == law.get(x, 0)
    # Distinct leaves 0,10,110,111 with the first displayed bit integer bit zero.
    decoder = lambda x: 0 if not x & 1 else (1 if not x & 2 else (2 if not x & 4 else 3))
    decoded = Counter()
    reference = Counter()
    decoder_envelope = F(0)
    exact_decoder_envelope = F(0)
    for x, p in law.items():
        decoded[decoder(x)] += p
    for x, p in uniform.items():
        reference[decoder(x)] += p
    for leaf in range(4):
        points = tuple(x for x in space if decoder(x) == leaf)
        if not points:
            continue
        base = points[0]
        directions = tuple(x ^ base for x in points)
        annihilator = tuple((a, b, g, e) for a, b, g, e, _ in controls
                            if all(not parity(a & d) for d in directions))
        mass = F(len(points), len(space))
        signed = mass * sum((-1) ** parity(a & base) * b for a, b, _, _ in annihilator)
        assert decoded[leaf] - reference[leaf] == signed
        decoder_envelope += mass * sum(abs(g) + e for _, _, g, e in annihilator) / 2
        exact_decoder_envelope += mass * sum(abs(b) for _, b, _, _ in annihilator) / 2
    decoded_delta = tv(decoded, reference)
    assert decoded_delta <= exact_decoder_envelope <= decoder_envelope
    assert decoded_delta <= delta
    return {'delta': delta, 'law': law, 'controls': controls,
            'envelope_energy': envelope_energy, 'decoded_delta': decoded_delta}


def exhaustive_checks():
    checked = 0
    cases = []
    for width, length, band in ((1, 5, 3), (2, 4, 3), (3, 4, 3)):
        starts = length - band + 1
        uniform_features = tuple(product(range(starts), range(1 << (band - 1))))
        # Strongly conditional, nonuniform feature distribution, including repeats.
        coupled_features = tuple((s, (q * 3 + s) % (1 << (band - 1)))
                                 for s in range(starts) for q in range(s + 1))
        count = 0
        for words in product(range(1 << width), repeat=length):
            for queries in (uniform_features, coupled_features):
                measure(words, band, queries, width)
                checked += 1
                count += 1
        cases.append({'width': width, 'physical_words': length, 'band': band,
                      'laws_checked': count})
    return {'laws_checked': checked, 'cases': cases}


def literal_witnesses():
    # Native-width geometry, not asserted to be emitted by the builder.
    a = (1,) + (0,) * 64 + (1,)
    b = (0,) * 65 + (1,)
    features = tuple((s, bit << 62) for s in range(3) for bit in range(2))
    ma = measure(a, 64, features, 1)
    mb = measure(b, 64, features, 1)
    rank_profile = lambda words: tuple(len(span(words[s + 1:s + 64])).bit_length() - 1
                                       for s in range(3))
    assert rank_profile(a) == rank_profile(b) == (0, 0, 1)
    assert ma['delta'] == 0 and mb['delta'] == F(1, 3)
    # One-row builder output forms: all free cells zero, member pivot at 0 or 1.
    one0 = (1,) + (0,) * 64
    one1 = (0, 1) + (0,) * 63
    # Enumerate every conditional coefficient-one proportion with denominator <=4,
    # and every pair of positive start multiplicities <=4.
    one_cases = 0
    for n0, n1 in product(range(1, 5), repeat=2):
        for ones0 in range(n0 + 1):
            features = tuple([(0, 1)] * ones0 + [(0, 0)] * (n0 - ones0) + [(1, 0)] * n1)
            p0, p1 = F(n0, n0 + n1), F(n1, n0 + n1)
            beta = F(n0 - 2 * ones0, n0)
            assert measure(one0, 64, features, 1)['delta'] == abs(p0 - F(1, 2))
            assert measure(one1, 64, features, 1)['delta'] == abs(p1 - p0 * beta) / 2
            one_cases += 1
    # Full tail rank alone does not control the actual coefficient law.
    full_tail = (0, 1) + (0,) * 62
    bad = measure(full_tail, 64, ((0, 0),), 1)
    assert bad['delta'] == F(1, 2)
    rank_three_pointmass = measure((0, 1, 2, 4) + (0,) * 60, 64, ((0, 0),), 3)
    assert rank_three_pointmass['delta'] == F(7, 8)
    assert rank_three_pointmass['envelope_energy'] == 7
    # Averaging two fixed point-mass artifacts can hide their individual failures.
    first, second, uniform = {0: F(1)}, {1: F(1)}, {0: F(1, 2), 1: F(1, 2)}
    assert tv(first, uniform) == tv(second, uniform) == F(1, 2)
    average = {x: (first.get(x, 0) + second.get(x, 0)) / 2 for x in (0, 1)}
    assert tv(average, uniform) == 0
    return {'same_tail_ranks': list(rank_profile(a)),
            'rank_profile_witness_delta': [str(ma['delta']), str(mb['delta'])],
            'one_row_feature_laws': one_cases,
            'full_tail_rank_biased_coefficients_delta': str(bad['delta']),
            'averaging_hides_fixed_artifact_delta': '1/2',
            'rank_three_pointmass_delta': str(rank_three_pointmass['delta']),
            'rank_three_pointmass_fourier_energy': 7}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = {'scope': 'independent exact Fraction raw-XOR checks; no native builder or hash emulation',
              'exhaustive': exhaustive_checks(), 'witnesses': literal_witnesses(), 'passed': True}
    encoded = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end='')


if __name__ == '__main__':
    main()
