"""Exact fixed-label stores, conditional on uniform stored-word spans.

Reuse the immutable geometry interfaces from the adjacent study. Every leaf
retains its identity, and every repeated row retains an indexed deletion slot.
"""
import argparse
from collections import Counter
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction
from functools import lru_cache
import hashlib
import importlib.util
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import sys


def _geometry_module():
    name = 'research_codec_geometry'
    if name not in sys.modules:
        path = Path(__file__).resolve().parents[1] / 'codec-geometry' / 'run.py'
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


geometry = _geometry_module()
Leaf = geometry.Leaf
PrefixCodec = geometry.PrefixCodec
Subspace = geometry.Subspace
complete_codecs = geometry.complete_codecs
all_subspaces = geometry.all_subspaces
affine_fiber = geometry.affine_fiber
counting_law = geometry.counting_law
rank_law = geometry.rank_law


class Policy(Enum):
    CANONICAL = 'canonical'
    ONE_FREE_BIT = 'one_free_tail_bit'
    ARBITRARY = 'arbitrary'


def _bound(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f'{name} must be an integer')
    if not 0 <= value <= 4:
        raise ValueError(f'{name} must be between zero and four')


def allowed_words(codec: PrefixCodec, leaf: Leaf, policy: Policy) -> tuple[int, ...]:
    if leaf not in codec.leaves:
        raise ValueError('label is not a leaf of this codec')
    if not isinstance(policy, Policy):
        raise TypeError('representative policy must be a Policy')
    if not leaf.may_store:
        return ()
    free = codec.width - leaf.length
    if policy is Policy.CANONICAL:
        free = 0
    elif policy is Policy.ONE_FREE_BIT:
        free = min(1, free)
    return tuple(leaf.prefix | (tail << leaf.length) for tail in range(1 << free))


def _allowed(space: Subspace, allowed_sets) -> tuple[tuple[int, ...], ...]:
    sets = tuple(tuple(values) for values in allowed_sets)
    _bound(len(sets), 'row count')
    for values in sets:
        for value in values:
            geometry._word(value, space.width)
    return tuple(tuple(sorted(set(values))) for values in sets)


def fixed_u_bruteforce(space: Subspace, allowed_sets) -> bool:
    """Independent bounded Cartesian oracle: choose exactly one word per row."""
    sets = _allowed(space, allowed_sets)
    return any(Subspace(space.width, rows) == space for rows in product(*sets))


def fixed_u_feasible(space: Subspace, allowed_sets) -> bool:
    """State DP for supplied U; allowed sets may be arbitrary, even empty.

    This deliberately simple exact oracle supports at most four indexed rows.
    It selects one word per slot; merely finding an independent partial
    transversal would overlook empty allowed sets on unselected slots.
    """
    sets = _allowed(space, allowed_sets)
    points = set(space.words)
    states = {Subspace(space.width, ())}
    for values in sets:
        states = {Subspace(space.width, state.basis + (value,))
                  for state in states for value in values if value in points}
        if not states:
            return False
    return space in states


def _labels(codec, labels):
    labels = tuple(labels)
    _bound(len(labels), 'row count')
    for label in labels:
        geometry._integer(label, 'label index')
        if label >= len(codec.leaves):
            raise ValueError('label index is outside the codec')
    return labels


def _thresholds(codec, labels):
    """Rado inequalities collapse along the nested prefix kernels."""
    leaves = tuple(codec.leaves[i] for i in labels)
    thresholds = []
    for depth in sorted({leaf.length for leaf in leaves}):
        short = sum(leaf.length < depth for leaf in leaves)
        mask = (1 << depth) - 1
        long_rank = Subspace(depth, tuple(leaf.prefix & mask for leaf in leaves
                                         if leaf.length >= depth)).rank
        representative = next(i for i in labels if codec.leaves[i].length == depth)
        thresholds.append((depth, short + long_rank, representative))
    return tuple(thresholds)


def prefix_feasible(codec: PrefixCodec, labels, space: Subspace) -> bool:
    """Full-tail fixed-U criterion, conditional on the supplied subspace.

    Every slot must have a nonempty affine fiber; then Rado's partial
    transversal bound reduces to one inequality per distinct stored depth.
    This predicate does not apply to one-free-bit or canonical allowed sets.
    """
    if codec.width != space.width:
        raise ValueError('codec and subspace widths differ')
    labels = _labels(codec, labels)
    if len(labels) < space.rank:
        return False
    if any(not codec.leaves[i].may_store or affine_fiber(space, codec.leaves[i]) is None
           for i in labels):
        return False
    return all(score >= Subspace(depth, tuple(row & ((1 << depth) - 1)
                                              for row in space.basis)).rank
               for depth, score, _label in _thresholds(codec, labels))


