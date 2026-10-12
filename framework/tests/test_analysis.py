"""Exact propagation and observation laws; expectations are hand-derived."""
from fractions import Fraction as F
import importlib
import pytest
import trapdoor_framework as tf
from trapdoor_framework.backends import ReferenceBackend, PhfBackend
from test_execution import two_stage, FixedBackend, execution


def analysis():
    try:
        return importlib.import_module('trapdoor_framework.analysis')
    except ModuleNotFoundError:
        pytest.fail('exact analysis API is not implemented')


def compile_reference(program, inputs, nodes, backends=None):
    return execution().compile_program(program, inputs, nodes, backends or (ReferenceBackend(),) * len(nodes))


def test_exact_all_representations_and_observer_projection():
    api = analysis()
    program, inputs, nodes = two_stage()
    plan = compile_reference(program, inputs, nodes)
    result = api.analyze_program(program, plan, inputs, nodes[-1:], {(x,): F(1, 4) for x in range(4)}, observer=lambda trace: trace[-1].response)
    assert result.cases == 8
    assert result.error_probability == 0
    assert dict(result.per_input_error) == {(x,): F(0) for x in range(4)}
    assert result.joint_outputs[((0,), (1,))] == F(1, 4)
    assert result.observation.prior_guessing == F(1, 4)
    assert result.observation.posterior_guessing == F(1, 2)
    assert result.observation.mutual_information_bits == pytest.approx(1)


def test_correlated_roots_shared_input_and_reused_node():
    api = analysis()
    bit = tf.FiniteType('bit', 2)
    same = tf.FiniteFunction('same', (bit, bit), bit, (1, 0, 0, 1))
    identity = tf.FiniteFunction('identity', (bit,), bit, (0, 1))
    program = tf.Program((bit, bit), (tf.Node(same, (tf.InputRef(0), tf.InputRef(1))), tf.Node(identity, (tf.InputRef(0),))), (tf.NodeRef(0), tf.NodeRef(1), tf.NodeRef(1)))
    books = tuple(tf.Codebook(tf.Space(bit, 1), ((b'0', b'a'), (b'1',))) for _ in range(4))
    plan = compile_reference(program, books[:2], books[2:])
    law = {(0, 0): F(1, 3), (1, 1): F(2, 3)}
    result = api.analyze_program(program, plan, books[:2], (books[2], books[3], books[3]), law)
    assert result.cases == 5
    assert dict(result.joint_outputs) == {((0, 0), (1, 0, 0)): F(1, 3), ((1, 1), (1, 1, 1)): F(2, 3)}
    assert result.error_probability == 0
    backend = FixedBackend()
    one = tf.Program((bit,), (tf.Node(identity, (tf.InputRef(0),)),), (tf.NodeRef(0), tf.NodeRef(0)))
    once = compile_reference(one, books[:1], books[2:3], (backend,))
    api.analyze_program(one, once, books[:1], (books[2], books[2]), {(0,): F(1)})
    assert backend.artifact.calls == 2  # two representations, one call per execution


def test_downstream_uniform_error_does_not_predict_composite_error():
    api = analysis()
    hundred, bit = tf.FiniteType('hundred', 100), tf.FiniteType('bit', 2)
    zero = tf.FiniteFunction('zero', (hundred,), hundred, (0,) * 100)
    zero_bit = tf.FiniteFunction('zero_bit', (hundred,), bit, (0,) * 100)
    inputs = tf.Codebook(tf.Space(hundred, 1), tuple((bytes([i]),) for i in range(100)))
    mid = tf.Codebook(tf.Space(hundred, 1), inputs.words)
    output = tf.Codebook(tf.Space(bit, 1), ((b'0',), (b'1',)))
    class ZeroFaultBackend:
        def build(self, function, books, out):
            wrong = tf.FiniteFunction('faulty', function.inputs, function.output, (1,) + (0,) * 99)
            return ReferenceBackend().build(wrong, books, out)
    law = {(x,): F(1, 100) for x in range(100)}
    downstream = tf.Program((hundred,), (tf.Node(zero_bit, (tf.InputRef(0),)),), (tf.NodeRef(0),))
    direct = compile_reference(downstream, (mid,), (output,), (ZeroFaultBackend(),))
    assert api.analyze_program(downstream, direct, (mid,), (output,), law).error_probability == F(1, 100)
    composite = tf.Program((hundred,), (tf.Node(zero, (tf.InputRef(0),)), tf.Node(zero_bit, (tf.NodeRef(0),))), (tf.NodeRef(1),))
    plan = compile_reference(composite, (inputs,), (mid, output), (ReferenceBackend(), ZeroFaultBackend()))
    result = api.analyze_program(composite, plan, (inputs,), (output,), law)
    assert result.error_probability == 1
    assert all(error == 1 for error in result.per_input_error.values())


