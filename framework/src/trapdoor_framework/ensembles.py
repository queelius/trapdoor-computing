"""Exact finite mixtures over explicitly declared worlds and public context.

Observations describe the supplied finite experiment. Artifact identity or other
side information must be declared by the caller; no security guarantee follows
from omitting it.
"""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from types import MappingProxyType
from typing import Callable, Hashable, Mapping

from .analysis import (
    ChannelAnalysis, DecodedOutput, ExactAnalysis, LatentInput, _execute_analysis,
    _prepare_analysis, _require_hashable, analyze_channel,
)
from .execution import ExecutionPlan, PublicEvent
from .representations import Codebook
from .semantics import Program, _integer


@dataclass(frozen=True, slots=True)
class AnalysisWorld:
    probability: Fraction
    plan: ExecutionPlan
    input_codebooks: tuple[Codebook, ...]
    output_codebooks: tuple[Codebook, ...]
    input_law: Mapping[tuple[int, ...], Fraction]
    public_context: Hashable = ()

    def __post_init__(self) -> None:
        if not isinstance(self.probability, Fraction):
            raise TypeError('world probability must be an exact Fraction')
        if self.probability < 0:
            raise ValueError('world probability must be nonnegative')
        _require_hashable(self.public_context, 'public context')
        object.__setattr__(self, 'input_codebooks', tuple(self.input_codebooks))
        object.__setattr__(self, 'output_codebooks', tuple(self.output_codebooks))
        object.__setattr__(self, 'input_law', MappingProxyType(dict(self.input_law)))


@dataclass(frozen=True, slots=True)
class PublicView:
    public_context: Hashable
    trace: tuple[PublicEvent, ...]

    def __post_init__(self) -> None:
        _require_hashable(self.public_context, 'public context')
        object.__setattr__(self, 'trace', tuple(self.trace))


@dataclass(frozen=True, slots=True)
class EnsembleAnalysis:
    cases: int
    joint_outputs: Mapping[tuple[LatentInput, DecodedOutput], Fraction]
    error_probability: Fraction
    per_input_error: Mapping[LatentInput, Fraction]
    observation: ChannelAnalysis
    per_world: tuple[ExactAnalysis | None, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, 'joint_outputs', MappingProxyType(dict(self.joint_outputs)))
        object.__setattr__(self, 'per_input_error', MappingProxyType(dict(self.per_input_error)))
        object.__setattr__(self, 'per_world', tuple(self.per_world))


def analyze_ensemble(
    program: Program, worlds: tuple[AnalysisWorld, ...], *,
    observer: Callable[[PublicView], Hashable] | None = None,
    secret: Callable[[LatentInput], Hashable] | None = None,
    max_cases: int = 100_000,
) -> EnsembleAnalysis:
    """Preflight all worlds, then mix joint laws before calculating metrics.

    Each positive world draws from its local input law and uniform independent
    root representations. Zero-probability worlds validate but never execute.
    Conditional diagnostics use the same public projection as the mixed law.
    """
    _integer(max_cases, minimum=1)
    worlds = tuple(worlds)
    if any(not isinstance(world, AnalysisWorld) for world in worlds):
        raise TypeError('ensemble requires AnalysisWorld objects')
    if sum((world.probability for world in worlds), Fraction()) != 1:
        raise ValueError('world probabilities must sum exactly to one')
    prepared = tuple(_prepare_analysis(program, world.plan, world.input_codebooks,
                                      world.output_codebooks, world.input_law)
                     for world in worlds)
    cases = sum(item.cases for world, item in zip(worlds, prepared, strict=True) if world.probability)
    if cases > max_cases:
        raise ValueError('exact representation enumeration exceeds max_cases')
    joint_outputs: dict[tuple[LatentInput, DecodedOutput], Fraction] = defaultdict(Fraction)
    joint_observations: dict[tuple[Hashable, Hashable], Fraction] = defaultdict(Fraction)
    input_masses: dict[LatentInput, Fraction] = defaultdict(Fraction)
    error_masses: dict[LatentInput, Fraction] = defaultdict(Fraction)
    aggregate = Fraction()
    per_world: list[ExactAnalysis | None] = []
    for world, item in zip(worlds, prepared, strict=True):
        if not world.probability:
            per_world.append(None)
            continue

        def observe(trace: tuple[PublicEvent, ...]) -> Hashable:
            view = PublicView(world.public_context, trace)
            return view if observer is None else observer(view)

        result = _execute_analysis(item, observer=observe, secret=secret)
        per_world.append(result)
        for key, mass in result.joint_outputs.items():
            joint_outputs[key] += world.probability * mass
        for key, mass in result.observation.joint.items():
            joint_observations[key] += world.probability * mass
        for values, error in result.per_input_error.items():
            mass = world.probability * item.law[values]
            input_masses[values] += mass
            error_masses[values] += mass * error
        aggregate += world.probability * result.error_probability
    return EnsembleAnalysis(cases, joint_outputs, aggregate,
                            {values: error_masses[values] / mass for values, mass in input_masses.items()},
                            analyze_channel(joint_observations), tuple(per_world))
