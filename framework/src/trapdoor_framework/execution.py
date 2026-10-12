"""Compile graph edges to public artifacts and explicit trusted recovery steps.

Plans retain representation contracts and encoded artifacts, not latent tables or
codebooks. A plan with recovery material is a trusted orchestration object.
"""
from dataclasses import dataclass, field
from enum import Enum

from .contracts import Artifact, Backend, BuiltMap, Port, PortForm, TrustedRecovery, validate_inputs
from .representations import Codebook, Space, validate_word
from .semantics import InputRef, Program, Reference


class ExecutionMode(Enum):
    PUBLIC_ONLY = 'public_only'
    ALLOW_TRUSTED = 'allow_trusted'


@dataclass(frozen=True, slots=True)
class PublicEvent:
    node_index: int
    inputs: tuple[bytes, ...]
    response: bytes
    output_port: Port


@dataclass(frozen=True, slots=True)
class ExecutionResult:
    outputs: tuple[bytes, ...]
    trace: tuple[PublicEvent, ...]


@dataclass(frozen=True, slots=True)
class ExecutionStep:
    arguments: tuple[Reference, ...]
    artifact: Artifact


@dataclass(frozen=True, slots=True)
class ExecutionPlan:
    input_spaces: tuple[Space, ...]
    steps: tuple[ExecutionStep, ...]
    outputs: tuple[Reference, ...]
    output_spaces: tuple[Space, ...]
    recoveries: tuple[TrustedRecovery | None, ...] = field(repr=False)

    @property
    def recovery_steps(self) -> tuple[int, ...]:
        return tuple(index for index, recovery in enumerate(self.recoveries) if recovery is not None)

    def run(self, encoded_inputs: tuple[bytes, ...]) -> ExecutionResult:
        inputs = validate_inputs(self.input_spaces, encoded_inputs)
        tokens: list[bytes] = []
        events: list[PublicEvent] = []

        def resolve(ref: Reference) -> bytes:
            return inputs[ref.index] if isinstance(ref, InputRef) else tokens[ref.index]

        for index, (step, recovery) in enumerate(zip(self.steps, self.recoveries, strict=True)):
            query = validate_inputs(step.artifact.input_spaces, tuple(resolve(ref) for ref in step.arguments))
            response = validate_word(step.artifact.output_port.space, step.artifact.apply(query))
            events.append(PublicEvent(index, query, response, step.artifact.output_port))
            token = response if recovery is None else recovery.recover(query, response)
            tokens.append(validate_word(step.artifact.output_port.space, token))
        outputs = tuple(validate_word(space, resolve(ref)) for ref, space in zip(self.outputs, self.output_spaces, strict=True))
        return ExecutionResult(outputs, tuple(events))


def compile_program(
    program: Program, input_codebooks: tuple[Codebook, ...],
    node_codebooks: tuple[Codebook, ...], backends: tuple[Backend, ...],
    mode: ExecutionMode = ExecutionMode.PUBLIC_ONLY,
) -> ExecutionPlan:
    """Build each node with its graph-derived codebooks and enforce nominal ports."""
    if not isinstance(program, Program) or not isinstance(mode, ExecutionMode):
        raise TypeError('compilation requires Program and ExecutionMode')
    inputs, nodes, backends = tuple(input_codebooks), tuple(node_codebooks), tuple(backends)
    if len(inputs) != len(program.inputs) or len(nodes) != len(program.nodes) or len(backends) != len(nodes):
        raise ValueError('compilation needs one codebook per input/node and one backend per node')
    for book, expected in zip(inputs + nodes, program.inputs + tuple(node.function.output for node in program.nodes), strict=True):
        if not isinstance(book, Codebook):
            raise TypeError('compilation requires Codebook objects')
        if book.space.type != expected:
            raise ValueError('codebook has the wrong nominal semantic type')

    def resolve(ref: Reference) -> Codebook:
        return inputs[ref.index] if isinstance(ref, InputRef) else nodes[ref.index]

    steps, recoveries = [], []
    for node, output, backend in zip(program.nodes, nodes, backends, strict=True):
        books = tuple(resolve(ref) for ref in node.arguments)
        built = backend.build(node.function, books, output)
        if not isinstance(built, BuiltMap):
            raise TypeError('backend must return BuiltMap')
        artifact, recovery = built.artifact, built.recovery
        if not isinstance(artifact.output_port, Port):
            raise TypeError('artifact output must be a Port')
        if tuple(artifact.input_spaces) != tuple(book.space for book in books) or artifact.output_port.space != output.space:
            raise ValueError('backend ports do not match graph representation spaces')
        if artifact.output_port.form is PortForm.MASKED_RESPONSE and recovery is None:
            raise ValueError('masked response cannot yield a semantic token without recovery')
        if recovery is not None:
            if tuple(recovery.input_spaces) != tuple(book.space for book in books) or recovery.output_space != output.space:
                raise ValueError('recovery ports do not match graph representation spaces')
            if mode is ExecutionMode.PUBLIC_ONLY:
                raise ValueError('public-only execution cannot require trusted recovery')
        steps.append(ExecutionStep(node.arguments, artifact))
        recoveries.append(recovery)
    return ExecutionPlan(tuple(book.space for book in inputs), tuple(steps), program.outputs,
                         tuple(resolve(ref).space for ref in program.outputs), tuple(recoveries))