def test_identity_and_constant_finite_observations():
    api = analysis()
    identity = api.analyze_channel({(i, i): F(1, 8) for i in range(8)})
    assert identity.prior_guessing == F(1, 8)
    assert identity.posterior_guessing == 1
    assert identity.mutual_information_bits == pytest.approx(3)
    constant = api.analyze_channel({(i, 'same'): F(1, 8) for i in range(8)})
    assert constant.prior_guessing == constant.posterior_guessing == F(1, 8)
    assert constant.mutual_information_bits == pytest.approx(0)


def test_masked_trace_has_no_private_recovery_until_later_public_input():
    pytest.importorskip('phobic', reason='optional PHF integration unavailable')
    api, ex = analysis(), execution()
    program, inputs, nodes = two_stage()
    plan = ex.compile_program(program, inputs, nodes, (PhfBackend(masked=True), ReferenceBackend()), ex.ExecutionMode.ALLOW_TRUSTED)
    seen = []
    def observe(trace):
        seen.append(trace)
        assert len(trace[0].response) == 4
        assert not hasattr(trace[0], 'recovered')
        assert trace[1].inputs in ((bytes(4),), (b'\x00\x00\x00\x02',))
        return trace[0].response
    result = api.analyze_program(program, plan, inputs, nodes[-1:], {(0,): F(1)}, observer=observe)
    assert result.error_probability == 0
    assert len(seen) == 2
    single = tf.Program(program.inputs, program.nodes[:1], (tf.NodeRef(0),))
    only = ex.compile_program(single, inputs, nodes[:1], (PhfBackend(masked=True),), ex.ExecutionMode.ALLOW_TRUSTED)
    final = only.run((inputs[0].encode(0),))
    assert len(final.trace) == 1
    assert final.outputs == (bytes(4),)
    assert not hasattr(final.trace[0], 'outputs')


@pytest.mark.parametrize('law, error', [({(0,): F(-1), (1,): F(2)}, ValueError), ({(0,): F(1, 2)}, ValueError), ({(4,): F(1)}, ValueError), ({(): F(1)}, ValueError), ({(True,): F(1)}, TypeError), ({(0,): 1}, TypeError), ({(0,): F(1), (9,): F(0)}, ValueError)])
def test_reject_invalid_joint_input_laws(law, error):
    api = analysis()
    program, inputs, nodes = two_stage()
    plan = compile_reference(program, inputs, nodes)
    with pytest.raises(error):
        api.analyze_program(program, plan, inputs, nodes[-1:], law)


def test_case_cap_checked_before_execution_and_unknown_outputs_are_errors():
    api = analysis()
    program, inputs, nodes = two_stage()
    backend = FixedBackend()
    plan = compile_reference(program, inputs, nodes, (backend, ReferenceBackend()))
    with pytest.raises(ValueError):
        api.analyze_program(program, plan, inputs, nodes[-1:], {(0,): F(1)}, max_cases=1)
    assert backend.artifact.calls == 0
    single = tf.Program(program.inputs, program.nodes[:1], (tf.NodeRef(0),))
    faulty = compile_reference(single, inputs, nodes[:1], (backend,))
    backend.artifact.response = b'zzzz'
    result = api.analyze_program(single, faulty, inputs, nodes[:1], {(0,): F(1)})
    assert result.error_probability == 1
    assert dict(result.joint_outputs) == {((0,), (None,)): F(1)}


