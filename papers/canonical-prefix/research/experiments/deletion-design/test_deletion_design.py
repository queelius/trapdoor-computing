"""Independent raw-XOR/counting/Cartesian regressions for exact finite design."""
from collections import Counter
from fractions import Fraction
import importlib.util
from itertools import combinations, product
from pathlib import Path
import sys
import json
import subprocess

import pytest

SPEC = importlib.util.spec_from_file_location('deletion_design', Path(__file__).with_name('design.py'))
d = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = d
SPEC.loader.exec_module(d)


def xor_span(rows):
    points = {0}
    for row in rows:
        points |= {point ^ row for point in tuple(points)}
    return points


def raw_law(codec, points):
    counts = Counter()
    for point in points:
        labels = [i for i, leaf in enumerate(codec.leaves)
                  if point % (1 << leaf.length) == leaf.prefix]
        assert len(labels) == 1
        counts[labels[0]] += 1
    return tuple(Fraction(counts[i], len(points)) for i in range(len(codec.leaves)))


def brute_loss(codec, required, rows, budget):
    baseline = raw_law(codec, xor_span(required.basis))
    best = Fraction(0)
    for size in range(min(budget, len(rows)) + 1):
        for deleted in combinations(range(len(rows)), size):
            law = raw_law(codec, xor_span(row for i, row in enumerate(rows) if i not in deleted))
            best = max(best, sum(abs(a - b) for a, b in zip(baseline, law)) / 2)
    return best


def raw_choices(instance):
    required = xor_span(instance.required.basis)
    return tuple(tuple(sorted(point for point in
                            (slot.particular ^ delta for delta in xor_span(slot.directions))
                            if point in required and slot.leaf.may_store and
                            point % (1 << slot.leaf.length) == slot.leaf.prefix))
                 for slot in instance.slots)


def brute_optimum(instance, budget):
    scores = [(brute_loss(instance.codec, instance.required, rows, budget), rows)
              for rows in product(*raw_choices(instance))
              if xor_span(rows) == xor_span(instance.required.basis)]
    return min(scores) if scores else None


def comb(width):
    return d.PrefixCodec(width, tuple(d.Leaf((1 << length) - 1, length + 1)
                                    for length in range(width)) +
                         (d.Leaf((1 << width) - 1, width),))


def slot(codec, index, particular=None, directions=None):
    leaf = codec.leaves[index]
    return d.AffineSlot(leaf, leaf.prefix if particular is None else particular,
                        tuple(1 << i for i in range(leaf.length, codec.width))
                        if directions is None else directions)


def test_literal_comb_detects_bad_lines_that_hyperplanes_miss():
    # Hyperplane-only threshold cuts incorrectly accept rows (1,3,7).
    codec = comb(3)
    instance = d.Instance(codec, d.Subspace(3, (1, 2, 4)),
                          tuple(slot(codec, i) for i in (1, 2, 3)))
    rows = (1, 3, 7)
    for evaluator in (d.direct_loss, d.realized_flat_loss, d.occupancy_loss):
        assert evaluator(instance, rows, 2).value == Fraction(3, 8)
    bad = d.maximal_bad_spaces(instance, Fraction(1, 4))
    assert {frozenset(space.words) for space in bad} == {
        frozenset((0, 3)), frozenset((0, 7)), frozenset((0, 2, 4, 6))}
    assert not d.threshold_holds(instance, rows, 2, Fraction(1, 4))
    assert all(sum(row not in space.words for row in rows) >= 3
               for space in bad if space.rank == 2)


@pytest.mark.parametrize('budget', (0, 1, 2, 3, 5))
def test_duplicate_rows_are_indexed_and_budget_is_clipped(budget):
    codec = d.PrefixCodec(1, (d.Leaf(0, 1), d.Leaf(1, 1)))
    instance = d.Instance(codec, d.Subspace(1, (1,)), (slot(codec, 1),) * 3)
    expected = Fraction(1, 2) if budget >= 3 else Fraction(0)
    for evaluator in (d.direct_loss, d.realized_flat_loss, d.occupancy_loss):
        assert evaluator(instance, (1, 1, 1), budget).value == expected
    result = d.optimize(instance, budget)
    assert result.value == expected and result.rows == (1, 1, 1)


def test_empty_root_law_does_not_replace_exact_required_span():
    codec = d.PrefixCodec(2, (d.Leaf(0, 0),))
    zero = d.AffineSlot(codec.leaves[0], 0, ())
    assert d.optimize(d.Instance(codec, d.Subspace(2, (1,)), (zero,)), 0).value is None
    empty = d.Instance(codec, d.Subspace(2, ()), ())
    assert d.optimize(empty, 10).rows == ()
    assert d.optimize(empty, 10).value == 0
    assert d.optimize(d.Instance(codec, empty.required, (zero, zero)), 1).rows == (0, 0)


