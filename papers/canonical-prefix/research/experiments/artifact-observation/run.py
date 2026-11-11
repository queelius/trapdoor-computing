"""Program-backed AND observations and a separate finite permutation oracle.

Run with the framework's Python environment. All laws are finite complete-table
models; none is a computational security claim or a framework backend extension.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from enum import Enum
from fractions import Fraction
from itertools import permutations, product
import json
from math import factorial, fsum, isclose, log2
from types import MappingProxyType
from typing import Callable, Hashable

from trapdoor_framework.analysis import ChannelAnalysis, analyze_channel
from trapdoor_framework.backends.reference import ReferenceArtifact, ReferenceBackend
from trapdoor_framework.contracts import BuiltMap, Evidence, Port
from trapdoor_framework.ensembles import AnalysisWorld, EnsembleAnalysis, PublicView, analyze_ensemble
from trapdoor_framework.execution import compile_program
from trapdoor_framework.representations import Codebook, Space
from trapdoor_framework.semantics import FiniteFunction, FiniteType, InputRef, Node, NodeRef, Program


class Encoding(Enum):
    """Nonempty tuples give independent bit-key groups; empty means a joint permutation."""
    SHARED_FLIPS = (0, 0)
    INDEPENDENT_FLIPS = (0, 1)
    JOINT_PERMUTATION = ()


class ArtifactOrder(Enum):
    TRAINING = 'training'
    CANONICAL = 'canonical'


@dataclass(frozen=True, slots=True)
class CanonicalReferenceBackend:
    """Research-only construction adapter: replace actual storage before execution."""

    def build(self, function: FiniteFunction, inputs: tuple[Codebook, ...], output: Codebook) -> BuiltMap:
        built = ReferenceBackend().build(function, inputs, output)
        artifact = replace(built.artifact, rows=MappingProxyType(dict(sorted(built.artifact.rows.items()))))
        return BuiltMap(artifact)


@dataclass(frozen=True, slots=True)
class ArtifactContext:
    """Every ReferenceArtifact data field, including actual mapping iteration order."""
    construction: ArtifactOrder
    input_spaces: tuple[Space, ...]
    output_port: Port
    evidence: tuple[Evidence, ...]
    rows: tuple[tuple[bytes, bytes], ...]

    @classmethod
    def capture(cls, artifact: ReferenceArtifact, order: ArtifactOrder) -> 'ArtifactContext':
        return cls(order, artifact.input_spaces, artifact.output_port, artifact.evidence,
                   tuple(artifact.rows.items()))


@dataclass(frozen=True, slots=True)
class AndAnalysis:
    encoding: Encoding
    order: ArtifactOrder
    worlds: tuple[AnalysisWorld, ...]
    full: EnsembleAnalysis
    artifact_only: ChannelAnalysis
    equality_agreement: Fraction | None


def build_and_ensemble(encoding: Encoding, order: ArtifactOrder) -> tuple[Program, tuple[AnalysisWorld, ...]]:
    bit = FiniteType('bit', 2)
    if encoding.value:
        domains = (bit, bit)
        groups = tuple(dict.fromkeys(encoding.value))
        input_encodings = []
        for keys in product(range(2), repeat=len(groups)):
            by_group = dict(zip(groups, keys, strict=True))
            input_encodings.append(tuple(tuple(value ^ by_group[group] for value in range(2))
                                         for group in encoding.value))
    else:
        domains = (FiniteType('ordered bit pair', 4),)
        input_encodings = [(permutation,) for permutation in permutations(range(4))]
    function = FiniteFunction('AND', domains, bit, (0, 0, 0, 1))
    program = Program(domains, (Node(function, tuple(InputRef(index) for index in range(len(domains)))),),
                      (NodeRef(0),))
    input_spaces = tuple(Space(domain, 1) for domain in domains)
    output_space = Space(bit, 1)
    law = {values: Fraction(1, 4) for values in product(*(range(domain.cardinality) for domain in domains))}
    backend = ReferenceBackend() if order is ArtifactOrder.TRAINING else CanonicalReferenceBackend()
    worlds = []
    for labels, output_key in product(input_encodings, range(2)):
        inputs = tuple(Codebook(space, tuple((bytes([label]),) for label in permutation))
                       for space, permutation in zip(input_spaces, labels, strict=True))
        output = Codebook(output_space, tuple((bytes([value ^ output_key]),) for value in range(2)))
        plan = compile_program(program, inputs, (output,), (backend,))
        context = ArtifactContext.capture(plan.steps[0].artifact, order)
        worlds.append(AnalysisWorld(Fraction(1, len(input_encodings) * 2), plan, inputs, (output,), law, context))
    return program, tuple(worlds)


def secret_for(encoding: Encoding) -> Callable[[tuple[int, ...]], tuple[int, int]]:
    """Use the same ordered pair secret in the separate and joint representations."""
    return lambda values: values if encoding.value else divmod(values[0], 2)


def analyze_and(encoding: Encoding, order: ArtifactOrder) -> AndAnalysis:
    program, worlds = build_and_ensemble(encoding, order)
    full = analyze_ensemble(program, worlds, secret=secret_for(encoding))
    artifact_only = analyze_ensemble(program, worlds, secret=secret_for(encoding),
                                     observer=lambda view: view.public_context).observation
    agreement = None
    if encoding.value:
        agreement = sum((mass for (latent, view), mass in full.observation.joint.items()
                         if (latent[0] == latent[1]) == (view.trace[0].inputs[0] == view.trace[0].inputs[1])),
                        Fraction())
    return AndAnalysis(encoding, order, worlds, full, artifact_only, agreement)


def posterior(channel: ChannelAnalysis, observation: Hashable) -> dict[Hashable, Fraction]:
    masses = {secret: mass for (secret, view), mass in channel.joint.items() if view == observation}
    total = sum(masses.values(), Fraction())
    return {secret: mass / total for secret, mass in masses.items()}


class NominalSerializer:
    """Bijectively rename fixed public nominal identities for deterministic JSON.

    This changes only serialization after channel analysis. It never projects the
    observer or makes world-dependent spaces equivalent.
    """

    def __init__(self, world: AnalysisWorld):
        self.spaces = tuple(dict.fromkeys(world.plan.input_spaces + world.plan.output_spaces))
        self.types = tuple(dict.fromkeys(space.type for space in self.spaces))

    def port(self, port: Port) -> dict:
        return {'space': self.spaces.index(port.space), 'form': port.form.value}

    def context(self, context: ArtifactContext) -> dict:
        return {
            'construction': context.construction.value,
            'input_spaces': [self.spaces.index(space) for space in context.input_spaces],
            'output_port': self.port(context.output_port),
            'evidence': [{'kind': item.kind.value, 'statement': item.statement,
                          'assumptions': list(item.assumptions), 'provenance': list(item.provenance)}
                         for item in context.evidence],
            'ordered_rows': [[key.hex(), value.hex()] for key, value in context.rows],
        }

    def observation(self, view: ArtifactContext | PublicView) -> dict:
        if isinstance(view, ArtifactContext):
            return {'artifact': self.context(view)}
        return {
            'artifact': self.context(view.public_context),
            'trace': [{'node_index': event.node_index, 'inputs': [word.hex() for word in event.inputs],
                       'response': event.response.hex(), 'output_port': self.port(event.output_port)}
                      for event in view.trace],
        }

    def contracts(self) -> dict:
        return {
            'types': [{'id': index, 'name': domain.name, 'cardinality': domain.cardinality}
                      for index, domain in enumerate(self.types)],
            'spaces': [{'id': index, 'type': self.types.index(space.type), 'width_bytes': space.width_bytes}
                       for index, space in enumerate(self.spaces)],
        }


def channel_report(channel: ChannelAnalysis, serializer: NominalSerializer, scope: str) -> dict:
    observations = tuple(dict.fromkeys(view for _, view in channel.joint))
    identities = {view: index for index, view in enumerate(observations)}
    totals = defaultdict(Fraction)
    for (_, view), mass in channel.joint.items():
        totals[view] += mass
    return {
        'scope': scope,
        'prior_guessing': str(channel.prior_guessing),
        'posterior_guessing': str(channel.posterior_guessing),
        'mutual_information_bits': channel.mutual_information_bits,
        'observations': [serializer.observation(view) for view in observations],
        'joint_records': [{'secret': list(secret), 'observation': identities[view],
                           'mass': str(mass), 'posterior': str(mass / totals[view])}
                          for (secret, view), mass in channel.joint.items()],
    }


@dataclass(frozen=True, slots=True)
class TableQuery:
    table: tuple[int, ...]
    query: int


@dataclass(frozen=True, slots=True)
class FiberAnalysis:
    cases: int
    channel: ChannelAnalysis


def fiber_channel(function: tuple[int, ...], prior: tuple[Fraction, ...]) -> FiberAnalysis:
    """Direct oracle for a surjection to consecutive labels; no compiled artifacts."""
    size, outputs = len(function), max(function) + 1
    worlds = factorial(size) * factorial(outputs)
    joint = defaultdict(Fraction)
    cases = 0
    for domain_permutation, output_permutation in product(permutations(range(size)), permutations(range(outputs))):
        table = [0] * size
        for latent, encoded in enumerate(domain_permutation):
            table[encoded] = output_permutation[function[latent]]
        for latent, probability in enumerate(prior):
            view = TableQuery(tuple(table), domain_permutation[latent])
            joint[latent, view] += probability / worlds
            cases += 1
    return FiberAnalysis(cases, analyze_channel(joint))


def check_symmetry() -> dict:
    """Exhaust all 92 surjections with 1..4 inputs and two full-support priors.

    For each observed table/query, compare the complete posterior distribution
    with the prior restricted to latent inputs with the observed output-fiber size.
    This is a specialized elementary symmetry check, not a novelty claim.
    """
    rows = []
    surjections = cases = posterior_rows = posterior_violations = metric_violations = 0
    for size in range(1, 5):
        for outputs in range(1, size + 1):
            for function in product(range(outputs), repeat=size):
                if set(function) != set(range(outputs)):
                    continue
                surjections += 1
                multiplicities = Counter(function)
                fiber_sizes = tuple(multiplicities[value] for value in function)
                for weights in ((1,) * size, tuple(range(1, size + 1))):
                    prior = tuple(Fraction(weight, sum(weights)) for weight in weights)
                    result = fiber_channel(function, prior)
                    cases += result.cases
                    by_view = defaultdict(dict)
                    for (latent, view), mass in result.channel.joint.items():
                        by_view[view][latent] = mass
                    violations = 0
                    for view, masses in by_view.items():
                        observed_size = view.table.count(view.table[view.query])
                        restricted = {latent: probability for latent, probability in enumerate(prior)
                                      if fiber_sizes[latent] == observed_size}
                        expected_total = sum(restricted.values(), Fraction())
                        actual_total = sum(masses.values(), Fraction())
                        expected = {latent: probability / expected_total for latent, probability in restricted.items()}
                        actual = {latent: mass / actual_total for latent, mass in masses.items()}
                        violations += actual != expected
                    posterior_rows += len(by_view)
                    posterior_violations += violations
                    size_law = defaultdict(Fraction)
                    for fiber_size, probability in zip(fiber_sizes, prior, strict=True):
                        size_law[fiber_size] += probability
                    expected_guess = sum((max(prior[latent] for latent in range(size)
                                               if fiber_sizes[latent] == fiber_size)
                                          for fiber_size in size_law), Fraction())
                    expected_information = -fsum(float(mass) * log2(mass) for mass in size_law.values())
                    metrics_match = (result.channel.posterior_guessing == expected_guess and
                                     isclose(result.channel.mutual_information_bits, expected_information, abs_tol=1e-12))
                    metric_violations += not metrics_match
                    rows.append({
                        'function': list(function), 'prior': [str(mass) for mass in prior],
                        'world_input_cases': result.cases, 'posterior_rows_checked': len(by_view),
                        'posterior_law_violations': violations,
                        'posterior_guessing': str(result.channel.posterior_guessing),
                        'predicted_posterior_guessing': str(expected_guess),
                        'mutual_information_bits': result.channel.mutual_information_bits,
                        'predicted_mutual_information_bits': expected_information,
                        'metrics_match': metrics_match,
                    })
    return {
        'method': 'Direct finite oracle, separate from the compiled AND experiment.',
        'claim': 'Posterior equals the prior restricted to inputs with the observed output-fiber size.',
        'uniform_prior_corollary': 'Guessing probability is distinct positive fiber sizes / input size; MI is entropy of fiber size.',
        'scope': 'Elementary finite symmetry law under independent uniform domain/codomain permutations; no novelty claim.',
        'surjections': surjections, 'experiments': len(rows), 'world_input_cases': cases,
        'posterior_rows_checked': posterior_rows, 'posterior_law_violations': posterior_violations,
        'metric_law_violations': metric_violations, 'results': rows,
    }


def run_study() -> dict:
    experiments = []
    for order, encoding in product(ArtifactOrder, Encoding):
        result = analyze_and(encoding, order)
        serializer = NominalSerializer(result.worlds[0])
        experiments.append({
            'encoding': encoding.name.lower(), 'artifact_order': order.value,
            'worlds': len(result.worlds), 'cases': result.full.cases,
            'nominal_contracts': serializer.contracts(),
            'error_probability': str(result.full.error_probability),
            'ciphertext_equality_agreement_probability': (
                None if result.equality_agreement is None else str(result.equality_agreement)),
            'channels': [channel_report(result.artifact_only, serializer, 'artifact_only'),
                         channel_report(result.full.observation, serializer, 'artifact_and_trace')],
        })
    return {
        'study': 'artifact-observation', 'schema_version': 1,
        'assumptions': {
            'input': 'Independent uniform latent bits; secret is their ordered pair.',
            'input_encoding': 'Uniform bit-flip key per distinct group, or uniform permutation of all four pairs.',
            'output_encoding': 'Independent uniform bit-flip key in every regime.',
            'artifact': 'ReferenceArtifact complete encoded table, deterministic fallback, and fixed public metadata.',
            'training_order': 'Original mapping retains lexicographic latent training insertion order.',
            'canonical_order': 'Construction physically replaces rows with an immutable mapping sorted by encoded key.',
            'observer': 'Actual ordered artifact rows and all artifact fields; full PublicView trace for artifact_and_trace.',
            'artifact_only': 'Explicit projection omitting the execution trace.',
            'nominal_spaces': 'Types and spaces are fixed across worlds within each ensemble.',
            'serialization': 'After analysis, fixed nominal identities are bijectively renamed by local contract indices; bytes are hexadecimal.',
            'equality': 'Compare latent-bit equality and two ciphertext-input equality; inapplicable to the one-token joint codec.',
            'scope': 'Finite complete-table experiment, not computational security or an assertion about other backends.',
            'arithmetic': 'Masses, guessing probabilities, and posteriors are exact rational strings; MI uses floating point.',
        },
        'experiments': experiments,
        'symmetry_check': check_symmetry(),
    }


def main() -> None:
    print(json.dumps(run_study(), indent=2, sort_keys=True, allow_nan=False))


if __name__ == '__main__':
    main()
