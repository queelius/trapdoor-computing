"""Deterministic three-family finite study, with raw-XOR deletion baseline."""
import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import hashlib
import importlib.util
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sys

DIRECTORY = Path(__file__).resolve().parent
if 'deletion_design' not in sys.modules:
    spec = importlib.util.spec_from_file_location('deletion_design', DIRECTORY / 'design.py')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
d = sys.modules['deletion_design']


def raw_span(rows):
    points = {0}
    for row in rows:
        points |= {value ^ row for value in tuple(points)}
    return frozenset(points)


@lru_cache(maxsize=None)
def raw_law(codec, points):
    counts = Counter()
    for point in points:
        labels = tuple(i for i, leaf in enumerate(codec.leaves)
                       if point % (1 << leaf.length) == leaf.prefix)
        if len(labels) != 1:
            raise AssertionError('raw prefix counting did not find one leaf')
        counts[labels[0]] += 1
    return tuple(Fraction(counts[i], len(points)) for i in range(len(codec.leaves)))


def independent_choices(instance):
    required = raw_span(instance.required.basis)
    return tuple(tuple(sorted(slot.particular ^ delta for delta in raw_span(slot.directions)
                              if slot.particular ^ delta in required and slot.leaf.may_store and
                              (slot.particular ^ delta) % (1 << slot.leaf.length) == slot.leaf.prefix))
                 for slot in instance.slots)


def independent_stores(instance):
    """Cartesian groups: identical affine slots use multisets once.

    Grouping uses the entire immutable affine slot, never its label alone.
    Distinct restrictions remain separate even if their legal sets coincide.
    Indexed row histories are restored after enumeration.
    """
    groups = {}
    choices = independent_choices(instance)
    for i, slot in enumerate(instance.slots):
        groups.setdefault(slot, []).append(i)
    groups = tuple(groups.values())
    alternatives = tuple(tuple(combinations_with_replacement(choices[indices[0]], len(indices)))
                         for indices in groups)
    for selected in product(*alternatives):
        rows = [0] * len(instance.slots)
        for indices, values in zip(groups, selected):
            for i, value in zip(indices, values):
                rows[i] = value
        yield tuple(rows)


@dataclass(frozen=True, slots=True)
class RawStore:
    rows: tuple[int, ...]
    profile: tuple[Fraction, ...]
    rank_losses: tuple[int, ...]
    distance: int
    deletion_subsets: int


def raw_store(instance, rows):
    """All indexed deletion subsets, direct span counting and functional distance."""
    baseline = raw_law(instance.codec, raw_span(instance.required.basis))
    size = len(rows)
    exact = [Fraction(0)] * (size + 1)
    rank_losses = [0] * (size + 1)
    for mask in range(1 << size):
        survivors = tuple(row for i, row in enumerate(rows) if not mask >> i & 1)
        points = raw_span(survivors)
        law = raw_law(instance.codec, points)
        count = mask.bit_count()
        exact[count] = max(exact[count], sum(abs(a - b) for a, b in zip(baseline, law)) / 2)
        rank_losses[count] = max(rank_losses[count], instance.required.rank - (len(points).bit_length() - 1))
    for t in range(1, size + 1):
        exact[t] = max(exact[t], exact[t - 1])
        rank_losses[t] = max(rank_losses[t], rank_losses[t - 1])
    # Enumerate ambient binary functionals, ignoring those vanishing identically
    # on U. This directly computes minimum nonzero codeword Hamming weight.
    weights = tuple(sum((functional & row).bit_count() % 2 for row in rows)
                    for functional in range(1, 1 << instance.codec.width)
                    if any((functional & basis).bit_count() % 2 for basis in instance.required.basis))
    distance = min(weights) if weights else 0
    return RawStore(rows, tuple(exact), tuple(rank_losses), distance, 1 << size)


@dataclass(frozen=True, slots=True)
class Case:
    family: str
    policy: str
    instance: d.Instance


def comb(width):
    return d.PrefixCodec(width, tuple(d.Leaf((1 << length) - 1, length + 1)
                                    for length in range(width)) +
                         (d.Leaf((1 << width) - 1, width),))


def full_slot(codec, leaf, first_free=False):
    stop = min(codec.width, leaf.length + 1) if first_free else codec.width
    return d.AffineSlot(leaf, leaf.prefix, tuple(1 << bit for bit in range(leaf.length, stop)))


