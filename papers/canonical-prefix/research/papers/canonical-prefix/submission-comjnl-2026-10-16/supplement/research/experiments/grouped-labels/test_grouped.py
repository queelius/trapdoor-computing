"""Behavior tests: literal expectations and independent XOR/counting oracles."""
from fractions import Fraction as F
import importlib.util
from itertools import combinations
from pathlib import Path
import sys

import pytest


def api():
    path = Path(__file__).with_name('grouped.py')
    assert path.is_file(), 'the grouped-label implementation is missing'
    name = 'research_grouped_labels'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def literal_words(rows):
    words = {0}
    for row in rows:
        words |= {x ^ row for x in tuple(words)}
    return words


def test_grouped_mass_can_merge_distinct_leaf_laws():
    """Catches treating repeated semantic labels as distinct observations."""
    a = api()
    g = a.geometry
    tree = g.PrefixCodec(2, tuple(g.Leaf(x, 2) for x in range(4)))
    codec = a.GroupedCodec(tree, (a.Label.ZERO, a.Label.ONE, a.Label.ONE, a.Label.ONE))
    first, second = g.Subspace(2, (1,)), g.Subspace(2, (2,))
    assert g.rank_law(tree, first) != g.rank_law(tree, second)
    assert a.prefix_probability(codec, first) == a.prefix_probability(codec, second) == F(1, 2)
    assert a.finite_minimum(codec, F(1, 2)).minimum_rank == 1


def test_group_metadata_does_not_split_or_discard_reject_leaves():
    """Catches deriving semantic groups from kind/may_store metadata."""
    a = api()
    g = a.geometry
    leaves = (g.Leaf(0, 1), g.Leaf(1, 2, g.LeafKind.REJECT, False), g.Leaf(3, 2))
    tree = g.PrefixCodec(2, leaves)
    codec = a.GroupedCodec(tree, (a.Label.ZERO, a.Label.ONE, a.Label.ONE))
    assert codec.tree is tree
    assert a.prefix_probability(codec, g.Subspace(2, (1, 2))) == F(1, 2)
    assert a.counting_probability(codec, g.Subspace(2, (1, 2))) == F(1, 2)


@pytest.mark.parametrize('width,forbidden', [(1, ()), (2, (1,)), (3, (1, 6)), (3, tuple(range(1, 8)))])
def test_sparse_trie_preserves_semantics_and_original_prefix_fibers(width, forbidden):
    """Catches reversed bit order, missing siblings, and zero-fiber omission."""
    a = api()
    codec = a.sparse_forbidden_codec(width, forbidden)
    assert codec.tree.width == width
    for x in range(1 << width):
        assert codec.label(x) is (a.Label.ZERO if x == 0 or x in forbidden else a.Label.ONE)
    for source in a.geometry.all_subspaces(width):
        words = literal_words(source.basis)
        expected = F(sum(x != 0 and x not in forbidden for x in words), len(words))
        assert a.prefix_probability(codec, source) == a.counting_probability(codec, source) == expected
    assert len(codec.tree.leaves) <= 1 + width * (len(forbidden) + 1)


def test_expansion_preserves_fixed_semantics_but_can_change_distinct_leaf_law():
    """Catches using a new grouping in the validation-only expansion."""
    a = api()
    original = a.sparse_forbidden_codec(3, (1,))
    expanded = a.full_depth_expansion(original)
    assert len(expanded.tree.leaves) == 8 > len(original.tree.leaves)
    assert all(expanded.label(x) is original.label(x) for x in range(8))
    source = a.geometry.Subspace(3, (1, 2, 4))
    assert a.prefix_probability(original, source) == a.prefix_probability(expanded, source) == F(3, 4)


@pytest.mark.parametrize('label,target,minimum', [(0, 0, 0), (0, 1, None), (1, 1, 0), (1, 0, None)])
def test_width_zero_constant_endpoints(label, target, minimum):
    """Catches assuming both constant laws are possible at rank zero."""
    a = api()
    codec = a.GroupedCodec(a.geometry.PrefixCodec(0, (a.geometry.Leaf(0, 0),)), (a.Label(label),))
    out = a.finite_minimum(codec, target)
    assert (None if out is None else out.minimum_rank) == minimum
    assert a.prefix_probability(codec, a.geometry.Subspace(0, ())) == label


def test_affine_shift_is_not_a_source_and_nondyadic_target_is_impossible():
    """Catches accepting a point support that omits the homogeneous origin."""
    a = api()
    codec = a.sparse_forbidden_codec(2, ())
    assert a.finite_minimum(codec, F(1)) is None
    assert a.finite_minimum(codec, F(1, 3)) is None
    out = a.synthesize_support(a.full_depth_expansion(codec), (1, 2))
    assert isinstance(out, a.inverse.Obstruction)
    assert not a.support_is_linear((1, 2))
    assert a.support_is_linear((0, 1, 2, 3))


@pytest.mark.parametrize('target', [True, 0.5, '1/2', F(-1, 2), F(3, 2)])
def test_inexact_or_out_of_range_targets_are_rejected(target):
    """Catches silently coercing floats, booleans, or invalid probabilities."""
    a = api()
    with pytest.raises((TypeError, ValueError)):
        a.finite_minimum(a.sparse_forbidden_codec(1, ()), target)


@pytest.mark.parametrize('width,forbidden', [(True, ()), (-1, ()), (2, (0,)), (2, (1, 1)), (2, (4,)), (2, (True,)), (2, (1.0,))])
def test_invalid_forbidden_point_inputs_are_rejected(width, forbidden):
    """Catches out-of-width points, duplicate set entries and inexact words."""
    a = api()
    with pytest.raises((TypeError, ValueError)):
        a.sparse_forbidden_codec(width, forbidden)


