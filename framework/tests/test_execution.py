"""Public/trusted execution boundaries and real backend composition."""
import importlib
from dataclasses import dataclass
import pytest
import trapdoor_framework as tf
from trapdoor_framework.backends import ReferenceBackend, PhfBackend, RibbonBackend


def execution():
    try:
        return importlib.import_module('trapdoor_framework.execution')
    except ModuleNotFoundError:
        pytest.fail('execution API is not implemented')


def two_stage():
    four, bit = tf.FiniteType('four', 4), tf.FiniteType('bit', 2)
    parity = tf.FiniteFunction('parity', (four,), bit, (0, 1, 0, 1))
    negate = tf.FiniteFunction('not', (bit,), bit, (1, 0))
    program = tf.Program((four,), (tf.Node(parity, (tf.InputRef(0),)), tf.Node(negate, (tf.NodeRef(0),))), (tf.NodeRef(1),))
    inputs = tf.Codebook(tf.Space(four, 4), tuple((i.to_bytes(4, 'big'), (i + 4).to_bytes(4, 'big')) for i in range(4)))
    first = tf.Codebook(tf.Space(bit, 4), ((bytes(4),), (b'\x00\x00\x00\x02',)))
    last = tf.Codebook(tf.Space(bit, 4), ((b'aaaa',), (b'bbbb',)))
    return program, (inputs,), (first, last)


@pytest.mark.parametrize('backend_type', [ReferenceBackend, PhfBackend, RibbonBackend], ids=lambda backend: backend.__name__)
def test_actual_public_composition_all_representations(backend_type, request):
    if backend_type is PhfBackend:
        pytest.importorskip('phobic', reason='optional PHF integration unavailable')
    backend = backend_type(request.getfixturevalue('executable')) if backend_type is RibbonBackend else backend_type()
    api = execution()
    program, inputs, nodes = two_stage()
    plan = api.compile_program(program, inputs, nodes, (backend, backend), api.ExecutionMode.PUBLIC_ONLY)
    for x, expected in enumerate((1, 0, 1, 0)):
        for word in inputs[0].representations(x):
            result = plan.run((word,))
            assert nodes[-1].decode(result.outputs[0]) == expected
            assert tuple(event.node_index for event in result.trace) == (0, 1)
            assert result.trace[0].inputs == (word,)
            assert result.trace[1].inputs == (result.trace[0].response,)
    assert plan.recovery_steps == ()


def test_masked_public_rejection_and_explicit_trusted_composition():
    pytest.importorskip('phobic', reason='optional PHF integration unavailable')
    api = execution()
    program, inputs, nodes = two_stage()
    with pytest.raises(ValueError):
        api.compile_program(program, inputs, nodes, (PhfBackend(masked=True), ReferenceBackend()), api.ExecutionMode.PUBLIC_ONLY)
    plan = api.compile_program(program, inputs, nodes, (PhfBackend(masked=True), ReferenceBackend()), api.ExecutionMode.ALLOW_TRUSTED)
    assert plan.recovery_steps == (0,)
    for x, expected in enumerate((1, 0, 1, 0)):
        result = plan.run((inputs[0].encode(x),))
        assert nodes[1].decode(result.outputs[0]) == expected
        assert result.trace[0].output_port.form is tf.PortForm.MASKED_RESPONSE
        assert result.trace[1].inputs == (nodes[0].encode(x % 2),)
        assert not hasattr(result.trace[0], 'recovered')


@dataclass
class FixedArtifact:
    input_spaces: tuple
    output_port: tf.Port
    response: bytes
    evidence: tuple = ()
    calls: int = 0

    def apply(self, inputs):
        self.calls += 1
        return self.response


class FixedBackend:
    def __init__(self, transform=None):
        self.transform = transform or (lambda built: built)
        self.artifact = None

    def build(self, function, inputs, output):
        self.artifact = FixedArtifact(tuple(book.space for book in inputs), tf.Port(output.space, tf.PortForm.TOKEN), output.encode(0))
        return self.transform(tf.BuiltMap(self.artifact))


def test_constants_shared_node_multiple_outputs_evaluated_once():
    api = execution()
    bit = tf.FiniteType('bit', 2)
    constant = tf.FiniteFunction('one', (), bit, (1,))
    same = tf.FiniteFunction('same', (bit, bit), bit, (1, 0, 0, 1))
    program = tf.Program((bit,), (tf.Node(constant, ()), tf.Node(same, (tf.NodeRef(0), tf.NodeRef(0)))), (tf.NodeRef(0), tf.NodeRef(1), tf.InputRef(0), tf.NodeRef(1)))
    books = tuple(tf.Codebook(tf.Space(bit, 1), ((b'0',), (b'1',))) for _ in range(3))
    plan = api.compile_program(program, books[:1], books[1:], (ReferenceBackend(), ReferenceBackend()))
    result = plan.run((b'0',))
    assert result.outputs == (b'1', b'1', b'0', b'1')
    assert len(result.trace) == 2
    backend = FixedBackend()
    one = tf.Program((), (tf.Node(constant, ()),), (tf.NodeRef(0), tf.NodeRef(0)))
    compiled = api.compile_program(one, (), books[:1], (backend,))
    assert compiled.run(()).outputs == (b'0', b'0')
    assert backend.artifact.calls == 1