def test_empty_graph_and_designated_secret_projection():
    api = analysis()
    program = tf.Program((), (), ())
    plan = compile_reference(program, (), ())
    result = api.analyze_program(program, plan, (), (), {(): F(1)}, secret=lambda values: 'fixed')
    assert result.cases == 1
    assert result.error_probability == 0
    assert result.observation.prior_guessing == result.observation.posterior_guessing == 1
    assert dict(result.observation.joint) == {('fixed', ()): F(1)}


def test_channel_extremely_small_masses_do_not_underflow_logarithms():
    api = analysis()
    rare = F(1, 2**2000)
    joint = {(s, o): (rare if o else 1 - rare) / 2 for s in (0, 1) for o in (0, 1)}
    result = api.analyze_channel(joint)
    assert result.prior_guessing == result.posterior_guessing == F(1, 2)
    assert result.mutual_information_bits == pytest.approx(0, abs=1e-12)


@pytest.mark.parametrize('joint, error', [({('x', 'y'): F(-1), ('z', 'y'): F(2)}, ValueError), ({('x', 'y'): F(1, 2)}, ValueError), ({('x', 'y'): 1}, TypeError), ({'xy': F(1)}, ValueError), ({('x',): F(1)}, ValueError)])
def test_channel_rejects_invalid_laws(joint, error):
    with pytest.raises(error):
        analysis().analyze_channel(joint)


def test_analysis_validates_book_spaces_counts_types_and_case_cap():
    api = analysis()
    program, inputs, nodes = two_stage()
    plan = compile_reference(program, inputs, nodes)
    law = {(0,): F(1)}
    for books, outputs in [((), nodes[-1:]), (inputs, ()), (inputs, inputs), ((tf.Codebook(tf.Space(inputs[0].space.type, 4), inputs[0].words),), nodes[-1:]), (inputs, (tf.Codebook(tf.Space(nodes[-1].space.type, 4), nodes[-1].words),))]:
        with pytest.raises(ValueError):
            api.analyze_program(program, plan, books, outputs, law)
    wrong = tf.Codebook(tf.Space(tf.FiniteType('four', 4), 4), inputs[0].words)
    with pytest.raises(ValueError):
        api.analyze_program(program, plan, (wrong,), nodes[-1:], law)
    for limit, error in [(0, ValueError), (True, TypeError)]:
        with pytest.raises(error):
            api.analyze_program(program, plan, inputs, nodes[-1:], law, max_cases=limit)
    with pytest.raises(TypeError):
        api.analyze_program(None, plan, inputs, nodes[-1:], law)


def test_zero_mass_valid_rows_are_not_enumerated():
    api = analysis()
    program, inputs, nodes = two_stage()
    result = api.analyze_program(program, compile_reference(program, inputs, nodes), inputs, nodes[-1:], {(0,): F(1), (1,): F(0)}, max_cases=2)
    assert result.cases == 2
    assert dict(result.per_input_error) == {(0,): F(0)}


def test_channel_accepts_zero_mass_rows_without_log_zero():
    result = analysis().analyze_channel({('known', 'seen'): F(1), ('other', 'unused'): F(0)})
    assert result.prior_guessing == result.posterior_guessing == 1
    assert result.mutual_information_bits == 0


def test_equivalent_execution_graph_can_differ_from_reference_graph():
    """Nominal contracts permit alternate implementations of the same function."""
    bit = tf.FiniteType('bit', 2)
    identity = tf.FiniteFunction('identity', (bit,), bit, (0, 1))
    reference = tf.Program((bit,), (), (tf.InputRef(0),))
    implementation = tf.Program((bit,), (tf.Node(identity, (tf.InputRef(0),)),), (tf.NodeRef(0),))
    book = tf.Codebook(tf.Space(bit, 1), ((b'0',), (b'1',)))
    plan = compile_reference(implementation, (book,), (book,))
    result = analysis().analyze_program(reference, plan, (book,), (book,), {(0,): F(1, 2), (1,): F(1, 2)})
    assert result.cases == 2
    assert result.error_probability == 0
    assert dict(result.joint_outputs) == {((0,), (0,)): F(1, 2), ((1,), (1,)): F(1, 2)}