def test_wrapper_rejects_invalid_labels_and_width_mismatch():
    """Catches dropped leaves, untyped labels and mismatched source width."""
    a = api()
    tree = a.geometry.PrefixCodec(1, (a.geometry.Leaf(0, 1), a.geometry.Leaf(1, 1)))
    for labels in [(a.Label.ZERO,), (0, 1)]:
        with pytest.raises((TypeError, ValueError)):
            a.GroupedCodec(tree, labels)
    with pytest.raises(TypeError):
        a.GroupedCodec(None, ())
    codec = a.GroupedCodec(tree, (a.Label.ZERO, a.Label.ONE))
    for evaluator in (a.prefix_probability, a.counting_probability):
        with pytest.raises(ValueError):
            evaluator(codec, a.geometry.Subspace(2, ()))


def test_support_refinement_rejects_malformed_or_shallow_inputs():
    """Catches interpreting shallow cylinders as individual support points."""
    a = api()
    shallow = a.sparse_forbidden_codec(3, ())
    with pytest.raises(ValueError):
        a.synthesize_support(shallow, (0, 1))
    full = a.full_depth_expansion(shallow)
    for support in [(), (0, 0), (0, 8), (False,), (0.0,)]:
        with pytest.raises((TypeError, ValueError)):
            a.synthesize_support(full, support)
    assert isinstance(a.synthesize_support(full, (0, 1, 2)), a.inverse.Obstruction)


def test_graph_coloring_distinguishes_k5_from_k5_minus_an_edge():
    """Catches a four-color oracle that permits adjacent equal colors."""
    a = api()
    edges = tuple(combinations(range(5), 2))
    complete, almost = a.Graph(5, edges), a.Graph(5, edges[:-1])
    assert a.proper_coloring(complete, 4) is None
    coloring = a.proper_coloring(almost, 4)
    assert coloring is not None and max(coloring) < 4
    assert all(coloring[u] != coloring[v] for u, v in almost.edges)
    for graph, expected in [(complete, None), (almost, 3)]:
        codec = a.sparse_forbidden_codec(5, graph.forbidden_words)
        out = a.finite_minimum(codec, F(7, 8))
        assert (None if out is None else out.minimum_rank) == expected


@pytest.mark.parametrize('vertices,edges', [(True, ()), (-1, ()), (3, ((0, 0),)), (3, ((0, 3),)), (3, ((0, 1), (1, 0))), (3, ((0,),)), (3, ((False, 1),))])
def test_graph_rejects_non_simple_or_inexact_inputs(vertices, edges):
    """Catches accepting loops, repeated edges, and invalid vertices."""
    a = api()
    with pytest.raises((TypeError, ValueError)):
        a.Graph(vertices, edges)


def test_coloring_handles_empty_graph_and_rejects_invalid_color_count():
    a = api()
    assert a.proper_coloring(a.Graph(0, ()), 1) == ()
    for colors in (0, True, -1):
        with pytest.raises((TypeError, ValueError)):
            a.proper_coloring(a.Graph(1, ()), colors)


@pytest.mark.parametrize('m,expected', [
    (0, {F(0): 0}),
    (1, {F(0): 0, F(1, 4): 2, F(1, 2): 1}),
    (2, {F(0): 0, F(1, 4): 2, F(3, 8): 4, F(1, 2): 1, F(3, 4): 2}),
])
def test_quadratic_full_spectra_and_minima_match_literal_table(m, expected):
    """Catches a denominator-as-minimum shortcut and the wrong bias sign."""
    a = api()
    codec = a.hyperbolic_codec(m)
    direct = {}
    for source in a.geometry.all_subspaces(2 * m):
        words = literal_words(source.basis)
        count = sum(sum(((x >> (2 * j)) & 1) * ((x >> (2 * j + 1)) & 1) for j in range(m)) % 2 for x in words)
        p = F(count, len(words))
        direct[p] = min(direct.get(p, source.rank), source.rank)
        assert a.prefix_probability(codec, source) == p
    assert direct == expected
    assert {entry.probability: entry.minimum_rank for entry in a.finite_spectrum(codec)} == expected
    assert {entry.probability: entry.minimum_rank for entry in a.quadratic_predictions(m)} == expected


def test_higher_density_witness_uses_anisotropic_plane_with_correct_sign():
    """Catches replacing the anisotropic plane with a hyperbolic plane."""
    a = api()
    witnesses = a.quadratic_witnesses(3)
    got = {(w.branch, w.s): (w.space.rank, a.counting_probability(a.hyperbolic_codec(3), w.space)) for w in witnesses}
    assert got == {
        (a.Bias.ZERO, None): (0, F(0)),
        (a.Bias.BALANCED, None): (1, F(1, 2)),
        (a.Bias.POSITIVE, 1): (2, F(1, 4)),
        (a.Bias.POSITIVE, 2): (4, F(3, 8)),
        (a.Bias.POSITIVE, 3): (6, F(7, 16)),
        (a.Bias.NEGATIVE, 1): (2, F(3, 4)),
        (a.Bias.NEGATIVE, 2): (4, F(5, 8)),
    }
    plane = next(w.space for w in witnesses if w.branch is a.Bias.NEGATIVE and w.s == 1)
    assert literal_words(plane.basis) == {0, 3, 13, 14}


@pytest.mark.parametrize('m', [True, -1, 1.5])
def test_quadratic_parameters_must_be_exact_nonnegative_integers(m):
    a = api()
    for operation in (a.hyperbolic_codec, a.quadratic_predictions, a.quadratic_witnesses):
        with pytest.raises((TypeError, ValueError)):
            operation(m)


def test_finite_oracle_refuses_width_six_enumeration():
    a = api()
    with pytest.raises(ValueError):
        a.finite_spectrum(a.hyperbolic_codec(3))