def cases(profile):
    widths = (2,) if profile == 'quick' else (2, 3, 4)
    for width in widths:
        codec = d.PrefixCodec(width, tuple(d.Leaf(value, width) for value in range(1 << width)))
        basis = tuple(1 << bit for bit in range(width))
        stores = (basis, basis + ((1 << width) - 1,), basis * 2)
        for rows in stores:
            yield Case('equal_depth', 'singleton_control', d.Instance(
                codec, d.Subspace(width, basis), tuple(d.AffineSlot(codec.decode(row), row, ()) for row in rows)))
    for width in widths:
        codec = d.PrefixCodec(width, (d.Leaf(1, 1),) + tuple(d.Leaf(value, width) for value in range(0, 1 << width, 2)))
        required = d.Subspace(width, tuple(1 << bit for bit in range(width)))
        last = width + (2 if profile == 'quick' else 4)
        for size in range(width, last + 1):
            yield Case('repeated_coarse', 'full_tail', d.Instance(
                codec, required, (full_slot(codec, codec.leaves[0]),) * size))
    for width, basis, core in ((3, (1, 2, 4), (1, 2, 3)), (4, (3, 5, 9), (1, 2, 4))):
        codec = comb(width)
        required = d.Subspace(width, basis)
        extras = (1 if width == 3 else 0) if profile == 'quick' else (3 if width == 3 else 2)
        # Preserve every hit nonzero leaf once; add every multiset of hit labels.
        hit = tuple(i for i, leaf in enumerate(codec.leaves) if any(
            value % (1 << leaf.length) == leaf.prefix for value in raw_span(basis)))
        for count in range(extras + 1):
            for additional in combinations_with_replacement(hit, count):
                labels = tuple(sorted(core + additional))
                for first_free in (False, True):
                    yield Case('comb', 'first_free_tail_bit' if first_free else 'full_tail', d.Instance(
                        codec, required, tuple(full_slot(codec, codec.leaves[i], first_free) for i in labels)))


def rational(value):
    return None if value is None else [value.numerator, value.denominator]


def space_json(space):
    return {'basis': list(space.basis), 'rank': space.rank}


def instance_json(instance):
    return {'width': instance.codec.width, 'required': space_json(instance.required),
            'leaves': [{'prefix': leaf.prefix, 'length': leaf.length, 'may_store': leaf.may_store,
                        'kind': leaf.kind.value} for leaf in instance.codec.leaves],
            'slots': [{'leaf': instance.codec.leaves.index(slot.leaf), 'particular': slot.particular,
                       'directions': list(slot.directions)} for slot in instance.slots],
            'legal_choices': [list(values) for values in instance.choices],
            'baseline': [rational(mass) for mass in d.geometry.rank_law(instance.codec, instance.required)]}


def analyze(case):
    instance = case.instance
    required = raw_span(instance.required.basis)
    candidates = 0
    stores = []
    for rows in independent_stores(instance):
        candidates += 1
        if raw_span(rows) != required:
            continue
        store = raw_store(instance, rows)
        stores.append(store)
        if case.family in ('equal_depth', 'repeated_coarse'):
            for t, (loss, rank_loss) in enumerate(zip(store.profile, store.rank_losses)):
                expected = 1 - Fraction(1, 1 << rank_loss)
                if case.family == 'repeated_coarse':
                    expected = expected / 2 if t < len(rows) else 1 - Fraction(1, 1 << instance.required.rank)
                if loss != expected:
                    raise AssertionError('coding reduction severity formula failed')
    rank_witness = None
    profiles = {}
    for store in stores:
        previous = profiles.setdefault(store.rank_losses, store)
        if rank_witness is None and previous.profile != store.profile:
            rank_witness = {'rows_a': list(previous.rows), 'rows_b': list(store.rows),
                            'rank_losses': list(store.rank_losses),
                            'severity_a': [rational(value) for value in previous.profile],
                            'severity_b': [rational(value) for value in store.profile]}
    distance = max((store.distance for store in stores), default=None)
    distance_stores = tuple(store for store in stores if store.distance == distance)
    budgets = []
    for t in range(len(instance.slots) + 1):
        optimum = d.optimize(instance, t)
        expected = min((store.profile[t], store.rows) for store in stores) if stores else (None, None)
        if optimum.value != expected[0]:
            raise AssertionError('DP and raw Cartesian/deletion optimum differ')
        item = {'budget': t, 'optimum': rational(optimum.value),
                'rows': None if optimum.rows is None else list(optimum.rows),
                'states_per_layer': list(optimum.state_counts), 'transitions': optimum.transitions,
                'feasible_terminal_states': optimum.terminal_states}
        if stores:
            evaluators = tuple(evaluator(instance, optimum.rows, t) for evaluator in
                               (d.direct_loss, d.realized_flat_loss, d.occupancy_loss))
            if any(result.value != optimum.value for result in evaluators):
                raise AssertionError('three loss evaluators disagree on DP witness')
            if not d.threshold_holds(instance, optimum.rows, t, optimum.value):
                raise AssertionError('strict maximal-bad cuts reject attained optimum')
            if any(d.threshold_holds(instance, optimum.rows, t, flat.loss)
                   for flat in d.catalog(instance.codec, instance.required) if flat.loss < optimum.value):
                raise AssertionError('maximal-bad cuts accept a lower catalog threshold')
            best = min(distance_stores, key=lambda store: (store.profile[t], store.rows))
            worst = min(distance_stores, key=lambda store: (-store.profile[t], store.rows))
            item.update({'deleted': list(evaluators[0].deleted),
                         'survivor': space_json(evaluators[0].space),
                         'evaluator_work': {'deletion_sets': evaluators[0].examined,
                                            'realized_flats': evaluators[1].examined,
                                            'all_subspaces': evaluators[2].examined},
                         'maximum_distance_baseline': {
                             'distance': distance, 'stores': len(distance_stores),
                             'best': rational(best.profile[t]), 'best_rows': list(best.rows),
                             'worst': rational(worst.profile[t]), 'worst_rows': list(worst.rows),
                             'strict_conflict': optimum.value < best.profile[t],
                             'tie_ambiguity': best.profile[t] < worst.profile[t]}})
        budgets.append(item)
    return {'family': case.family, 'policy': case.policy, 'config': instance_json(instance),
            'candidate_multisets': candidates, 'feasible_stores': len(stores),
            'independent_deletion_subsets': sum(store.deletion_subsets for store in stores),
            'rank_only_counterexample': rank_witness, 'budgets': budgets}