@lru_cache(maxsize=None)
def _law_catalog(codec):
    _bound(codec.width, 'width')
    return frozenset(rank_law(codec, space) for space in all_subspaces(codec.width))


def fixed_law_feasible(codec: PrefixCodec, labels, law) -> bool:
    """Exact full-tail feasibility, with realizability checked through width4.

    The threshold decision is polynomial for a promised realizable law. This
    bounded public oracle additionally enumerates the ambient subspace catalog
    to establish that promise. It makes no general inverse-membership claim.
    """
    labels = _labels(codec, labels)
    law = tuple(law)
    if any(not isinstance(mass, (int, Fraction)) or isinstance(mass, bool) for mass in law):
        raise TypeError('target masses must be exact integers or Fractions')
    if len(law) != len(codec.leaves) or any(mass < 0 for mass in law) or sum(law) != 1:
        raise ValueError('target law must be a probability vector on the codec leaves')
    if law not in _law_catalog(codec):
        return False
    if any(not codec.leaves[i].may_store or not law[i] for i in labels):
        return False
    minimum_rank = max(Fraction(mass).denominator.bit_length() - 1 for mass in law if mass)
    if len(labels) < minimum_rank:
        return False
    return all(score >= Fraction(law[i]).denominator.bit_length() - 1
               for _depth, score, i in _thresholds(codec, labels))


@dataclass(frozen=True, slots=True)
class Store:
    rows: tuple[int, ...]
    span: int
    deleted_spans: tuple[tuple[int, ...], ...]


@dataclass(frozen=True, slots=True)
class StoreGeometry:
    spaces: tuple[Subspace, ...]
    stores: tuple[Store, ...]


@lru_cache(maxsize=None, typed=True)
def store_geometry(width: int, max_rows: int) -> StoreGeometry:
    """Cache all codec-independent data, including indexed-row deletion."""
    _bound(width, 'width')
    _bound(max_rows, 'row count')
    spaces = all_subspaces(width)
    index = {space: i for i, space in enumerate(spaces)}
    spans = {}
    stores = []
    for size in range(max_rows + 1):
        for rows in combinations_with_replacement(range(1 << width), size):
            span = index[Subspace(width, rows)]
            spans[rows] = span
            cumulative = {span}
            deleted_spans = [tuple(sorted(cumulative))]
            for count in range(1, size + 1):
                for deleted in combinations(range(size), count):
                    remaining = tuple(row for i, row in enumerate(rows) if i not in deleted)
                    cumulative.add(spans[remaining])
                deleted_spans.append(tuple(sorted(cumulative)))
            stores.append(Store(rows, span, tuple(deleted_spans)))
    return StoreGeometry(spaces, tuple(stores))


def deletion_profile(codec: PrefixCodec, rows) -> tuple[Fraction, ...]:
    """D_R(k) is the worst TV over at most k indexed stored-row deletions."""
    rows = tuple(rows)
    _bound(len(rows), 'row count')
    for value in rows:
        geometry._word(value, codec.width)
    baseline = rank_law(codec, Subspace(codec.width, rows))
    losses = [Fraction(0)]
    for count in range(1, len(rows) + 1):
        worst = losses[-1]
        for deleted in combinations(range(len(rows)), count):
            space = Subspace(codec.width, tuple(row for i, row in enumerate(rows) if i not in deleted))
            law = rank_law(codec, space)
            direct = sum(abs(a - b) for a, b in zip(baseline, law)) / 2
            missed = sum(a for a, b in zip(baseline, law) if not b)
            assert direct == missed, 'complete affine partition deletion identity failed'
            worst = max(worst, direct)
        losses.append(worst)
    return tuple(losses)


def constrained_profiles(codec: PrefixCodec, space: Subspace, allowed_sets) -> dict:
    """Bounded exact robustness oracle; preserve complete allowed point sets.

    Affine spanning-point compression can preserve feasibility while removing
    robust stores. This oracle deliberately enumerates the actual choices.
    """
    if codec.width != space.width:
        raise ValueError('codec and subspace widths differ')
    sets = _allowed(space, allowed_sets)
    stores = {tuple(sorted(rows)) for rows in product(*sets)
              if Subspace(space.width, rows) == space}
    return {rows: deletion_profile(codec, rows) for rows in sorted(stores)}


@dataclass(slots=True)
class CodecRecords:
    # labels -> policy -> scaled law -> (scaled deletion profile, span index) -> rows
    groups: dict
    raw_counts: dict
    laws: tuple[tuple[int, ...], ...]
    comparable_space_pairs: int