def test_forbidden_leaf_and_empty_affine_intersection_are_infeasible():
    codec = d.PrefixCodec(2, (d.Leaf(0, 1), d.Leaf(1, 1, may_store=False)))
    assert d.optimize(d.Instance(codec, d.Subspace(2, (1,)),
                                (slot(codec, 1),)), 0).value is None
    allowed_codec = comb(2)
    outside = d.AffineSlot(allowed_codec.leaves[0], 2, ())
    assert d.optimize(d.Instance(allowed_codec, d.Subspace(2, (1,)),
                                (outside,)), 0).value is None


def test_wide_affine_restrictions_enumerate_only_small_required_space(monkeypatch):
    # Expanding the ambient restriction would allocate 2**64 points even for
    # U={0}. Guard that expansion before allocation, then assert real choices
    # and spanning witnesses rather than the instrumentation itself.
    original_words = d.Subspace.words.fget

    def guarded_words(space):
        assert space.rank <= 2, 'expanded a large affine direction span before intersecting U'
        return original_words(space)

    monkeypatch.setattr(d.Subspace, 'words', property(guarded_words))
    root = d.PrefixCodec(64, (d.Leaf(0, 0),))
    directions = tuple(1 << bit for bit in range(64))
    zero = d.Instance(root, d.Subspace(64, ()),
                      (d.AffineSlot(root.leaves[0], 0, directions),))
    assert zero.choices == ((0,),)
    assert d.optimize(zero, 0).rows == (0,)
    assert d.optimize(zero, 0).value == 0

    first, second = (1 << 63) | 1, (1 << 62) | 2
    required = d.Subspace(64, (first, second))
    affine = d.AffineSlot(root.leaves[0], 1, directions[1:])
    restricted = d.Instance(root, required, (affine, affine))
    assert restricted.choices == ((first, first ^ second),) * 2
    result = d.optimize(restricted, 1)
    assert set(result.rows) == {first, first ^ second}
    assert result.value == 0

    dense = d.AffineSlot(root.leaves[0], first, (first ^ second,))
    dense_restriction = d.Instance(root, required, (dense, dense))
    assert dense_restriction.choices == ((second, first),) * 2
    assert d.optimize(dense_restriction, 1).rows == (second, first)

    codec = d.PrefixCodec(64, (d.Leaf(0, 1), d.Leaf(1, 1)))
    full = d.AffineSlot(codec.leaves[1], 0, directions)
    labelled = d.Instance(codec, required, (full, full))
    assert labelled.choices == ((first, first ^ second),) * 2
    assert d.optimize(labelled, 1).value == 0
    assert d.optimize(labelled, 2).value == Fraction(1, 2)


def test_strict_threshold_and_total_deletion():
    codec = d.PrefixCodec(2, tuple(d.Leaf(i, 2) for i in range(4)))
    instance = d.Instance(codec, d.Subspace(2, (1, 2)),
                          (slot(codec, 1), slot(codec, 2)))
    assert d.threshold_holds(instance, (1, 2), 1, Fraction(1, 2))
    assert not d.threshold_holds(instance, (1, 2), 2, Fraction(1, 2))
    assert {space.rank for space in d.maximal_bad_spaces(instance, Fraction(1, 2))} == {0}
    assert d.direct_loss(instance, (1, 2), 2).value == Fraction(3, 4)


@pytest.mark.parametrize('restricted', (False, True))
def test_dp_matches_raw_cartesian_noncoordinate_and_same_label_restrictions(restricted):
    codec = comb(4)
    slots = (slot(codec, 0), slot(codec, 0), slot(codec, 1), slot(codec, 2))
    if restricted:
        slots = (slot(codec, 0, 0, (2, 8)), slot(codec, 0, 0, (4, 8)),
                 slot(codec, 1), slot(codec, 2))
    instance = d.Instance(codec, d.Subspace(4, (3, 5, 9)), slots)
    assert instance.choices == raw_choices(instance)
    for budget in range(5):
        expected = brute_optimum(instance, budget)
        actual = d.optimize(instance, budget)
        assert actual.value == (None if expected is None else expected[0])
        if expected:
            assert actual.rows in tuple(product(*raw_choices(instance)))
            assert xor_span(actual.rows) == xor_span(instance.required.basis)
            assert brute_loss(codec, instance.required, actual.rows, budget) == actual.value