def build_report(profile):
    entries = [analyze(case) for case in cases(profile)]
    codec = comb(3)
    literal = d.Instance(codec, d.Subspace(3, (1, 2, 4)),
                         tuple(full_slot(codec, codec.leaves[i]) for i in (1, 2, 3)))
    result = d.direct_loss(literal, (1, 3, 7), 2)
    paths = {'design': DIRECTORY / 'design.py', 'runner': DIRECTORY / 'run.py',
             'tests': DIRECTORY / 'test_deletion_design.py',
             'geometry': DIRECTORY.parent / 'codec-geometry' / 'run.py'}
    return {'schema_version': 1, 'profile': profile,
            'model': 'uniform logical representative span; distinct leaves; indexed deletion; exact supplied U',
            'bounds': {'equal_depth_widths': [2] if profile == 'quick' else [2, 3, 4],
                       'repeated_coarse': {'widths': [2] if profile == 'quick' else [2, 3, 4],
                                           'extra_rows': 2 if profile == 'quick' else 4},
                       'comb': [{'width': 3, 'required_generators': [1, 2, 4], 'core_labels': [1, 2, 3],
                                 'extra_rows': 1 if profile == 'quick' else 3},
                                {'width': 4, 'required_generators': [3, 5, 9], 'core_labels': [1, 2, 4],
                                 'extra_rows': 0 if profile == 'quick' else 2}]},
            'source_hashes': {name: hashlib.sha256(path.read_bytes()).hexdigest() for name, path in paths.items()},
            'verification': {'disagreements': 0, 'cases': len(entries),
                             'candidate_multisets': sum(entry['candidate_multisets'] for entry in entries),
                             'feasible_stores': sum(entry['feasible_stores'] for entry in entries),
                             'independent_deletion_subsets': sum(entry['independent_deletion_subsets'] for entry in entries),
                             'dp_transitions': sum(budget['transitions'] for entry in entries for budget in entry['budgets']),
                             'rank_only_counterexamples': sum(entry['rank_only_counterexample'] is not None for entry in entries),
                             'strict_distance_conflicts': sum(budget.get('maximum_distance_baseline', {}).get('strict_conflict', False)
                                                              for entry in entries for budget in entry['budgets']),
                             'distance_tie_ambiguities': sum(budget.get('maximum_distance_baseline', {}).get('tie_ambiguity', False)
                                                             for entry in entries for budget in entry['budgets'])},
            'literal_comb': {'rows': [1, 3, 7], 'budget': 2, 'loss': rational(result.value),
                             'threshold': [1, 4], 'deleted': list(result.deleted),
                             'maximal_bad': [space_json(space) for space in d.maximal_bad_spaces(literal, Fraction(1, 4))]},
            'cases': entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', choices=('quick', 'full'), default='full')
    parser.add_argument('--output', type=Path, default=DIRECTORY / 'results.json')
    args = parser.parse_args()
    report = build_report(args.profile)
    args.output.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(report['verification'], sort_keys=True))


if __name__ == '__main__':
    main()