def codec_records(codec: PrefixCodec, max_rows: int) -> CodecRecords:
    """Exhaustive stores grouped by fixed labels, law, profile and exact span.

    All masses use the common exact denominator 2**width. Equal profiles at
    distinct spans are retained for selecting a same-span robustness witness.
    """
    data = store_geometry(codec.width, max_rows)
    denominator = 1 << codec.width
    word_labels = tuple(codec.leaves.index(codec.decode(word)) for word in range(denominator))
    laws = []
    points = tuple(frozenset(space.words) for space in data.spaces)
    for space in data.spaces:
        law = counting_law(codec, space)
        assert law == rank_law(codec, space), 'counted and affine laws differ'
        laws.append(tuple(int(mass * denominator) for mass in law))
    losses = []
    comparable = 0
    for baseline, baseline_points in zip(laws, points):
        baseline_space = data.spaces[len(losses)]
        deepest = max(leaf.length for leaf, mass in zip(codec.leaves, baseline) if mass)
        mask = (1 << deepest) - 1
        baseline_projected_rank = Subspace(deepest, tuple(value & mask for value in baseline_space.basis)).rank
        row = []
        for reduced, reduced_points in zip(laws, points):
            if reduced_points <= baseline_points:
                numerator = sum(abs(a - b) for a, b in zip(baseline, reduced))
                missed = sum(a for a, b in zip(baseline, reduced) if not b)
                assert numerator == 2 * missed, 'complete affine partition deletion identity failed'
                reduced_space = data.spaces[len(row)]
                projected_rank = Subspace(deepest, tuple(value & mask for value in reduced_space.basis)).rank
                assert (missed == 0) == (projected_rank == baseline_projected_rank), 'zero-TV projection criterion failed'
                row.append(missed)
                comparable += 1
            else:
                row.append(-1)
        losses.append(tuple(row))
    allowed = {policy: frozenset(word for leaf in codec.leaves
                                 for word in allowed_words(codec, leaf, policy))
               for policy in Policy}
    groups = {}
    counts = dict.fromkeys(Policy, 0)
    profile_cache = {}
    for store in data.stores:
        labels = tuple(sorted(word_labels[word] for word in store.rows))
        law = laws[store.span]
        signature = store.span, store.deleted_spans
        if signature not in profile_cache:
            profile_cache[signature] = tuple(max(losses[store.span][i] for i in indices)
                                              for indices in store.deleted_spans)
        profile = profile_cache[signature]
        for policy in Policy:
            if all(word in allowed[policy] for word in store.rows):
                counts[policy] += 1
                records = groups.setdefault(labels, {}).setdefault(policy, {}).setdefault(law, {})
                records.setdefault((profile, store.span), store.rows)
    return CodecRecords(groups, counts, tuple(laws), comparable)


def pareto_profiles(profiles) -> tuple[tuple[int, ...], ...]:
    """Minimize the entire at-most-k loss vector, retaining all crossings."""
    profiles = tuple(sorted(set(profiles)))
    return tuple(profile for profile in profiles if not any(
        other != profile and all(a <= b for a, b in zip(other, profile)) for other in profiles))


def _rational(numerator: int, denominator: int) -> dict[str, int]:
    fraction = Fraction(numerator, denominator)
    return {'numerator': fraction.numerator, 'denominator': fraction.denominator}


def _vector(values, denominator):
    return [_rational(value, denominator) for value in values]


def _witness(codec, labels, law, rows, profile=None):
    denominator = 1 << codec.width
    result = {'width': codec.width,
              'leaves': [{'prefix': leaf.prefix, 'length': leaf.length} for leaf in codec.leaves],
              'labels': list(labels), 'rows': list(rows),
              'span_basis': list(Subspace(codec.width, rows).basis),
              'target_law': _vector(law, denominator)}
    if profile is not None:
        result['deletion_profile'] = _vector(profile, denominator)
    return result


def _witness_key(witness):
    return (witness['width'], len(witness['leaves']), len(witness['rows']),
            tuple((leaf['length'], leaf['prefix']) for leaf in witness['leaves']),
            tuple(witness['labels']), tuple(witness['rows']))


