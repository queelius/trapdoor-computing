"""Exact tests against literal counting, including impossible target laws."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

import pytest


def api():
    path = Path(__file__).with_name('inverse.py')
    assert path.is_file(), 'inverse synthesis has not been implemented'
    name = 'research_inverse_prefix'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def bits(text):
    return sum(int(bit) << i for i, bit in enumerate(text))


def tree(a, leaves, width=None):
    width = max(map(len, leaves)) if width is None else width
    return a.geometry.PrefixCodec(width, tuple(a.geometry.Leaf(bits(s), len(s)) for s in leaves))


def literal_law(codec, basis):
    words = {0}
    for g in basis:
        words |= {x ^ g for x in tuple(words)}
    counts = Counter()
    for x in words:
        sequence = tuple(x >> j & 1 for j in range(codec.width))
        found = [i for i, leaf in enumerate(codec.leaves)
                 if sequence[:leaf.length] == tuple(leaf.prefix >> j & 1 for j in range(leaf.length))]
        assert len(found) == 1
        counts[found[0]] += 1
    return tuple(F(counts[i], len(words)) for i in range(len(codec.leaves)))


def test_inverse_succeeds_where_canonical_greedy_fails():
    a = api()
    c = tree(a, ('00', '010', '011', '100', '101', '1100', '1101', '111'))
    q = (F(1, 4), F(1, 8), F(1, 8), F(1, 8), F(1, 8), F(0), F(1, 8), F(1, 8))
    out = a.synthesize(c, q)
    assert isinstance(out, a.Realization)
    assert out.space.rank == 3
    assert literal_law(c, out.space.basis) == q
    canonical = a.geometry.minimum_realization(c, out.space)
    assert len(canonical.canonical_leaves) == 3
    assert literal_law(c, [leaf.prefix for leaf in canonical.canonical_leaves]) == q


def test_mixed_splits_at_same_depth_cannot_be_linear():
    a = api()
    c = tree(a, ('00', '01', '10', '11'))
    q = (F(1, 2), F(0), F(1, 4), F(1, 4))
    out = a.synthesize(c, q)
    assert isinstance(out, a.Obstruction)
    assert out.kind is a.FailureKind.MIXED_SPLITS
    assert out.depth == 2


def test_nonlinear_boolean_and_branch_has_checkable_xor_obstruction():
    a = api()
    leaves = tuple(''.join(p) for p in product('01', repeat=3))
    c = tree(a, leaves)
    q = tuple(F(1, 4) if s in ('000', '010', '100', '111') else F(0) for s in leaves)
    out = a.synthesize(c, q)
    assert isinstance(out, a.Obstruction)
    assert out.kind is a.FailureKind.LINEAR_CONFLICT
    row = rhs = 0
    for p, bit in out.equations:
        row ^= p
        rhs ^= bit
    assert (row, rhs) == (0, 1)


def test_stopped_paths_do_not_impose_spurious_future_obligations():
    a = api()
    c = tree(a, ('0', '10', '110', '111'))
    q = (F(1, 2), F(0), F(1, 4), F(1, 4))
    out = a.synthesize(c, q)
    assert isinstance(out, a.Realization)
    assert out.space.rank == 2
    assert literal_law(c, out.space.basis) == q


def test_zero_word_cannot_be_removed_by_an_affine_shift():
    a = api()
    out = a.synthesize(tree(a, ('0', '1')), (F(0), F(1)))
    assert isinstance(out, a.Obstruction)
    assert out.kind is a.FailureKind.LINEAR_CONFLICT
    assert out.equations == ((0, 1),)


def test_root_and_unreachable_long_tail():
    a = api()
    c = tree(a, ('',), width=100)
    out = a.synthesize(c, (F(1),))
    assert isinstance(out, a.Realization)
    assert out.space.basis == () and out.space.width == 100
    c = tree(a, ('0', '10', '110', '111'))
    out = a.synthesize(c, (F(1), F(0), F(0), F(0)))
    assert isinstance(out, a.Realization)
    assert literal_law(c, out.space.basis) == (F(1), F(0), F(0), F(0))


@pytest.mark.parametrize('masses', [(F(-1), F(2)), (F(1), F(1)), (F(1),), (0.5, 0.5), (True, False)])
def test_invalid_probability_inputs_are_rejected(masses):
    a = api()
    with pytest.raises((TypeError, ValueError)):
        a.synthesize(tree(a, ('0', '1')), masses)


def test_non_dyadic_and_depth_impossible_leaf_masses():
    a = api()
    out = a.synthesize(tree(a, ('0', '1')), (F(1, 3), F(2, 3)))
    assert isinstance(out, a.Obstruction)
    assert out.kind is a.FailureKind.LEAF_MASS
    out = a.synthesize(tree(a, ('0', '10', '11')), (F(1, 4), F(1, 4), F(1, 2)))
    assert isinstance(out, a.Obstruction)
    assert out.kind is a.FailureKind.LEAF_MASS


def test_unbalanced_internal_mass_even_when_leaf_masses_pass():
    a = api()
    c = tree(a, ('00', '01', '10', '11'))
    out = a.synthesize(c, (F(1, 4), F(0), F(1, 2), F(1, 4)))
    assert isinstance(out, a.Obstruction)
    assert out.kind is a.FailureKind.UNBALANCED_SPLIT


def test_rank_64_comb_uses_no_support_enumeration():
    a = api()
    leaves = tuple('1' * j + '0' for j in range(64)) + ('1' * 64,)
    c = tree(a, leaves)
    q = tuple(F(1, 1 << len(s)) for s in leaves)
    out = a.synthesize(c, q)
    assert isinstance(out, a.Realization) and out.space.rank == 64
    assert a.geometry.rank_law(c, out.space) == q


def test_leaf_order_does_not_change_feasibility():
    a = api()
    c = tree(a, ('11', '0', '10'))
    q = (F(1, 4), F(1, 2), F(1, 4))
    out = a.synthesize(c, q)
    assert isinstance(out, a.Realization)
    assert literal_law(c, out.space.basis) == q


def test_all_small_targets_against_independent_subspace_counts():
    a = api()
    total = accepted = 0
    for width in range(4):
        spaces = a.geometry.all_subspaces(width)
        for c in a.geometry.complete_codecs(width):
            possible = {literal_law(c, s.basis) for s in spaces}
            domains = [tuple([F(0)] + [F(1, 1 << e) for e in range(leaf.length + 1)]) for leaf in c.leaves]
            for q in product(*domains):
                if sum(q) != 1:
                    continue
                total += 1
                out = a.synthesize(c, q)
                assert isinstance(out, a.Realization) == (q in possible)
                if isinstance(out, a.Realization):
                    accepted += 1
                    assert literal_law(c, out.space.basis) == q
                    assert F(1, 1 << out.space.rank) == min(x for x in q if x)
    assert (total, accepted) == (6938, 278)


def test_cli_emits_structured_witness_and_obstruction(tmp_path):
    a = api()
    request = tmp_path / 'request.json'
    response = tmp_path / 'response.json'
    payload = {'width': 2, 'leaves': ['00', '01', '1'], 'masses': [[1, 4], [1, 4], [1, 2]]}
    request.write_text(json.dumps(payload))
    subprocess.run([sys.executable, a.__file__, '--input', str(request), '--output', str(response)], check=True)
    got = json.loads(response.read_text())
    assert got['status'] == 'realizable'
    assert literal_law(tree(a, tuple(payload['leaves'])), got['space']['basis']) == (F(1, 4), F(1, 4), F(1, 2))
    payload = {'width': 1, 'leaves': ['0', '1'], 'masses': [[0, 1], [1, 1]]}
    request.write_text(json.dumps(payload))
    subprocess.run([sys.executable, a.__file__, '--input', str(request), '--output', str(response)], check=True)
    got = json.loads(response.read_text())
    assert got['status'] == 'impossible' and got['kind'] == 'linear_conflict'


@pytest.mark.parametrize('payload', [
    {'width': 1, 'leaves': ['0', '1'], 'masses': [[0.5], [0.5]]},
    {'width': 1, 'leaves': ['0', '1'], 'masses': [[True, 2], [True, 2]]},
    {'width': 2, 'leaves': ['0 ', '1 '], 'masses': [[1, 2], [1, 2]]},
    {'width': 2, 'leaves': ['00', '0_1', '1'], 'masses': [[1, 4], [1, 4], [1, 2]]},
    {'width': True, 'leaves': ['0', '1'], 'masses': [[1, 2], [1, 2]]},
    {'width': 1, 'leaves': '01', 'masses': [[1, 2], [1, 2]]},
    {'width': 1, 'leaves': {'0': 'ignored', '1': 'ignored'}, 'masses': [[1, 2], [1, 2]]},
    {'leaves': ['0', '1'], 'masses': [[1, 2], [1, 2]]},
    [],
])
def test_cli_rejects_coercible_but_inexact_or_malformed_json(tmp_path, payload):
    a = api()
    request = tmp_path / 'request.json'
    response = tmp_path / 'response.json'
    request.write_text(json.dumps(payload))
    with pytest.raises((TypeError, ValueError)):
        a.main(['--input', str(request), '--output', str(response)])
    assert not response.exists()


def test_cli_in_process_preserves_exact_success_and_failure(tmp_path):
    a = api()
    request = tmp_path / 'request.json'
    response = tmp_path / 'response.json'
    for masses, expected in [([[1, 2], [1, 2]], 'realizable'),
                             ([[0, 1], [1, 1]], 'impossible')]:
        request.write_text(json.dumps({'width': 1, 'leaves': ['0', '1'], 'masses': masses}))
        a.main(['--input', str(request), '--output', str(response)])
        assert json.loads(response.read_text())['status'] == expected


def approximate_api():
    path = Path(__file__).with_name('approximate.py')
    assert path.is_file(), 'constrained approximation reduction has not been implemented'
    name = 'research_approximate_prefix'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


@pytest.mark.parametrize('width,contexts,target', [
    (0, (0,), (1,)),
    (1, (0, 0, 1, 1), (0, 1, 0, 1)),
    (2, (0, 1, 2, 3), (0, 0, 0, 1)),
    (3, (1, 2, 1, 7, 0), (0, 1, 1, 0, 1)),
])
def test_nearest_codeword_identity_including_repeated_zero_contexts(width, contexts, target):
    a = approximate_api()
    problem = a.embed_nearest_codeword(width, contexts, target)
    for coefficients in range(1 << width):
        basis = tuple((1 << i) | ((coefficients >> i & 1) << width) for i in range(width))
        observed = literal_law(problem.codec, basis)
        tv = sum(abs(x - y) for x, y in zip(observed, problem.masses)) / 2
        distance = sum(((p & coefficients).bit_count() % 2) != b for p, b in zip(contexts, target))
        assert tv == problem.offset + problem.scale * distance
    assert sum(problem.masses) == 1
    assert all(q.denominator & (q.denominator - 1) == 0 for q in problem.masses)


def test_profile_restriction_is_essential_for_hardness_claim():
    a = approximate_api()
    problem = a.embed_nearest_codeword(1, (0, 0, 1, 1), (0, 1, 0, 1))
    assert problem.masses == (F(1, 4),) * 4
    full = literal_law(problem.codec, (1, 2))
    assert full == problem.masses
    for h in range(2):
        graph = literal_law(problem.codec, (1 | (h << 1),))
        assert sum(abs(x - y) for x, y in zip(graph, problem.masses)) / 2 == F(1, 2)


@pytest.mark.parametrize('width,contexts,target', [
    (-1, (0,), (0,)), (1, (), ()), (1, (2,), (0,)),
    (1, (0,), (2,)), (1, (0,), ()), (True, (0,), (0,)),
    (1, (0.0,), (0,)), (1, (0,), (True,)),
])
def test_approximation_rejects_invalid_matrix_inputs(width, contexts, target):
    a = approximate_api()
    with pytest.raises((ValueError, TypeError)):
        a.embed_nearest_codeword(width, contexts, target)