def test_all_evaluators_match_independent_store_and_deletion_enumeration():
    codec = comb(3)
    instance = d.Instance(codec, d.Subspace(3, (1, 2, 4)),
                          (slot(codec, 0), slot(codec, 1), slot(codec, 2), slot(codec, 3)))
    for rows in product(*raw_choices(instance)):
        if xor_span(rows) != set(range(8)):
            continue
        for budget in range(5):
            expected = brute_loss(codec, instance.required, rows, budget)
            for evaluator in (d.direct_loss, d.realized_flat_loss, d.occupancy_loss):
                result = evaluator(instance, rows, budget)
                assert result.value == expected
                assert len(result.deleted) <= budget
                survivors = tuple(row for i, row in enumerate(rows) if i not in result.deleted)
                assert set(result.space.words) == xor_span(survivors)
                baseline, after = raw_law(codec, set(range(8))), raw_law(codec, xor_span(survivors))
                assert sum(abs(a - b) for a, b in zip(baseline, after)) / 2 == result.value
            assert d.threshold_holds(instance, rows, budget, expected)
            if expected:
                assert not d.threshold_holds(instance, rows, budget, expected - Fraction(1, 8))


def test_invalid_contracts_are_rejected():
    codec = comb(2)
    instance = d.Instance(codec, d.Subspace(2, (1, 2)), (slot(codec, 1), slot(codec, 2)))
    with pytest.raises(ValueError):
        d.direct_loss(instance, (1,), 0)
    with pytest.raises(ValueError):
        d.direct_loss(instance, (1, 1), 0)
    with pytest.raises(ValueError):
        d.direct_loss(instance, (1, 3), -1)
    with pytest.raises(TypeError):
        d.optimize(instance, True)
    with pytest.raises(ValueError):
        d.Instance(codec, d.Subspace(3, (1,)), ())
    with pytest.raises(ValueError):
        d.Instance(codec, instance.required, (d.AffineSlot(d.Leaf(0, 0), 0, ()),))
    with pytest.raises(ValueError):
        d.Instance(codec, instance.required, (d.AffineSlot(codec.leaves[0], 4, ()),))


def test_runner_multiset_baseline_preserves_affine_slot_restrictions():
    spec = importlib.util.spec_from_file_location('deletion_runner', Path(__file__).with_name('run.py'))
    runner = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = runner
    spec.loader.exec_module(runner)
    codec = d.PrefixCodec(3, (d.Leaf(0, 0),))
    first = d.AffineSlot(codec.leaves[0], 0, (1,))
    second = d.AffineSlot(codec.leaves[0], 0, (2,))
    different = d.Instance(codec, d.Subspace(3, (1, 2)), (first, second))
    assert set(runner.independent_stores(different)) == {(0, 0), (0, 2), (1, 0), (1, 2)}
    same = d.Instance(codec, different.required, (first, first))
    assert set(runner.independent_stores(same)) == {(0, 0), (0, 1), (1, 1)}


def test_runner_rank_only_and_maximum_distance_summaries_retain_orientation():
    # Same erasure rank profile and distance can have distinct decoder loss.
    spec = importlib.util.spec_from_file_location('deletion_runner', Path(__file__).with_name('run.py'))
    runner = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = runner
    spec.loader.exec_module(runner)
    report = runner.build_report('quick')
    case = next(entry for entry in report['cases'] if entry['family'] == 'comb' and
                entry['policy'] == 'full_tail' and entry['config']['width'] == 3 and
                [item['leaf'] for item in entry['config']['slots']] == [0, 1, 2, 3])
    witness = case['rank_only_counterexample']
    assert witness['rows_a'] == [2, 1, 3, 7]
    assert witness['rows_b'] == [4, 1, 3, 7]
    assert witness['rank_losses'] == [0, 1, 1, 2, 3]
    assert witness['severity_a'] == [[0, 1], [1, 8], [1, 4], [1, 2], [1, 2]]
    assert witness['severity_b'] == [[0, 1], [1, 4], [1, 4], [1, 2], [1, 2]]
    baseline = case['budgets'][1]['maximum_distance_baseline']
    assert baseline['distance'] == 1 and baseline['stores'] == 8
    assert baseline['best'] == [1, 8] and baseline['worst'] == [1, 4]
    assert baseline['tie_ambiguity'] and not baseline['strict_conflict']


def test_quick_cli_is_deterministic_and_checks_three_families(tmp_path):
    script = Path(__file__).with_name('run.py')
    output = tmp_path / 'results.json'
    subprocess.run([sys.executable, str(script), '--profile', 'quick', '--output', str(output)], check=True)
    first = output.read_bytes()
    report = json.loads(first)
    assert {entry['family'] for entry in report['cases']} == {'equal_depth', 'repeated_coarse', 'comb'}
    assert report['verification']['disagreements'] == 0
    assert report['verification']['feasible_stores'] > 0
    assert report['literal_comb']['loss'] == [3, 8]
    assert sorted(space['rank'] for space in report['literal_comb']['maximal_bad']) == [1, 1, 2]
    assert report['source_hashes']['geometry']
    subprocess.run([sys.executable, str(script), '--profile', 'quick', '--output', str(output)], check=True)
    assert output.read_bytes() == first