@pytest.mark.parametrize('mutation', ['input_space', 'output_space', 'raw_masked'])
@pytest.mark.parametrize('mode', ['PUBLIC_ONLY', 'ALLOW_TRUSTED'])
def test_compiler_rejects_incompatible_or_unrecoverable_ports(mutation, mode):
    api = execution()
    program, inputs, nodes = two_stage()
    def change(built):
        artifact = built.artifact
        if mutation == 'input_space':
            artifact.input_spaces = (tf.Space(inputs[0].space.type, 4),)
        elif mutation == 'output_space':
            artifact.output_port = tf.Port(tf.Space(nodes[0].space.type, 4), tf.PortForm.TOKEN)
        else:
            artifact.output_port = tf.Port(nodes[0].space, tf.PortForm.MASKED_RESPONSE)
        return built
    with pytest.raises(ValueError):
        api.compile_program(program, inputs, nodes, (FixedBackend(change), ReferenceBackend()), getattr(api.ExecutionMode, mode))


def test_runtime_rejects_wrong_response_and_recovery_width():
    api = execution()
    program, inputs, nodes = two_stage()
    def malformed(built):
        built.artifact.response = b'x'
        return built
    plan = api.compile_program(program, inputs, nodes, (FixedBackend(malformed), ReferenceBackend()))
    with pytest.raises(ValueError):
        plan.run((inputs[0].encode(0),))
    for bad in [(b'x',), ()]:
        with pytest.raises(ValueError):
            plan.run(bad)
    class BadRecovery:
        input_spaces = (inputs[0].space,)
        output_space = nodes[0].space
        def recover(self, inputs, response):
            return b'x'
    def recovery(built):
        return tf.BuiltMap(built.artifact, BadRecovery())
    with pytest.raises(ValueError):
        api.compile_program(program, inputs, nodes, (FixedBackend(recovery), ReferenceBackend()))
    trusted = api.compile_program(program, inputs, nodes, (FixedBackend(recovery), ReferenceBackend()), api.ExecutionMode.ALLOW_TRUSTED)
    with pytest.raises(ValueError):
        trusted.run((inputs[0].encode(0),))


def test_compile_validates_counts_types_and_mode():
    api = execution()
    program, inputs, nodes = two_stage()
    for bad_inputs, bad_nodes, bad_backends in [((), nodes, (ReferenceBackend(),) * 2), (inputs, (), (ReferenceBackend(),) * 2), (inputs, nodes, ())]:
        with pytest.raises(ValueError):
            api.compile_program(program, bad_inputs, bad_nodes, bad_backends)
    wrong = tf.Codebook(tf.Space(tf.FiniteType('four', 4), 4), inputs[0].words)
    with pytest.raises(ValueError):
        api.compile_program(program, (wrong,), nodes, (ReferenceBackend(),) * 2)
    with pytest.raises(TypeError):
        api.compile_program(program, inputs, nodes, (ReferenceBackend(),) * 2, 'public_only')
    with pytest.raises(ValueError):
        tf.Program(program.inputs, (tf.Node(program.nodes[1].function, (tf.NodeRef(1),)),), ())


def test_compile_rejects_non_contract_backend_responses():
    api = execution()
    program, inputs, nodes = two_stage()
    class NotBuilt:
        def build(self, function, inputs, output):
            return object()
    with pytest.raises(TypeError):
        api.compile_program(program, inputs, nodes, (NotBuilt(), ReferenceBackend()))
    with pytest.raises(TypeError):
        api.compile_program(program, ('not a codebook',), nodes, (ReferenceBackend(),) * 2)
    def bad_port(built):
        built.artifact.output_port = nodes[0].space
        return built
    with pytest.raises(TypeError):
        api.compile_program(program, inputs, nodes, (FixedBackend(bad_port), ReferenceBackend()))


def test_compile_rechecks_mutated_recovery_contracts():
    api = execution()
    program, inputs, nodes = two_stage()
    class Recovery:
        input_spaces = (inputs[0].space,)
        output_space = nodes[0].space
        def recover(self, inputs, response):
            return response
    def changed(built):
        recovery = Recovery()
        result = tf.BuiltMap(built.artifact, recovery)
        recovery.output_space = tf.Space(nodes[0].space.type, 4)
        return result
    with pytest.raises(ValueError):
        api.compile_program(program, inputs, nodes, (FixedBackend(changed), ReferenceBackend()), api.ExecutionMode.ALLOW_TRUSTED)
