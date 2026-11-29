"""Reproducible focused code-review checks; production models, raw counting oracle.

The imported runner's raw_span/raw_law/independent_choices/raw_store functions
use raw XOR, prefix counting and indexed subset enumeration, independently of
the optimizer and geometry rank/loss machinery under test.
"""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import random
import sys
from fractions import Fraction

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--root', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
script = args.root / 'research/experiments/deletion-design/run.py'
spec = importlib.util.spec_from_file_location('code_review_random_deletion', script)
r = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = r
spec.loader.exec_module(r)
d = r.d


def random_codec(rng, width, attempts, forbidden):
    leaves = [(0, 0)]
    for _ in range(attempts):
        indices = [i for i, (_, length) in enumerate(leaves) if length < width]
        if not indices:
            break
        i = rng.choice(indices)
        prefix, length = leaves.pop(i)
        leaves[i:i] = [(prefix, length + 1), (prefix | (1 << length), length + 1)]
    if forbidden:
        return d.PrefixCodec(width, tuple(d.Leaf(prefix, length,
            kind=rng.choice(tuple(d.geometry.LeafKind)), may_store=rng.random() > .15)
            for prefix, length in leaves))
    return d.PrefixCodec(width, tuple(d.Leaf(prefix, length,
        kind=rng.choice(tuple(d.geometry.LeafKind))) for prefix, length in leaves))


def check_witness(instance, rows, budget, expected):
    for evaluator in (d.direct_loss, d.realized_flat_loss, d.occupancy_loss):
        result = evaluator(instance, rows, budget)
        survivor = r.raw_span(row for i, row in enumerate(rows) if i not in result.deleted)
        baseline = r.raw_law(instance.codec, r.raw_span(instance.required.basis))
        after = r.raw_law(instance.codec, survivor)
        assert result.value == expected
        assert r.raw_span(result.space.basis) == survivor
        assert sum(abs(a - b) for a, b in zip(baseline, after)) / 2 == result.value
    return 3


rng = random.Random(7313026)
unrestricted = {'instances': 0, 'legal_tuples': 0, 'feasible_tuples': 0,
                'budgets': 0, 'witnesses': 0, 'thresholds': 0}
for case_id in range(150):
    width = rng.randrange(5)
    codec = random_codec(rng, width, rng.randrange(8), True)
    basis = tuple(rng.randrange(1 << width)
                  for _ in range(rng.randrange(min(width, 3) + 1)))
    required = d.Subspace(width, basis)
    slots = []
    for _ in range(rng.randrange(5)):
        particular = rng.randrange(1 << width)
        directions = tuple(rng.randrange(1 << width)
                           for _ in range(rng.randrange(width + 1)))
        slots.append(d.AffineSlot(codec.decode(particular), particular, directions))
    instance = d.Instance(codec, required, tuple(slots))
    choices = r.independent_choices(instance)
    assert instance.choices == choices
    legal = tuple(itertools.product(*choices))
    feasible = tuple(rows for rows in legal if r.raw_span(rows) == r.raw_span(required.basis))
    profiles = {rows: r.raw_store(instance, rows).profile for rows in feasible}
    unrestricted['instances'] += 1
    unrestricted['legal_tuples'] += len(legal)
    unrestricted['feasible_tuples'] += len(feasible)
    for budget in range(len(slots) + 3):
        actual = d.optimize(instance, budget)
        expected = min((profile[min(budget, len(slots))], rows)
                       for rows, profile in profiles.items()) if feasible else (None, None)
        assert (actual.value, actual.rows) == expected, (case_id, budget, actual, expected)
        unrestricted['budgets'] += 1
        for rows in feasible:
            loss = profiles[rows][min(budget, len(slots))]
            unrestricted['witnesses'] += check_witness(instance, rows, budget, loss)
            for threshold in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
                assert d.threshold_holds(instance, rows, budget, threshold) == (loss <= threshold)
                unrestricted['thresholds'] += 1

rng = random.Random(918110)
guaranteed = {'instances': 0, 'legal_tuples': 0, 'feasible_tuples': 0,
              'budgets': 0, 'witnesses': 0}
for case_id in range(75):
    width = rng.randrange(1, 5)
    codec = random_codec(rng, width, rng.randrange(7), False)
    required = d.Subspace(width, tuple(rng.randrange(1 << width)
        for _ in range(rng.randrange(1, min(width, 3) + 1))))
    points = tuple(r.raw_span(required.basis))
    seeds = required.basis + tuple(rng.choice(points) for _ in range(rng.randrange(3)))
    slots = tuple(d.AffineSlot(codec.decode(seed), seed,
        tuple(b for b in required.basis if rng.random() < .8)) for seed in seeds)
    instance = d.Instance(codec, required, slots)
    choices = r.independent_choices(instance)
    assert instance.choices == choices
    legal = tuple(itertools.product(*choices))
    feasible = tuple(rows for rows in legal if r.raw_span(rows) == set(points))
    profiles = {rows: r.raw_store(instance, rows).profile for rows in feasible}
    guaranteed['instances'] += 1
    guaranteed['legal_tuples'] += len(legal)
    guaranteed['feasible_tuples'] += len(feasible)
    for budget in range(len(slots) + 1):
        actual = d.optimize(instance, budget)
        expected = min((profile[budget], rows) for rows, profile in profiles.items())
        assert (actual.value, actual.rows) == expected, (case_id, budget, actual, expected)
        guaranteed['budgets'] += 1
        guaranteed['witnesses'] += check_witness(instance, actual.rows, budget, expected[0])

assert unrestricted == {'instances': 150, 'legal_tuples': 89, 'feasible_tuples': 56,
                         'budgets': 707, 'witnesses': 744, 'thresholds': 992}
assert guaranteed == {'instances': 75, 'legal_tuples': 1424, 'feasible_tuples': 1188,
                       'budgets': 262, 'witnesses': 786}
report = {
    'passed': True,
    'unrestricted': {
        'seed': 7313026, 'bounds': {'widths': [0, 1, 2, 3, 4], 'required_rank_max': 3,
        'slots_max': 4, 'affine_generators_max': 4, 'prefix_refinements_max': 7,
        'forbidden_leaf_probability': [15, 100], 'extra_budget_above_slots': 2,
        'thresholds': [[0, 1], [1, 4], [1, 2], [1, 1]]}, 'checks': unrestricted},
    'guaranteed_feasible': {
        'seed': 918110, 'bounds': {'widths': [1, 2, 3, 4], 'required_rank_max': 3,
        'extra_slots_max': 2, 'slots_max': 5, 'prefix_refinements_max': 6,
        'affine_direction_inclusion_probability': [8, 10], 'budget': '0..slot_count'},
        'checks': guaranteed},
    'oracle': 'runner raw-XOR/prefix-counting/indexed-deletion baseline; independent of geometry/DP',
    'source_hashes': {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in {
        'design': script.with_name('design.py'), 'runner': script,
        'geometry': script.parent.parent / 'codec-geometry/run.py'}.items()},
}
args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
print(json.dumps({'unrestricted': unrestricted, 'guaranteed_feasible': guaranteed}, sort_keys=True))
