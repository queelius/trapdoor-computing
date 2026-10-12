"""Exact finite-ensemble correctness and public-observation analysis.

Results condition on the supplied codebooks, law, built artifacts and observer;
they are not hidden-key cryptographic security guarantees.
"""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import fsum, log2, prod
from types import MappingProxyType
from typing import Callable, Hashable, Mapping

from .execution import ExecutionPlan, PublicEvent
from .representations import Codebook
from .semantics import InputRef, Program, _integer

LatentInput = tuple[int, ...]
DecodedOutput = tuple[int | None, ...]
Observer = Callable[[tuple[PublicEvent, ...]], Hashable]
Secret = Callable[[LatentInput], Hashable]


@dataclass(frozen=True, slots=True)
class ChannelAnalysis:
    joint: Mapping[tuple[Hashable, Hashable], Fraction]
    prior_guessing: Fraction
    posterior_guessing: Fraction
    mutual_information_bits: float


@dataclass(frozen=True, slots=True)
class ExactAnalysis:
    cases: int
    joint_outputs: Mapping[tuple[LatentInput, DecodedOutput], Fraction]
    error_probability: Fraction
    per_input_error: Mapping[LatentInput, Fraction]
    observation: ChannelAnalysis


def _validate_masses(masses: Mapping[Hashable, Fraction]) -> None:
    for mass in masses.values():
        if not isinstance(mass, Fraction):
            raise TypeError('probability masses must be exact Fractions')
        if mass < 0:
            raise ValueError('probability masses must be nonnegative')
    if sum(masses.values(), Fraction()) != 1:
        raise ValueError('probability masses must sum exactly to one')


def analyze_channel(joint_law: Mapping[tuple[Hashable, Hashable], Fraction]) -> ChannelAnalysis:
    """Analyze a normalized joint law over (secret, observation) pairs."""
    joint = dict(joint_law)
    _validate_masses(joint)
    secrets: dict[Hashable, Fraction] = defaultdict(Fraction)
    observations: dict[Hashable, Fraction] = defaultdict(Fraction)
    best: dict[Hashable, Fraction] = defaultdict(Fraction)
    for key, mass in joint.items():
        if not isinstance(key, tuple) or len(key) != 2:
            raise ValueError('channel keys must be (secret, observation) pairs')
        secret, observation = key
        if mass:
            secrets[secret] += mass
            observations[observation] += mass
            best[observation] = max(best[observation], mass)
    # Logs of exact rationals avoid floating underflow for very small masses.
    information_terms = []
    for (secret, observation), mass in joint.items():
        if mass:
            ratio = mass / (secrets[secret] * observations[observation])
            information_terms.append(float(mass) * (log2(ratio.numerator) - log2(ratio.denominator)))
    information = fsum(information_terms)
    return ChannelAnalysis(MappingProxyType(joint), max(secrets.values()), sum(best.values(), Fraction()), information)


@dataclass(frozen=True, slots=True)
class _PreparedAnalysis:
    program: Program
    plan: ExecutionPlan
    inputs: tuple[Codebook, ...]
    outputs: tuple[Codebook, ...]
    law: Mapping[LatentInput, Fraction]
    cases: int


def _require_hashable(value: Hashable, label: str) -> None:
    try:
        hash(value)
    except TypeError as exc:
        raise TypeError(f'{label} must be hashable') from exc