def run_study(max_depth: int = 4, max_rows: int = 4) -> dict:
    _bound(max_depth, 'max depth')
    _bound(max_rows, 'max rows')
    summaries = []
    witnesses = dict.fromkeys(('canonical_feasibility_gap', 'one_free_bit_feasibility_gap',
                              'same_law_robustness_difference', 'crossing_pareto_profiles'))
    robustness_key = None
    for width in range(max_depth + 1):
        data = store_geometry(width, max_rows)
        codecs = complete_codecs(width)
        stats = {policy: {'codec_store_pairs': 0, 'codec_labels_law_pairs': 0,
                          'distinct_deletion_profiles': 0, 'pareto_profiles': 0,
                          'groups_with_crossing_pareto_profiles': 0} for policy in Policy}
        digest = {policy: hashlib.sha256() for policy in Policy}
        budgets = {policy: [Counter() for _ in range(max_rows + 1)] for policy in Policy}
        canonical_gap = restricted_gap = robustness_groups = same_span_groups = 0
        comparable = 0
        label_groups = 0
        criterion_pairs = 0
        for codec_index, codec in enumerate(codecs):
            records = codec_records(codec, max_rows)
            candidates = tuple((law,
                                width - (min(x for x in law if x).bit_length() - 1),
                                tuple(width - (x.bit_length() - 1) if x else None for x in law))
                               for law in sorted(set(records.laws)))
            comparable += records.comparable_space_pairs
            label_groups += len(records.groups)
            for policy in Policy:
                stats[policy]['codec_store_pairs'] += records.raw_counts[policy]
            for labels, policies in sorted(records.groups.items()):
                arbitrary = policies.get(Policy.ARBITRARY, {})
                canonical = policies.get(Policy.CANONICAL, {})
                restricted = policies.get(Policy.ONE_FREE_BIT, {})
                # Check all candidate laws, including infeasible ones, rather
                # than checking only laws discovered by store enumeration.
                thresholds = _thresholds(codec, labels)
                for candidate, minimum_rank, projected_ranks in candidates:
                    criterion_pairs += 1
                    predicted = (len(labels) >= minimum_rank and all(candidate[i] for i in labels)
                                 and all(score >= projected_ranks[i]
                                         for _depth, score, i in thresholds))
                    assert predicted == (candidate in arbitrary), 'fixed-law threshold criterion disagrees with enumeration'
                canonical_gap += len(arbitrary.keys() - canonical.keys())
                restricted_gap += len(arbitrary.keys() - restricted.keys())
                for policy in Policy:
                    for law, stores in sorted(policies.get(policy, {}).items()):
                        profiles = set(profile for profile, _span in stores)
                        front = pareto_profiles(profiles)
                        stats[policy]['codec_labels_law_pairs'] += 1
                        stats[policy]['distinct_deletion_profiles'] += len(profiles)
                        stats[policy]['pareto_profiles'] += len(front)
                        stats[policy]['groups_with_crossing_pareto_profiles'] += len(front) > 1
                        for budget in range(len(labels) + 1):
                            budgets[policy][budget][min(profile[budget] for profile in front)] += 1
                        payload = [codec_index, labels, law, front]
                        digest[policy].update((json.dumps(payload, separators=(',', ':')) + '\n').encode())
                        if len(front) > 1:
                            selected = [next((span, rows) for (profile, span), rows in stores.items()
                                             if profile == chosen) for chosen in front[:2]]
                            witness = _witness(codec, labels, law, selected[0][1], front[0])
                            witness['alternative'] = _witness(codec, labels, law, selected[1][1], front[1])
                            witness['policy'] = policy.value
                            previous = witnesses['crossing_pareto_profiles']
                            if previous is None or _witness_key(witness) < _witness_key(previous):
                                witnesses['crossing_pareto_profiles'] = witness
                for law, stores in sorted(arbitrary.items()):
                    first_profile, first_span = next(iter(stores))
                    first_rows = stores[first_profile, first_span]
                    for policy, name in ((Policy.CANONICAL, 'canonical_feasibility_gap'),
                                         (Policy.ONE_FREE_BIT, 'one_free_bit_feasibility_gap')):
                        if law not in policies.get(policy, {}):
                            witness = _witness(codec, labels, law, first_rows, first_profile)
                            witness[policy.value + '_laws'] = [_vector(value, 1 << width)
                                                            for value in sorted(policies.get(policy, {}))]
                            previous = witnesses[name]
                            if previous is None or _witness_key(witness) < _witness_key(previous):
                                witnesses[name] = witness
                    profiles = {profile for profile, _span in stores}
                    if len(profiles) < 2:
                        continue
                    robustness_groups += 1
                    by_span = {}
                    for (profile, span), rows in stores.items():
                        by_span.setdefault(span, {})[profile] = rows
                    same = next((values for values in by_span.values() if len(values) > 1), None)
                    same_span_groups += same is not None
                    choices = list(same.items())[:2] if same is not None else [(first_profile, first_rows),
                        next((profile, rows) for (profile, _span), rows in stores.items()
                             if profile != first_profile)]
                    witness = _witness(codec, labels, law, choices[0][1], choices[0][0])
                    witness['alternative'] = _witness(codec, labels, law, choices[1][1], choices[1][0])
                    witness['same_span'] = same is not None
                    key = (not witness['same_span'],) + _witness_key(witness)
                    if robustness_key is None or key < robustness_key:
                        witnesses['same_law_robustness_difference'] = witness
                        robustness_key = key
        summaries.append({'ambient_width': width, 'complete_codecs': len(codecs),
            'ambient_subspaces': len(data.spaces), 'raw_word_multisets': len(data.stores),
            'raw_multisets_by_row_count': [sum(len(store.rows) == m for store in data.stores)
                                          for m in range(max_rows + 1)],
            'codec_store_pairs': len(codecs) * len(data.stores),
            'codec_label_multisets': label_groups,
            'comparable_subspace_pairs_checked': comparable,
            'fixed_law_criterion_pairs_checked': criterion_pairs,
            'fixed_law_criterion_mismatches': 0,
            'arbitrary_laws_missing_canonical': canonical_gap,
            'arbitrary_laws_missing_one_free_bit': restricted_gap,
            'same_labels_law_groups_with_robustness_difference': robustness_groups,
            'same_labels_law_groups_with_same_span_robustness_difference': same_span_groups,
            'policies': {policy.value: {**stats[policy], 'pareto_catalog_sha256': digest[policy].hexdigest(),
                'minimum_tv_by_budget': [{'budget': budget,
                    'values': [{'tv': _rational(tv, 1 << width), 'groups': count}
                               for tv, count in sorted(values.items())]}
                    for budget, values in enumerate(budgets[policy])]}
                         for policy in Policy}})
    source_paths = (Path(__file__), Path(geometry.__file__))
    rank_witness = None
    compression_witness = None
    if max_depth >= 3 and max_rows >= 3:
        codec = PrefixCodec(3, (Leaf(0, 1), Leaf(1, 2), Leaf(3, 3), Leaf(7, 3)))
        baseline = rank_law(codec, Subspace(3, (1, 3, 4)))
        losses = []
        for kept in (1, 3):
            law = rank_law(codec, Subspace(3, (kept,)))
            loss = sum(abs(a - b) for a, b in zip(baseline, law)) / 2
            losses.append(_rational(loss.numerator, loss.denominator))
        rank_witness = {'leaves': [{'prefix': leaf.prefix, 'length': leaf.length} for leaf in codec.leaves],
                        'rows': [1, 3, 4], 'kept_rows': [[1], [3]],
                        'projected_ranks': [[1, 1, 1], [1, 1, 1]], 'losses': losses}
        if max_rows >= 4:
            codec = PrefixCodec(3, (Leaf(0, 3), Leaf(2, 3), Leaf(4, 3), Leaf(6, 3), Leaf(1, 1)))
            space = Subspace(3, (1, 2, 4))
            compression_witness = {'width': 3, 'row_labels': [4] * 4,
                'leaves': [{'prefix': leaf.prefix, 'length': leaf.length} for leaf in codec.leaves]}
            for name, allowed in (('full', (1, 3, 5, 7)), ('compressed', (1, 3, 5))):
                profiles = constrained_profiles(codec, space, (allowed,) * 4)
                rows, profile = min(profiles.items(), key=lambda item: (item[1][1], item[0]))
                best = profile[1]
                compression_witness[name] = {'allowed_words': list(allowed), 'rows': list(rows),
                    'deletion_profile': [_rational(x.numerator, x.denominator) for x in profile],
                    'best_one_deletion_tv': _rational(best.numerator, best.denominator),
                    'feasible_word_multisets': len(profiles)}
    return {'schema_version': 1, 'bounds': {'max_depth': max_depth, 'max_rows': max_rows},
            'model': 'exact uniform span of indexed stored representatives; distinct prefix leaves',
            'provenance': {'baseline_commit': '198228a',
                           'source_sha256': {path.parent.name + '/' + path.name:
                                             hashlib.sha256(path.read_bytes()).hexdigest() for path in source_paths}},
            'widths': summaries, 'witnesses': witnesses,
            'rank_profile_insufficiency_witness': rank_witness,
            'affine_fiber_compression_witness': compression_witness}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-depth', type=int, choices=range(5), default=4)
    parser.add_argument('--max-rows', type=int, choices=range(5), default=4)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args(argv)
    payload = json.dumps(run_study(args.max_depth, args.max_rows), indent=2, sort_keys=True) + '\n'
    if args.output:
        args.output.write_text(payload)
    else:
        print(payload, end='')


if __name__ == '__main__':
    main()
