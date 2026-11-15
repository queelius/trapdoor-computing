"""Independent review calculations; imports no colleague implementation.

Run from any directory. Reads only the declarative composition configuration.
Rational checks are exact; entropy checks use the recorded float tolerance.
This is finite review evidence, not a proof assistant or semantic-contract checker.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import log2
from pathlib import Path
import hashlib
import json
import platform


def integer_compositions(total, length, minimum=0):
    if length == 1:
        if total >= minimum:
            yield (total,)
    else:
        for first in range(minimum, total + 1):
            for rest in integer_compositions(total - first, length - 1, minimum):
                yield (first,) + rest


def check_scenarios(config):
    rows = {}
    for scenario in config['scenarios']:
        standalone = []
        for stage in scenario['stages']:
            standalone.append(sum((F(a['mass']) for a in stage['standalone']
                if stage['decoder'][stage['table'][a['token']]]
                != stage['latent'][a['value']]), F()))
        worlds = []
        for atom in scenario['initial']:
            expected, actual = atom['value'], atom['token']
            flags = []
            for stage in scenario['stages']:
                expected = stage['latent'][expected]
                actual = stage['table'][actual]
                flags.append(stage['decoder'][actual] == expected)
            worlds.append((F(atom['mass']), flags))
        survival = [sum((mass for mass, flags in worlds if all(flags[:i])), F())
                    for i in range(len(scenario['stages']) + 1)]
        assert survival[0] == 1
        final_error = sum((mass for mass, flags in worlds if not flags[-1]), F())
        masked = sum((mass for mass, flags in worlds if flags[-1] and not all(flags)), F())
        assert final_error + masked == 1 - survival[-1]
        rows[scenario['name']] = dict(standalone_errors=standalone,
            prefix_survival=survival, final_error=final_error, masked_failure=masked)
    # Hand-derived consequential values, independent of the authored result file.
    assert rows['latent_distribution_shift']['standalone_errors'] == [F(0), F(1, 4)]
    assert rows['encoding_distribution_shift']['standalone_errors'] == [F(0), F(1, 2)]
    assert rows['incompatible_codecs']['standalone_errors'] == [F(0), F(0)]
    for name in ('latent_distribution_shift', 'encoding_distribution_shift', 'incompatible_codecs'):
        assert rows[name]['final_error'] == 1
    assert rows['disjoint_failures']['standalone_errors'] == [F(1, 4), F(1, 4)]
    assert rows['disjoint_failures']['prefix_survival'] == [F(1), F(3, 4), F(1, 2)]
    assert rows['disjoint_failures']['final_error'] == F(1, 2)
    return rows


def check_flatness():
    allocation_checks = 0
    for n in range(2, 5):
        for numerators in integer_compositions(4, n):
            source = tuple(F(a, 4) for a in numerators)
            for multiplicities in integer_compositions(6, n, 1):
                token_law = [source[i] / multiplicities[i]
                             for i in range(n) for _ in range(multiplicities[i])]
                direct = sum(abs(p - F(1, 6)) for p in token_law) / 2
                grouped = sum(abs(source[i] - F(multiplicities[i], 6)) for i in range(n)) / 2
                assert direct == grouped
                allocation_checks += 1
    entropy_checks, minimum_slack = 0, 1.0
    for n in range(2, 6):
        for counts in integer_compositions(8, n):
            q = [F(a, 8) for a in counts]
            distance = sum(abs(p - F(1, n)) for p in q) / 2
            entropy = -sum(float(p) * log2(float(p)) for p in q if p)
            d = float(distance)
            binary = 0 if d in (0, 1) else -d * log2(d) - (1-d) * log2(1-d)
            slack = entropy - (log2(n) - binary - d * log2(n - 1))
            assert slack >= -1e-12
            minimum_slack = min(minimum_slack, slack)
            entropy_checks += 1
    assert allocation_checks == 525
    assert entropy_checks == 714
    return dict(allocation_exact_checks=allocation_checks,
                entropy_float_checks=entropy_checks,
                entropy_minimum_slack=minimum_slack,
                entropy_tolerance=1e-12)


def check_controls():
    failure_count = 2 * (100**3 - 99*98*99)
    bound = 1 - F(99, 100) * F(98, 100) * F(99, 100)
    assert failure_count == 79004
    assert F(failure_count, 2000000) == bound == F(19751, 500000)
    any_error, odd, masked = 1 - F(3, 4)**2, 2*F(1, 4)*F(3, 4), F(1, 4)**2
    assert (any_error, odd, masked) == (F(7, 16), F(3, 8), F(1, 16))
    pairwise = [(u, v, 1 ^ u ^ v) for u, v in product(range(2), repeat=2)]
    assert all(any(world) for world in pairwise)
    for i in range(3):
        assert sum(world[i] for world in pairwise) == 2
        for j in range(i):
            assert sum(world[i] * world[j] for world in pairwise) == 1
    observed, posteriors = Counter(), defaultdict(Counter)
    for label, bit, key in product(range(2), repeat=3):
        token = (label, bit ^ key)
        observed[token] += 1
        posteriors[token][(label, bit)] += 1
    assert len(observed) == 4 and set(observed.values()) == {2}
    assert all(len(posterior) == 2 and set(posterior.values()) == {1}
               for posterior in posteriors.values())
    assert all(all(semantic[0] == token[0] for semantic in posterior)
               for token, posterior in posteriors.items())
    return dict(budget=bound, fixed_model_failure_count=failure_count,
                fixed_model_input_count=2000000,
                masking=dict(any_error=any_error, final_error=odd, masked_mass=masked),
                pairwise_independent_worlds=pairwise,
                visible_bit=dict(worlds=8, token_counts={str(k): v for k, v in observed.items()},
                                 residual_semantic_entropy_bits=1))


def main():
    config_path = Path(__file__).resolve().parent.parent / 'composition' / 'config.json'
    raw = config_path.read_bytes()
    result = dict(method='independent finite review calculations; no implementation import',
                  python=platform.python_version(),
                  config_sha256=hashlib.sha256(raw).hexdigest(),
                  configuration=dict(seed=None, arithmetic='Fraction except entropy logarithms',
                      allocation_alphabet_sizes=[2, 3, 4], source_count_denominator=4,
                      allocation_token_budget=6, allocation_minimum_multiplicity=1,
                      entropy_alphabet_sizes=[2, 3, 4, 5], entropy_count_denominator=8),
                  scenarios=check_scenarios(json.loads(raw)),
                  flatness=check_flatness(), controls=check_controls())
    print(json.dumps(result, default=str, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