def _prepare_analysis(
    program: Program, plan: ExecutionPlan, input_codebooks: tuple[Codebook, ...],
    output_codebooks: tuple[Codebook, ...], input_law: Mapping[LatentInput, Fraction],
    *, max_cases: int | None = None,
) -> _PreparedAnalysis:
    """Validate every row and count products without Cartesian expansion."""
    if not isinstance(program, Program) or not isinstance(plan, ExecutionPlan):
        raise TypeError('analysis requires Program and ExecutionPlan')
    inputs, outputs = tuple(input_codebooks), tuple(output_codebooks)
    if len(inputs) != len(program.inputs) or len(outputs) != len(program.outputs):
        raise ValueError('analysis codebook counts do not match the program')
    if any(not isinstance(book, Codebook) for book in inputs + outputs):
        raise TypeError('analysis requires Codebook objects')
    for book, domain in zip(inputs, program.inputs, strict=True):
        if book.space.type != domain:
            raise ValueError('input codebook has the wrong nominal type')
    expected_output_types = tuple(program.inputs[ref.index] if isinstance(ref, InputRef) else program.nodes[ref.index].function.output for ref in program.outputs)
    if tuple(book.space.type for book in outputs) != expected_output_types:
        raise ValueError('output codebook has the wrong nominal type')
    if tuple(book.space for book in inputs) != plan.input_spaces or tuple(book.space for book in outputs) != plan.output_spaces:
        raise ValueError('analysis codebooks do not match execution plan spaces')
    law = dict(input_law)
    _validate_masses(law)
    cases = 0
    for values, mass in law.items():
        if not isinstance(values, tuple) or len(values) != len(program.inputs):
            raise ValueError('input law keys must be full latent input tuples')
        for domain, value in zip(program.inputs, values, strict=True):
            domain.validate(value)
        if mass:
            cases += prod(len(book.representations(value)) for book, value in zip(inputs, values, strict=True))
            if max_cases is not None and cases > max_cases:
                raise ValueError('exact representation enumeration exceeds max_cases')
    return _PreparedAnalysis(program, plan, inputs, outputs, MappingProxyType(law), cases)


def _execute_analysis(
    prepared: _PreparedAnalysis, *, observer: Observer | None = None,
    secret: Secret | None = None,
) -> ExactAnalysis:
    """Enumerate a prepared law once, decoding outputs and accumulating channels."""
    program, plan = prepared.program, prepared.plan
    inputs, outputs, law = prepared.inputs, prepared.outputs, prepared.law
    joint_outputs: dict[tuple[LatentInput, DecodedOutput], Fraction] = defaultdict(Fraction)
    joint_observations: dict[tuple[Hashable, Hashable], Fraction] = defaultdict(Fraction)
    errors: dict[LatentInput, Fraction] = {}
    aggregate = Fraction()
    for values, mass in law.items():
        if not mass:
            continue
        representations = tuple(book.representations(value) for book, value in zip(inputs, values, strict=True))
        count = prod(len(words) for words in representations)
        case_mass = mass / count
        expected = program.evaluate(values)
        error = Fraction()
        designated = values if secret is None else secret(values)
        _require_hashable(designated, 'secret result')
        for words in product(*representations):
            result = plan.run(words)
            decoded = tuple(book.decode(word) for book, word in zip(outputs, result.outputs, strict=True))
            joint_outputs[(values, decoded)] += case_mass
            if decoded != expected:
                error += Fraction(1, count)
            observation = result.trace if observer is None else observer(result.trace)
            _require_hashable(observation, 'observer result')
            joint_observations[(designated, observation)] += case_mass
        errors[values] = error
        aggregate += mass * error
    return ExactAnalysis(prepared.cases, MappingProxyType(dict(joint_outputs)), aggregate,
                         MappingProxyType(errors), analyze_channel(joint_observations))


def analyze_program(
    program: Program, plan: ExecutionPlan, input_codebooks: tuple[Codebook, ...],
    output_codebooks: tuple[Codebook, ...], input_law: Mapping[LatentInput, Fraction],
    *, observer: Observer | None = None, secret: Secret | None = None,
    max_cases: int = 100_000,
) -> ExactAnalysis:
    """Enumerate a joint root law and uniform representations of each root value.

    Every root input is sampled once per case and reused at all its graph edges.
    Different root ports' representation choices are conditionally independent
    given the full latent tuple. Output codebooks follow selected output order.
    The default observer sees the public-event tuple; the default secret is the
    full latent input. No private output or recovery is added to that trace.
    """
    _integer(max_cases, minimum=1)
    prepared = _prepare_analysis(program, plan, input_codebooks, output_codebooks,
                                 input_law, max_cases=max_cases)
    return _execute_analysis(prepared, observer=observer, secret=secret)
