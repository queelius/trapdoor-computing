"""Literal XOR-set and physical-deletion oracles independent of rank code."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys

import pytest


def api():
    path = Path(__file__).with_name('run.py')
    assert path.is_file(), 'the fixed-label study is not implemented'
    name = 'research_fixed_label_codecs'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def xor_span(rows):
    points = {0}
    for row in rows:
        points |= {point ^ row for point in tuple(points)}
    return points


def literal_law(codec, rows):
    points = xor_span(rows)
    counts = Counter()
    for point in points:
        bits = tuple((point >> j) & 1 for j in range(codec.width))
        matches = [i for i, leaf in enumerate(codec.leaves)
                   if bits[:leaf.length] == tuple((leaf.prefix >> j) & 1
                                                   for j in range(leaf.length))]
        assert len(matches) == 1
        counts[matches[0]] += 1
    return tuple(F(counts[i], len(points)) for i in range(len(codec.leaves)))


def literal_profile(codec, rows):
    baseline = literal_law(codec, rows)
    maxima = []
    for budget in range(len(rows) + 1):
        losses = []
        for count in range(budget + 1):
            for deleted in combinations(range(len(rows)), count):
                law = literal_law(codec, tuple(row for i, row in enumerate(rows)
                                              if i not in deleted))
                losses.append(sum(abs(a - b) for a, b in zip(baseline, law)) / 2)
        maxima.append(max(losses))
    return tuple(maxima)


def test_physical_duplicate_deletion_and_zero_rows():
    s = api()
    codec = s.PrefixCodec(1, (s.Leaf(0, 1), s.Leaf(1, 1)))
    assert s.deletion_profile(codec, ()) == (F(0),)
    assert s.deletion_profile(codec, (0, 0)) == (F(0), F(0), F(0))
    assert s.deletion_profile(codec, (1, 1)) == (F(0), F(0), F(1, 2))
    assert s.deletion_profile(codec, (0, 1)) == (F(0), F(1, 2), F(1, 2))
    root = s.PrefixCodec(0, (s.Leaf(0, 0),))
    assert s.deletion_profile(root, (0, 0, 0)) == (F(0),) * 4


def test_policy_is_derived_from_leaf_structure_and_restrictions():
    s = api()
    c = s.PrefixCodec(3, (s.Leaf(0, 2), s.Leaf(2, 2), s.Leaf(1, 1)))
    assert s.allowed_words(c, c.leaves[2], s.Policy.CANONICAL) == (1,)
    assert s.allowed_words(c, c.leaves[2], s.Policy.ONE_FREE_BIT) == (1, 3)
    assert s.allowed_words(c, c.leaves[2], s.Policy.ARBITRARY) == (1, 3, 5, 7)
    forbidden = s.PrefixCodec(1, (s.Leaf(0, 1), s.Leaf(1, 1, may_store=False)))
    assert s.allowed_words(forbidden, forbidden.leaves[1], s.Policy.ARBITRARY) == ()
    with pytest.raises(ValueError):
        s.allowed_words(c, s.Leaf(0, 0), s.Policy.ARBITRARY)
    with pytest.raises(TypeError):
        s.allowed_words(c, c.leaves[0], 'canonical')


def test_fixed_u_state_dp_matches_independent_cartesian_oracle():
    s = api()
    for width in range(3):
        domain = tuple(range(1 << width))
        allowed_sets = ((), (0,), domain, domain[1:])
        for size in range(4):
            for allowed in product(allowed_sets, repeat=size):
                for space in s.all_subspaces(width):
                    feasible = any(xor_span(rows) == set(space.words)
                                   for rows in product(*allowed))
                    assert s.fixed_u_feasible(space, allowed) == feasible
                    assert s.fixed_u_bruteforce(space, allowed) == feasible
    assert s.fixed_u_feasible(s.Subspace(1, (1,)), ((0, 1), (0, 1)))


def test_profiles_match_literal_physical_oracle_for_all_small_ordered_stores():
    s = api()
    for width in range(3):
        for codec in s.complete_codecs(width):
            for size in range(4):
                for rows in product(range(1 << width), repeat=size):
                    assert s.deletion_profile(codec, rows) == literal_profile(codec, rows)


@pytest.mark.parametrize('width,rows,error', [(-1, 2, ValueError), (5, 2, ValueError),
    (True, 2, TypeError), (1.5, 2, TypeError), (2, -1, ValueError),
    (2, 5, ValueError), (2, False, TypeError)])
def test_store_enumeration_validates_bounds(width, rows, error):
    with pytest.raises(error):
        api().store_geometry(width, rows)


def test_allowed_set_oracle_rejects_invalid_words_and_row_counts():
    s = api()
    for oracle in (s.fixed_u_feasible, s.fixed_u_bruteforce):
        with pytest.raises(ValueError):
            oracle(s.Subspace(2, (1,)), ((4,),))
        with pytest.raises(TypeError):
            oracle(s.Subspace(2, (1,)), ((True,),))
        with pytest.raises(ValueError):
            oracle(s.Subspace(2, (1,)), ((1,),) * 5)
    with pytest.raises(ValueError):
        s.deletion_profile(s.complete_codecs(1)[0], (2,))


def test_multisets_retain_multiplicity_and_match_ordered_stores():
    s = api()
    for width in range(3):
        geometry = s.store_geometry(width, 3)
        expected = {tuple(sorted(rows)) for size in range(4)
                    for rows in product(range(1 << width), repeat=size)}
        assert {store.rows for store in geometry.stores} == expected
        for store in geometry.stores:
            assert set(geometry.spaces[store.span].words) == xor_span(store.rows)
            for k, indices in enumerate(store.deleted_spans):
                expected_spans = {frozenset(xor_span(tuple(row for i, row in enumerate(store.rows)
                    if i not in deleted))) for count in range(k + 1)
                    for deleted in combinations(range(len(store.rows)), count)}
                assert {frozenset(geometry.spaces[i].words) for i in indices} == expected_spans


def test_fixed_label_feasibility_and_pareto_records_match_ordered_oracle():
    s = api()
    for codec in s.complete_codecs(2):
        actual = s.codec_records(codec, 3)
        expected = {}
        for size in range(4):
            for rows in product(range(4), repeat=size):
                labels = tuple(sorted(codec.leaves.index(codec.decode(row)) for row in rows))
                law = literal_law(codec, rows)
                profile = literal_profile(codec, rows)
                for policy in s.Policy:
                    if all(row in s.allowed_words(codec, codec.decode(row), policy) for row in rows):
                        expected.setdefault((labels, policy, law), set()).add(profile)
        observed = {}
        for labels, policies in actual.groups.items():
            for policy, laws in policies.items():
                for law, stores in laws.items():
                    observed[labels, policy, tuple(F(x, 4) for x in law)] = {
                        tuple(F(x, 4) for x in profile) for profile, _span in stores}
        assert observed == expected


def test_smallest_prior_depth_two_gap_and_bounded_report():
    s = api()
    report = s.run_study(2, 2)
    assert [r['raw_word_multisets'] for r in report['widths']] == [3, 6, 15]
    assert [r['codec_store_pairs'] for r in report['widths']] == [3, 12, 75]
    gap = report['witnesses']['canonical_feasibility_gap']
    assert gap['width'] == 2
    assert len(gap['leaves']) == 3
    assert len(gap['rows']) == 2
    assert gap['target_law'] not in gap['canonical_laws']
    assert s.run_study(1, 1)['witnesses']['canonical_feasibility_gap'] is None
    assert s.run_study(0, 0)['widths'][0]['policies']['arbitrary']['codec_labels_law_pairs'] == 1


def test_pareto_keeps_crossing_profiles_and_removes_dominated_ones():
    s = api()
    assert s.pareto_profiles(((0, 2, 3), (0, 1, 4), (0, 2, 4), (0, 2, 3))) == ((0, 1, 4), (0, 2, 3))


def test_cli_is_deterministic_and_preserves_json_output(tmp_path):
    path = Path(__file__).with_name('run.py')
    command = [sys.executable, str(path), '--max-depth', '1', '--max-rows', '2']
    first = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    output = tmp_path / 'result.json'
    subprocess.run(command + ['--output', str(output)], check=True, capture_output=True)
    assert first == output.read_text()
    assert json.loads(first)['bounds'] == {'max_depth': 1, 'max_rows': 2}
    failed = subprocess.run(command + ['--max-depth', '5'], capture_output=True)
    assert failed.returncode != 0


def test_prefix_threshold_criterion_matches_fixed_u_independent_oracle():
    s = api()
    for width in range(3):
        for codec in s.complete_codecs(width):
            for size in range(4):
                for labels in product(range(len(codec.leaves)), repeat=size):
                    allowed = tuple(s.allowed_words(codec, codec.leaves[i], s.Policy.ARBITRARY)
                                    for i in labels)
                    for space in s.all_subspaces(width):
                        expected = any(xor_span(rows) == set(space.words)
                                       for rows in product(*allowed))
                        assert s.prefix_feasible(codec, labels, space) == expected


def test_fixed_law_criterion_matches_enumeration_and_rejects_unrealizable_target():
    s = api()
    for codec in s.complete_codecs(2):
        records = s.codec_records(codec, 3)
        catalog = {literal_law(codec, space.basis) for space in s.all_subspaces(2)}
        for labels, policies in records.groups.items():
            feasible = {tuple(F(x, 4) for x in law) for law in policies[s.Policy.ARBITRARY]}
            for law in catalog:
                assert s.fixed_law_feasible(codec, labels, law) == (law in feasible)
    c = s.PrefixCodec(1, (s.Leaf(0, 1), s.Leaf(1, 1)))
    assert not s.fixed_law_feasible(c, (0, 1), (F(1, 3), F(2, 3)))
    assert not s.fixed_law_feasible(c, (1,), (F(0), F(1)))
    assert s.fixed_law_feasible(c, (), (F(1), F(0)))
    assert not s.fixed_law_feasible(c, (), (F(1, 2), F(1, 2)))
    with pytest.raises(ValueError):
        s.prefix_feasible(c, (2,), s.Subspace(1, (1,)))
    with pytest.raises(ValueError):
        s.prefix_feasible(c, (1,), s.Subspace(2, (1,)))
    with pytest.raises(TypeError):
        s.fixed_law_feasible(c, (True,), (F(1), F(0)))
    with pytest.raises(TypeError):
        s.fixed_law_feasible(c, (), (1.0, 0.0))
    with pytest.raises(ValueError):
        s.fixed_law_feasible(c, (), (F(1),))
    forbidden = s.PrefixCodec(1, (s.Leaf(0, 1), s.Leaf(1, 1, may_store=False)))
    assert not s.prefix_feasible(forbidden, (1,), s.Subspace(1, (1,)))
    assert not s.fixed_law_feasible(forbidden, (1,), (F(1, 2), F(1, 2)))


def test_equal_projection_ranks_do_not_determine_nonzero_deletion_tv():
    s = api()
    c = s.PrefixCodec(3, (s.Leaf(0, 1), s.Leaf(1, 2), s.Leaf(3, 3), s.Leaf(7, 3)))
    baseline = literal_law(c, (1, 3, 4))
    losses = [sum(abs(a - b) for a, b in zip(baseline, literal_law(c, (row,)))) / 2
              for row in (1, 3)]
    assert losses == [F(1, 4), F(3, 8)]
    report = s.run_study(3, 3)
    assert report['rank_profile_insufficiency_witness']['losses'] == [
        {'numerator': 1, 'denominator': 4}, {'numerator': 3, 'denominator': 8}]
    assert all(row['fixed_law_criterion_mismatches'] == 0 for row in report['widths'])


def test_minimum_tv_histograms_count_only_groups_with_enough_rows():
    report = api().run_study(0, 2)
    expected = [{'budget': 0, 'values': [{'tv': {'numerator': 0, 'denominator': 1}, 'groups': 3}]},
                {'budget': 1, 'values': [{'tv': {'numerator': 0, 'denominator': 1}, 'groups': 2}]},
                {'budget': 2, 'values': [{'tv': {'numerator': 0, 'denominator': 1}, 'groups': 1}]}]
    for policy in report['widths'][0]['policies'].values():
        assert policy['minimum_tv_by_budget'] == expected


def test_repeated_label_depth_two_gap_and_exact_full_store_count():
    s = api()
    c = s.PrefixCodec(2, (s.Leaf(0, 2), s.Leaf(2, 2), s.Leaf(1, 1)))
    labels = (2, 2)
    assert literal_law(c, (1, 3)) == (F(1, 4), F(1, 4), F(1, 2))
    assert literal_law(c, (1, 1)) == (F(1, 2), F(0), F(1, 2))
    assert s.fixed_law_feasible(c, labels, (F(1, 4), F(1, 4), F(1, 2)))
    groups = s.codec_records(c, 2).groups[labels]
    assert (1, 1, 2) not in groups[s.Policy.CANONICAL]
    assert (1, 1, 2) in groups[s.Policy.ONE_FREE_BIT]
    data = s.store_geometry(4, 4)
    assert len(data.stores) == 4845
    assert [sum(len(store.rows) == count for store in data.stores) for count in range(5)] == [1, 16, 136, 816, 3876]


def test_affine_spanning_point_compression_changes_best_deletion_robustness():
    s = api()
    c = s.PrefixCodec(3, (s.Leaf(0, 3), s.Leaf(2, 3), s.Leaf(4, 3),
                           s.Leaf(6, 3), s.Leaf(1, 1)))
    full = ((1, 3, 5, 7),) * 4
    compressed = ((1, 3, 5),) * 4
    space = s.Subspace(3, (1, 2, 4))
    for allowed, best in ((full, F(0)), (compressed, F(1, 4))):
        expected = {tuple(sorted(rows)): literal_profile(c, rows)
                    for rows in product(*allowed) if xor_span(rows) == set(range(8))}
        actual = s.constrained_profiles(c, space, allowed)
        assert actual == expected
        assert min(profile[1] for profile in actual.values()) == best
    report = s.run_study(3, 4)
    witness = report['affine_fiber_compression_witness']
    assert witness['full']['best_one_deletion_tv'] == {'numerator': 0, 'denominator': 1}
    assert witness['compressed']['best_one_deletion_tv'] == {'numerator': 1, 'denominator': 4}


def test_depth_four_one_free_bit_policy_has_crossing_pareto_profiles():
    s = api()
    c = s.PrefixCodec(4, (s.Leaf(0, 2), s.Leaf(2, 3), s.Leaf(6, 4),
                           s.Leaf(14, 4), s.Leaf(1, 1)))
    target = (4, 2, 0, 2, 8)
    laws = s.codec_records(c, 4).groups[(0, 3, 4, 4)]
    one_bit_profiles = {profile for profile, _span in laws[s.Policy.ONE_FREE_BIT][target]}
    assert s.pareto_profiles(one_bit_profiles) == ((0, 2, 10, 12, 12), (0, 4, 8, 12, 12))
    assert literal_profile(c, (0, 1, 3, 14)) == (F(0), F(1, 8), F(5, 8), F(3, 4), F(3, 4))
    assert literal_profile(c, (1, 1, 4, 14)) == (F(0), F(1, 4), F(1, 2), F(3, 4), F(3, 4))
    arbitrary_profiles = {profile for profile, _span in laws[s.Policy.ARBITRARY][target]}
    assert len(s.pareto_profiles(arbitrary_profiles)) == 1


def test_cache_does_not_bypass_integer_validation():
    s = api()
    s.store_geometry(1, 2)
    with pytest.raises(TypeError):
        s.store_geometry(True, 2)
    with pytest.raises(TypeError):
        s.store_geometry(1.0, 2)
    with pytest.raises(TypeError):
        s.fixed_u_feasible(s.Subspace(1, (1,)), ((1, True),))


def test_main_stdout_and_file_roundtrip(tmp_path, capsys):
    s = api()
    s.main(['--max-depth', '0', '--max-rows', '0'])
    payload = capsys.readouterr().out
    assert json.loads(payload)['widths'][0]['raw_word_multisets'] == 1
    output = tmp_path / 'result.json'
    s.main(['--max-depth', '0', '--max-rows', '0', '--output', str(output)])
    assert output.read_text() == payload
    with pytest.raises(ValueError):
        s.constrained_profiles(s.complete_codecs(1)[0], s.Subspace(2, ()), ())
