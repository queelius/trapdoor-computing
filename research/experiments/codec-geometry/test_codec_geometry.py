"""Independent finite counts and explicit witnesses for the codec study."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

import pytest


def study_api():
    path = Path(__file__).with_name('run.py')
    assert path.is_file(), 'the exact codec geometry study is not implemented'
    name = 'research_codec_geometry'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def word(text):
    """Independent test coordinate convention: first printed bit is bit zero."""
    return sum(int(bit) << index for index, bit in enumerate(text))


def codec(study, width, leaves):
    return study.PrefixCodec(width, tuple(study.Leaf(word(s), len(s)) for s in leaves))


def direct_law(decoder, words):
    """Count by literal bit tuples, independently of the production decoder."""
    counts = Counter()
    for value in words:
        bits = tuple((value >> i) & 1 for i in range(decoder.width))
        matches = [leaf for leaf in decoder.leaves
                   if bits[:leaf.length] == tuple((leaf.prefix >> i) & 1
                                                  for i in range(leaf.length))]
        assert len(matches) == 1
        counts[matches[0]] += 1
    return tuple(F(counts[leaf], len(words)) for leaf in decoder.leaves)


def assert_preserves_every_point(study, decoder, source, construction):
    mapping = {x: construction.apply(x) for x in source.words}
    assert construction.source == source
    assert len(construction.basis_pairs) == source.rank
    assert set(mapping.values()) == set(construction.image.words)
    assert all(decoder.decode(x) == decoder.decode(y) for x, y in mapping.items())
    assert len(set(Counter(mapping.values()).values())) == 1
    assert direct_law(decoder, source.words) == direct_law(decoder, construction.image.words)
    for threshold in range(decoder.width + 1):
        all_deep = study.Subspace(decoder.width, tuple(
            x for x in source.words if decoder.decode(x).length >= threshold))
        chosen_deep = study.Subspace(decoder.width, tuple(
            pair.original for pair in construction.basis_pairs
            if pair.leaf.length >= threshold))
        assert all_deep == chosen_deep


def test_prefix_order_exact_counting_and_rank_formula():
    study = study_api()
    decoder = codec(study, 2, ('00', '01', '1'))
    assert [decoder.decode(x).prefix for x in range(4)] == [0, 1, 2, 1]
    source = study.Subspace(2, (word('10'), word('11')))
    assert source.words == (0, 1, 2, 3)
    assert source.rank == 2
    assert study.counting_law(decoder, source) == (F(1, 4), F(1, 4), F(1, 2))
    assert study.rank_law(decoder, source) == (F(1, 4), F(1, 4), F(1, 2))
    assert study.Subspace(2, (3, 1, 3, 0)) == source
    assert study.Subspace(2, (2,)).words == (0, 2)


@pytest.mark.parametrize('width,leaves', [
    (2, ()), (2, ((0, 1),)), (2, ((0, 1), (0, 2), (1, 1))),
    (2, ((0, 1), (0, 1))), (1, ((0, 2), (1, 2), (2, 2), (3, 2))),
])
def test_invalid_prefix_codecs_are_rejected(width, leaves):
    study = study_api()
    with pytest.raises(ValueError):
        study.PrefixCodec(width, tuple(study.Leaf(*leaf) for leaf in leaves))


@pytest.mark.parametrize('bad', [-1, True, 1.5, '2'])
def test_bit_width_and_word_inputs_are_validated(bad):
    study = study_api()
    with pytest.raises((TypeError, ValueError)):
        study.Subspace(bad, ())
    with pytest.raises((TypeError, ValueError)):
        study.Subspace(2, (bad,))
    with pytest.raises((TypeError, ValueError)):
        study.Leaf(0, bad)


def test_root_leaf_zero_subspace_and_ambient_width_boundaries():
    study = study_api()
    for width in (0, 3):
        decoder = codec(study, width, ('',))
        for source in (study.Subspace(width, ()), study.Subspace(width, tuple(1 << i for i in range(width)))):
            assert study.rank_law(decoder, source) == (F(1),)
            for construct in (study.adapted_canonicalization, study.fiber_canonicalization):
                result = construct(decoder, source)
                assert_preserves_every_point(study, decoder, source, result)
                assert result.image.words == (0,)
            minimum = study.minimum_realization(decoder, source)
            assert minimum.minimum_generators == 0
            assert minimum.canonical_leaves == ()
    with pytest.raises(ValueError):
        study.Subspace(2, (4,))
    with pytest.raises(ValueError):
        study.Leaf(2, 1)
    with pytest.raises(ValueError):
        study.counting_law(codec(study, 2, ('',)), study.Subspace(3, ()))


def test_affine_fiber_uses_points_and_handles_inconsistent_prefix():
    study = study_api()
    decoder = codec(study, 3, ('0', '10', '11'))
    source = study.Subspace(3, (1, 4))
    fiber = study.affine_fiber(source, decoder.leaves[1])
    assert fiber is not None
    assert fiber.particular == 1
    assert fiber.directions == (4,)
    assert set(fiber.spanning_points) == {1, 5}
    assert all(decoder.decode(point) == decoder.leaves[1] for point in fiber.spanning_points)
    assert decoder.decode(fiber.directions[0]) != decoder.leaves[1]
    assert study.affine_fiber(source, decoder.leaves[2]) is None
    assert study.rank_law(decoder, source) == (F(1, 2), F(1, 2), F(0))


def test_noncanonical_input_requires_independence_on_original_points():
    study = study_api()
    decoder = codec(study, 4, ('00', '010', '011', '100', '101', '1100', '1101', '111'))
    source = study.Subspace(4, tuple(word(x) for x in ('1000', '0110', '0101')))
    target = (F(1, 4), F(1, 8), F(1, 8), F(1, 8), F(1, 8), F(0), F(1, 8), F(1, 8))
    assert study.counting_law(decoder, source) == target
    for construct in (study.adapted_canonicalization, study.fiber_canonicalization):
        assert_preserves_every_point(study, decoder, source, construct(decoder, source))
    greedy = study.Subspace(4, tuple(word(x) for x in ('1101', '1000', '0100')))
    assert study.counting_law(decoder, greedy) == (F(1, 4), F(1, 4), F(0), F(1, 4), F(0), F(1, 8), F(1, 8), F(0))
    all_hit = study.Subspace(4, tuple(leaf.prefix for leaf, mass in zip(decoder.leaves, target) if mass))
    assert all_hit.rank == 4
    assert study.counting_law(decoder, all_hit) != target


def test_minimum_generators_uses_deepest_hit_projection():
    study = study_api()
    decoder = codec(study, 5, ('00', '01', '1'))
    source = study.Subspace(5, (1, 2, 4, 8, 16))
    result = study.minimum_realization(decoder, source)
    assert result.original == source
    assert result.projected.rank == 2
    assert result.minimum_generators == 2
    assert result.construction.image.rank == 2
    assert len(result.canonical_leaves) == 2
    assert {leaf.prefix for leaf in result.canonical_leaves} == {1, 2}
    assert study.counting_law(decoder, result.construction.image) == (F(1, 4), F(1, 4), F(1, 2))


def test_fixed_training_multiset_and_forbidden_reject_are_real_obstructions():
    study = study_api()
    decoder = codec(study, 2, ('00', '01', '1'))
    rows = (word('10'), word('11'))
    assert tuple(decoder.decode(row) for row in rows) == (decoder.leaves[2],) * 2
    original = study.Subspace(2, rows)
    canonical = study.Subspace(2, tuple(decoder.decode(row).prefix for row in rows))
    assert study.counting_law(decoder, original) == (F(1, 4), F(1, 4), F(1, 2))
    assert study.counting_law(decoder, canonical) == (F(1, 2), F(0), F(1, 2))
    rejecting = study.PrefixCodec(2, (
        study.Leaf(0, 2), study.Leaf(2, 2, kind=study.LeafKind.REJECT, may_store=False), study.Leaf(1, 1)))
    assert rejecting.decode(2).kind is study.LeafKind.REJECT
    assert study.fiber_canonicalization(rejecting, original).uses_forbidden_leaves
    allowed = [leaf.prefix for leaf in rejecting.leaves if leaf.may_store]
    for selected in product((False, True), repeat=len(allowed)):
        candidate = study.Subspace(2, tuple(x for x, take in zip(allowed, selected) if take))
        assert study.counting_law(rejecting, candidate) != study.counting_law(rejecting, original)


def test_all_small_complete_trees_and_subspaces_have_independent_expected_counts():
    study = study_api()
    for width, tree_count, space_count in ((0, 1, 1), (1, 2, 2), (2, 5, 5), (3, 26, 16)):
        trees = study.complete_codecs(width)
        spaces = study.all_subspaces(width)
        assert len(trees) == tree_count
        assert len(spaces) == space_count
        assert len(set(spaces)) == space_count
        for decoder in trees:
            for source in spaces:
                expected = direct_law(decoder, source.words)
                assert study.rank_law(decoder, source) == expected
                for construct in (study.adapted_canonicalization, study.fiber_canonicalization):
                    assert_preserves_every_point(study, decoder, source, construct(decoder, source))
                minimum = study.minimum_realization(decoder, source)
                assert study.counting_law(decoder, minimum.construction.image) == expected
                assert minimum.minimum_generators == max(m.denominator.bit_length() - 1 for m in expected if m)


def test_polynomial_construction_does_not_expand_a_high_rank_subspace():
    study = study_api()
    decoder = codec(study, 64, ('0', '10', '11'))
    source = study.Subspace(64, tuple(1 << index for index in range(64)))
    construction = study.fiber_canonicalization(decoder, source)
    assert len(construction.basis_pairs) == 64
    assert study.rank_law(decoder, construction.image) == (F(1, 2), F(1, 4), F(1, 4))
    for value in (0, 1, 2, 3, (1 << 64) - 1):
        assert decoder.decode(value) == decoder.decode(construction.apply(value))
    assert study.minimum_realization(decoder, source).minimum_generators == 2


def test_outside_subspace_and_malformed_leaf_metadata_fail_at_boundaries():
    study = study_api()
    decoder = codec(study, 2, ('0', '1'))
    result = study.fiber_canonicalization(decoder, study.Subspace(2, (1,)))
    with pytest.raises(ValueError, match='outside'):
        result.apply(2)
    with pytest.raises(ValueError):
        decoder.decode(4)
    with pytest.raises(TypeError):
        study.Leaf(0, 1, kind='reject')
    with pytest.raises(TypeError):
        study.Leaf(0, 1, may_store=1)
    with pytest.raises(TypeError):
        study.PrefixCodec(1, ('0', '1'))
    with pytest.raises(ValueError):
        study.affine_fiber(study.Subspace(1, ()), study.Leaf(0, 2))


def test_report_small_bounds_compare_all_canonical_and_arbitrary_laws():
    study = study_api()
    assert hasattr(study, 'run_study'), 'the reproducible enumeration report is missing'
    report = study.run_study(max_depth=2)
    payload = study.serialize_report(report)
    assert payload['schema_version'] == 1
    rows = payload['enumeration']
    assert [row['pairs_verified'] for row in rows] == [1, 4, 25]
    assert [row['complete_trees'] for row in rows] == [1, 2, 5]
    assert [row['ambient_subspaces'] for row in rows] == [1, 2, 5]
    assert [row['adapted_dimension_reduced_pairs'] for row in rows] == [0, 1, 7]
    for row in rows:
        assert row['distinct_subspace_laws'] == row['distinct_canonical_laws']
        assert row['minimum_generator_laws_verified'] == row['distinct_subspace_laws']
    assert payload['pair_checks_total'] == 30
    assert payload['fixed_label_search']['ambient_width'] == 2
    assert payload['fixed_label_search']['ordered_row_tuples_checked'] == 105
    assert payload['fixed_label_search']['least_failure_row_count'] == 2
    assert payload['fixed_label_search']['least_failure_leaf_count'] == 3
    assert {witness['name'] for witness in payload['witnesses']} == {
        'fixed_repeated_label', 'fixed_distinct_labels', 'forbidden_reject',
        'longest_hit_greedy', 'all_hit_closure', 'dimension_reduction',
    }
    assert study.serialize_report(study.run_study(max_depth=2)) == payload


def test_every_depth_four_pair_preserves_decode_and_reaches_generator_minimum():
    study = study_api()
    assert hasattr(study, 'summarize_width'), 'the exhaustive verification pass is missing'
    result = study.summarize_width(4)
    assert result.complete_trees == 677
    assert result.ambient_subspaces == 67
    assert result.pairs_verified == 45_359
    assert result.distinct_subspace_laws == 28_699
    assert result.distinct_canonical_laws == 28_699
    assert result.minimum_generator_laws_verified == 28_699
    assert result.adapted_dimension_reduced_pairs == 4_069


def test_cli_writes_byte_identical_exact_json(tmp_path):
    study = study_api()
    assert hasattr(study, 'main'), 'the experiment CLI is missing'
    script = Path(__file__).with_name('run.py')
    left, right = tmp_path / 'left.json', tmp_path / 'right.json'
    for output in (left, right):
        completed = subprocess.run([sys.executable, str(script), '--max-depth', '2', '--output', str(output)],
                                   check=False, text=True, capture_output=True)
        assert completed.returncode == 0, completed.stderr
        assert completed.stdout == ''
    assert left.read_bytes() == right.read_bytes()
    assert json.loads(left.read_text()) == study.serialize_report(study.run_study(max_depth=2))
    invalid = subprocess.run([sys.executable, str(script), '--max-depth', '5'],
                             check=False, text=True, capture_output=True)
    assert invalid.returncode != 0


def test_stdout_cli_emits_parseable_report_with_zero_width_boundary(capsys):
    study = study_api()
    study.main(['--max-depth', '0'])
    payload = json.loads(capsys.readouterr().out)
    assert payload['pair_checks_total'] == 1
    assert payload['enumeration'][0]['distinct_subspace_laws'] == 1
    with pytest.raises(ValueError):
        study.run_study(5)
    with pytest.raises(ValueError):
        study.summarize_width(5)
    with pytest.raises(ValueError):
        study.fixed_label_search(width=3)


def test_reject_leaf_identity_is_not_merged_by_shared_metadata():
    study = study_api()
    decoder = study.PrefixCodec(1, (
        study.Leaf(0, 1, study.LeafKind.REJECT, False),
        study.Leaf(1, 1, study.LeafKind.REJECT, False),
    ))
    assert decoder.decode(0) != decoder.decode(1)
    assert study.rank_law(decoder, study.Subspace(1, (1,))) == (F(1, 2), F(1, 2))
    assert study.fixed_label_search(width=0, maximum_rows=0).least_failure_row_count is None
