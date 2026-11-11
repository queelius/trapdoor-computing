"""Exact finite membership channels and private-decoder countermodels.

No framework or manuscript imports: the likelihood oracle is constructed directly
from the experiment's source events. Fractions decide all finite comparisons.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import groupby, product
import json
from math import comb, log2, prod
from typing import Callable, Iterator, Mapping, TypeVar

F = Fraction
Label = int
Observation = tuple[Label | None, ...]
T = TypeVar("T")


def exact_probability(value: Fraction | int) -> Fraction:
    """Do not silently turn a rounded binary float into an exact constraint."""
    if isinstance(value, bool) or not isinstance(value, (Fraction, int)):
        raise TypeError("probabilities must be Fraction or int, not float or bool")
    result = F(value)
    if not 0 <= result <= 1:
        raise ValueError("probabilities must be in [0, 1]")
    return result


def probability_vector(values: tuple[Fraction, ...], *, complete: bool) -> tuple[Fraction, ...]:
    result = tuple(exact_probability(value) for value in values)
    if not result:
        raise ValueError("a probability vector must be nonempty")
    total = sum(result, F(0))
    if (complete and total != 1) or (not complete and total > 1):
        raise ValueError("probability vector has the wrong total mass")
    return result


def nonnegative_integer(value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("an integer is required")
    if value < 0:
        raise ValueError("a nonnegative integer is required")
    return value


@dataclass(frozen=True)
class MembershipChannel:
    """Public decoded tuple under exact member correctness.

    Each nonmember marginal lists valid-label probabilities; its unlisted mass
    is reject (None). Instances are conditionally independent for nonmembers.
    These are source probabilities, not decoder-class cardinalities. A zero
    nonmember probability can coexist with a represented, correctly decoded
    member label. It contradicts the uniform-raw-output region model only when
    that additional model is assumed (as it is in AllocationProblem).
    """

    member_output: tuple[Fraction, ...]
    nonmember_outputs: tuple[tuple[Fraction, ...], ...]
    member_prior: Fraction = F(1, 2)

    def __post_init__(self) -> None:
        member = probability_vector(self.member_output, complete=True)
        outputs = tuple(probability_vector(row, complete=False) for row in self.nonmember_outputs)
        if not outputs or any(len(row) != len(member) for row in outputs):
            raise ValueError("at least one instance with matching label count is required")
        object.__setattr__(self, "member_output", member)
        object.__setattr__(self, "nonmember_outputs", outputs)
        object.__setattr__(self, "member_prior", exact_probability(self.member_prior))

    @property
    def uniform_raw_output_support_gaps(self) -> tuple[int, ...]:
        """Labels incompatible with uniform nonmember raw outputs and correctness.

        Only if raw outputs are uniform on the entire finite decoder range does
        zero decoded nonmember mass imply an empty representation class. This
        diagnostic imposes no representability claim on a generic channel.
        """
        return tuple(y for y, mass in enumerate(self.member_output)
                     if mass > 0 and any(row[y] == 0 for row in self.nonmember_outputs))


@dataclass(frozen=True)
class LikelihoodRow:
    observation: Observation
    member_joint: Fraction
    nonmember_joint: Fraction

    @property
    def posterior_member(self) -> Fraction | None:
        mass = self.member_joint + self.nonmember_joint
        return self.member_joint / mass if mass else None


@dataclass(frozen=True)
class Accuracy:
    rule_accuracy: Fraction
    bayes_accuracy: Fraction


def joint_likelihoods(channel: MembershipChannel) -> tuple[LikelihoodRow, ...]:
    """Enumerate all decoded observations, including zero-mass rows.

    Build the two conditional source laws separately, then apply the prior.
    This deliberately does not call the closed-form metric function.
    """
    repetitions = len(channel.nonmember_outputs)
    member_law = {(y,) * repetitions: mass for y, mass in enumerate(channel.member_output)}
    marginals = [dict(enumerate(row)) | {None: 1 - sum(row)}
                 for row in channel.nonmember_outputs]
    rows = []
    for observation in product(*[tuple(row) for row in marginals]):
        filler = prod((row[symbol] for row, symbol in zip(marginals, observation)), start=F(1))
        rows.append(LikelihoodRow(
            observation,
            channel.member_prior * member_law.get(observation, F(0)),
            (1 - channel.member_prior) * filler,
        ))
    return tuple(rows)


def formula_metrics(channel: MembershipChannel) -> Accuracy:
    pi = channel.member_prior
    diagonal = tuple(prod((row[y] for row in channel.nonmember_outputs), start=F(1))
                     for y in range(len(channel.member_output)))
    return Accuracy(
        1 - (1 - pi) * sum(diagonal),
        1 - sum(min(pi * p, (1 - pi) * q) for p, q in zip(channel.member_output, diagonal)),
    )


def likelihood_metrics(channel: MembershipChannel) -> Accuracy:
    """Infer by an explicit decision on every row of the likelihood table."""
    rule, bayes = F(0), F(0)
    for row in joint_likelihoods(channel):
        valid_coincidence = row.observation[0] is not None and len(set(row.observation)) == 1
        rule += row.member_joint if valid_coincidence else row.nonmember_joint
        bayes += max(row.member_joint, row.nonmember_joint)
    return Accuracy(rule, bayes)


@dataclass(frozen=True)
class PrivateDecoderWorld:
    """A separate experiment: an observer sees maps and raw input/output tokens.

    Decoders and latent functions are private. The two output alphabets may have
    different finite token cardinalities. Public maps have one entry per input.
    """

    input_probabilities: tuple[Fraction, ...]
    public_maps: tuple[tuple[int, ...], tuple[int, ...]]
    private_decoders: tuple[tuple[int, ...], tuple[int, ...]]

    def __post_init__(self) -> None:
        probabilities = probability_vector(self.input_probabilities, complete=True)
        maps = tuple(tuple(nonnegative_integer(x) for x in row) for row in self.public_maps)
        decoders = tuple(tuple(nonnegative_integer(x) for x in row) for row in self.private_decoders)
        if len(maps) != 2 or len(decoders) != 2:
            raise ValueError("the joint-distribution witness has exactly two output maps")
        for mapping, decoder in zip(maps, decoders):
            if len(mapping) != len(probabilities) or any(token >= len(decoder) for token in mapping):
                raise ValueError("public map domain or decoder token range is inconsistent")
        object.__setattr__(self, "input_probabilities", probabilities)
        object.__setattr__(self, "public_maps", maps)
        object.__setattr__(self, "private_decoders", decoders)

    def raw_observation_law(self) -> dict[tuple[int, int, int], Fraction]:
        return {(x, self.public_maps[0][x], self.public_maps[1][x]): mass
                for x, mass in enumerate(self.input_probabilities) if mass}

    def latent_joint_law(self) -> dict[tuple[int, int], Fraction]:
        law: dict[tuple[int, int], Fraction] = {}
        for x, mass in enumerate(self.input_probabilities):
            if mass:
                pair = tuple(decoder[mapping[x]] for mapping, decoder
                             in zip(self.public_maps, self.private_decoders))
                law[pair] = law.get(pair, F(0)) + mass
        return law


def canonical_label_witness() -> tuple[PrivateDecoderWorld, PrivateDecoderWorld]:
    probabilities = (F(2, 5), F(1, 10), F(1, 10), F(2, 5))
    maps = ((0, 0, 1, 1), (0, 1, 0, 1))
    return (PrivateDecoderWorld(probabilities, maps, ((0, 1), (0, 1))),
            PrivateDecoderWorld(probabilities, maps, ((0, 1), (1, 0))))


def private_partition_witness() -> tuple[PrivateDecoderWorld, PrivateDecoderWorld]:
    probabilities = (F(1, 4),) * 4
    maps = ((0, 1, 2, 3),) * 2
    return (PrivateDecoderWorld(probabilities, maps, ((0, 0, 1, 1), (0, 0, 1, 1))),
            PrivateDecoderWorld(probabilities, maps, ((0, 0, 1, 1), (0, 1, 0, 1))))


def total_variation(first: Mapping[T, Fraction], second: Mapping[T, Fraction]) -> Fraction:
    probability_vector(tuple(first.values()), complete=True)
    probability_vector(tuple(second.values()), complete=True)
    return sum((abs(first.get(key, F(0)) - second.get(key, F(0)))
                for key in first.keys() | second.keys()), F(0)) / 2


def mutual_information_bits(joint: Mapping[tuple[int, int], Fraction]) -> float:
    probability_vector(tuple(joint.values()), complete=True)
    left: dict[int, Fraction] = {}
    right: dict[int, Fraction] = {}
    for (a, b), mass in joint.items():
        left[a] = left.get(a, F(0)) + mass
        right[b] = right.get(b, F(0)) + mass
    return sum(float(mass) * log2(mass / (left[a] * right[b]))
               for (a, b), mass in joint.items() if mass)


def integer_compositions(total: int, parts: int, *, minimum: int = 1) -> Iterator[tuple[int, ...]]:
    """Lexicographic finite allocations; minimum=0 is a diagnostic relaxation."""
    total, parts, minimum = (nonnegative_integer(x) for x in (total, parts, minimum))
    if parts == 0:
        raise ValueError("a composition needs at least one part")
    if total < parts * minimum:
        return
    if parts == 1:
        yield (total,)
        return
    for first in range(minimum, total - (parts - 1) * minimum + 1):
        for rest in integer_compositions(total - first, parts - 1, minimum=minimum):
            yield (first, *rest)


@dataclass(frozen=True)
class AllocationProblem:
    """Finite decoder regions under uniform raw nonmember outputs.

    Region counts measure actual cardinalities in the complete width-bit range;
    their normalized values are source probabilities only under this model.
    """

    width: int
    acceptance_budget: int
    member_output: tuple[Fraction, ...]
    stored_counts: tuple[int, ...]
    repetitions: int = 2
    member_prior: Fraction = F(1, 2)
    minimum_build_success: Fraction = F(0)

    def __post_init__(self) -> None:
        width = nonnegative_integer(self.width)
        budget = nonnegative_integer(self.acceptance_budget)
        repetitions = nonnegative_integer(self.repetitions)
        probabilities = probability_vector(self.member_output, complete=True)
        counts = tuple(nonnegative_integer(n) for n in self.stored_counts)
        if not all(probabilities):
            raise ValueError("allocation experiments require a full-support member law")
        if not len(probabilities) <= budget <= 2**width:
            raise ValueError("budget cannot represent every label or exceeds the bit width")
        if len(counts) != len(probabilities) or not all(counts):
            raise ValueError("each positive-probability member label must occur among stored keys")
        if repetitions == 0:
            raise ValueError("at least one observed instance is required")
        object.__setattr__(self, "member_output", probabilities)
        object.__setattr__(self, "stored_counts", counts)
        object.__setattr__(self, "member_prior", exact_probability(self.member_prior))
        object.__setattr__(self, "minimum_build_success", exact_probability(self.minimum_build_success))


@dataclass(frozen=True)
class AllocationPoint:
    counts: tuple[int, ...]
    acceptance: tuple[Fraction, ...]
    metrics: Accuracy
    build_success: Fraction
    build_feasible: bool

    @property
    def expected_seed_trials(self) -> Fraction:
        return 1 / self.build_success


def evaluate_allocation(problem: AllocationProblem, counts: tuple[int, ...]) -> AllocationPoint:
    counts = tuple(nonnegative_integer(n) for n in counts)
    if (len(counts) != len(problem.member_output) or not all(counts)
            or sum(counts) != problem.acceptance_budget):
        raise ValueError("acceptance counts must be positive and exhaust the exact budget")
    acceptance = tuple(F(k, 2**problem.width) for k in counts)
    channel = MembershipChannel(problem.member_output, (acceptance,) * problem.repetitions,
                                problem.member_prior)
    success = prod((alpha**n for alpha, n in zip(acceptance, problem.stored_counts)), start=F(1))
    return AllocationPoint(counts, acceptance, formula_metrics(channel), success,
                           success >= problem.minimum_build_success)


def pareto_frontier(points: tuple[AllocationPoint, ...]) -> tuple[AllocationPoint, ...]:
    """Minimize Bayes accuracy and maximize one-seed build success, retaining ties."""
    ordered = sorted(points, key=lambda p: (p.metrics.bayes_accuracy, -p.build_success, p.counts))
    frontier = []
    best_earlier_success = F(-1)
    for _, group in groupby(ordered, key=lambda p: p.metrics.bayes_accuracy):
        same_accuracy = tuple(group)
        best_success = same_accuracy[0].build_success
        if best_success > best_earlier_success:
            frontier.extend(p for p in same_accuracy if p.build_success == best_success)
            best_earlier_success = best_success
    return tuple(frontier)


def all_minimizers(points: tuple[AllocationPoint, ...],
                   objective: Callable[[AllocationPoint], Fraction]) -> tuple[AllocationPoint, ...]:
    if not points:
        return ()
    best = min(objective(point) for point in points)
    return tuple(point for point in points if objective(point) == best)


@dataclass(frozen=True)
class ZeroSupportRelaxation:
    bayes_accuracy: Fraction
    counts: tuple[tuple[int, ...], ...]
    allocations_checked: int


@dataclass(frozen=True)
class AllocationSearch:
    points: tuple[AllocationPoint, ...]
    unconstrained_optima: tuple[AllocationPoint, ...]
    feasible_optima: tuple[AllocationPoint, ...]
    rule_optima: tuple[AllocationPoint, ...]
    build_optima: tuple[AllocationPoint, ...]
    pareto: tuple[AllocationPoint, ...]
    zero_support_relaxation: ZeroSupportRelaxation


def search_allocations(problem: AllocationProblem) -> AllocationSearch:
    labels = len(problem.member_output)
    points = tuple(evaluate_allocation(problem, counts)
                   for counts in integer_compositions(problem.acceptance_budget, labels))
    relaxed = []
    for counts in integer_compositions(problem.acceptance_budget, labels, minimum=0):
        alpha = tuple(F(k, 2**problem.width) for k in counts)
        channel = MembershipChannel(problem.member_output, (alpha,) * problem.repetitions,
                                    problem.member_prior)
        relaxed.append((formula_metrics(channel).bayes_accuracy, counts))
    best_relaxed = min(value for value, _ in relaxed)
    return AllocationSearch(
        points,
        all_minimizers(points, lambda p: p.metrics.bayes_accuracy),
        all_minimizers(tuple(p for p in points if p.build_feasible), lambda p: p.metrics.bayes_accuracy),
        all_minimizers(points, lambda p: p.metrics.rule_accuracy),
        all_minimizers(points, lambda p: -p.build_success),
        pareto_frontier(points),
        ZeroSupportRelaxation(best_relaxed, tuple(k for value, k in relaxed if value == best_relaxed),
                              len(relaxed)),
    )


@dataclass(frozen=True)
class ContinuousRelaxation:
    acceptance: tuple[float, ...]
    bayes_accuracy: float


def continuous_balanced_relaxation(member_output: tuple[Fraction, ...], repetitions: int,
                                  *, acceptance_budget: Fraction = F(1)) -> ContinuousRelaxation:
    """Known capped-majorization baseline, without positive-support/build constraints.

    Only for a balanced membership prior. Floating roots are descriptive output;
    this calculation never decides finite feasibility or selects finite optima.
    """
    member = probability_vector(member_output, complete=True)
    repetitions = nonnegative_integer(repetitions)
    if repetitions == 0:
        raise ValueError("at least one instance is required")
    remaining = float(exact_probability(acceptance_budget))
    alpha = [0.0] * len(member)
    for y in sorted(range(len(member)), key=lambda y: (-member[y], y)):
        take = min(float(member[y]) ** (1 / repetitions), remaining)
        alpha[y] = take
        remaining = max(0.0, remaining - take)
    accuracy = 1 - sum(min(float(p), a**repetitions) for p, a in zip(member, alpha)) / 2
    return ContinuousRelaxation(tuple(alpha), accuracy)


def verify_formula_grid() -> dict:
    """Full row oracle over heterogeneous marginal grids, including reject mass."""
    channel_count = row_count = formula_failures = normalization_failures = 0
    uniform_support_gap_count = 0
    grids = (
        (2, 3, (1, 2), (F(0), F(1, 4), F(1, 2), F(3, 4), F(1))),
        (3, 2, (1, 2), (F(0), F(1, 2), F(1))),
        (2, 2, (3,), (F(0), F(1, 2), F(1))),
    )
    descriptions = []
    for labels, denominator, repetitions, priors in grids:
        before = channel_count
        members = tuple(tuple(F(k, denominator) for k in counts)
                        for counts in integer_compositions(denominator, labels, minimum=0))
        marginals = tuple(tuple(F(k, denominator) for k in counts[:-1])
                          for counts in integer_compositions(denominator, labels + 1, minimum=0))
        for t in repetitions:
            for member, prior, alpha in product(members, priors, product(marginals, repeat=t)):
                channel = MembershipChannel(member, alpha, prior)
                rows = joint_likelihoods(channel)
                channel_count += 1
                row_count += len(rows)
                formula_failures += formula_metrics(channel) != likelihood_metrics(channel)
                normalization_failures += (sum(row.member_joint for row in rows) != prior
                                           or sum(row.nonmember_joint for row in rows) != 1 - prior)
                uniform_support_gap_count += bool(channel.uniform_raw_output_support_gaps)
        descriptions.append({"labels": labels, "probability_denominator": denominator,
                             "repetitions": list(repetitions), "member_priors": list(map(str, priors)),
                             "channels_checked": channel_count - before})
    return {
        "channels_checked": channel_count,
        "observation_rows_checked": row_count,
        "formula_mismatches": formula_failures,
        "normalization_failures": normalization_failures,
        "independent_nonmember_instances": True,
        "channels_incompatible_with_uniform_raw_output_model": uniform_support_gap_count,
        "grids": descriptions,
    }


def negative_log2(value: Fraction) -> float:
    return log2(value.denominator) - log2(value.numerator)


def point_record(point: AllocationPoint, problem: AllocationProblem) -> dict:
    total_cost = negative_log2(point.build_success)
    return {
        "counts": list(point.counts),
        "acceptance_probabilities": list(map(str, point.acceptance)),
        "rule_accuracy": str(point.metrics.rule_accuracy),
        "bayes_accuracy": str(point.metrics.bayes_accuracy),
        "one_seed_build_success": str(point.build_success),
        "build_feasible": point.build_feasible,
        "expected_seed_trials_surrogate": str(point.expected_seed_trials),
        "negative_log2_build_success_bits_surrogate": total_cost,
        "stored_average_bits_surrogate": total_cost / sum(problem.stored_counts),
        "query_average_bits_surrogate": sum(float(p) * negative_log2(a)
                                             for p, a in zip(problem.member_output, point.acceptance)),
    }


def optimum_record(points: tuple[AllocationPoint, ...], problem: AllocationProblem) -> dict | None:
    if not points:
        return None
    return {"bayes_accuracy": str(points[0].metrics.bayes_accuracy), "ties": len(points),
            "allocations": [point_record(point, problem) for point in points]}


def allocation_experiment(name: str, problem: AllocationProblem) -> dict:
    result = search_allocations(problem)
    formula_mismatches = sum(
        point.metrics != likelihood_metrics(MembershipChannel(
            problem.member_output, (point.acceptance,) * problem.repetitions, problem.member_prior))
        for point in result.points
    )
    relaxed = result.zero_support_relaxation
    continuous = (continuous_balanced_relaxation(problem.member_output, problem.repetitions,
                                                acceptance_budget=F(problem.acceptance_budget, 2**problem.width))
                  if problem.member_prior == F(1, 2) else None)
    positive_best = result.unconstrained_optima[0].metrics.bayes_accuracy
    return {
        "name": name,
        "parameters": {
            "width": problem.width,
            "acceptance_budget": problem.acceptance_budget,
            "reject_probability": str(1 - F(problem.acceptance_budget, 2**problem.width)),
            "member_output_probabilities": list(map(str, problem.member_output)),
            "stored_label_counts": list(problem.stored_counts),
            "repetitions": problem.repetitions,
            "member_prior": str(problem.member_prior),
            "minimum_one_seed_build_success": str(problem.minimum_build_success),
        },
        "positive_allocations_checked": len(result.points),
        "expected_positive_search_size": comb(problem.acceptance_budget - 1, len(problem.member_output) - 1),
        "build_feasible_allocations": sum(point.build_feasible for point in result.points),
        "likelihood_oracle_checks": len(result.points),
        "likelihood_oracle_mismatches": formula_mismatches,
        "unconstrained_positive_optimum": optimum_record(result.unconstrained_optima, problem),
        "constrained_optimum": optimum_record(result.feasible_optima, problem),
        "coincidence_rule_optimum": {
            "rule_accuracy": str(result.rule_optima[0].metrics.rule_accuracy),
            "ties": len(result.rule_optima),
            "allocations": [point_record(p, problem) for p in result.rule_optima],
        },
        "maximum_build_success_baseline": {
            "one_seed_build_success": str(result.build_optima[0].build_success),
            "ties": len(result.build_optima),
            "allocations": [point_record(p, problem) for p in result.build_optima],
        },
        "pareto_frontier": [point_record(p, problem) for p in result.pareto],
        "zero_support_relaxation": {
            "bayes_accuracy": str(relaxed.bayes_accuracy),
            "allocations_checked": relaxed.allocations_checked,
            "ties": len(relaxed.counts),
            "allocations": [{"counts": list(k), "missing_labels": [y for y, n in enumerate(k) if n == 0]}
                            for k in relaxed.counts],
            "positive_support_accuracy_cost": str(positive_best - relaxed.bayes_accuracy),
            "build_constraint_applied": False,
            "zero_regions_are_unrealizable_for_full_support_members": True,
        },
        "continuous_balanced_relaxation": (
            {"acceptance_probabilities_approx": list(continuous.acceptance),
             "bayes_accuracy_approx": continuous.bayes_accuracy,
             "finite_positive_minus_continuous_accuracy_approx": float(positive_best) - continuous.bayes_accuracy,
             "build_and_positive_support_constraints_applied": False}
            if continuous else None
        ),
    }


def channel_record(channel: MembershipChannel) -> dict:
    metrics = formula_metrics(channel)
    return {
        "member_output_probabilities": list(map(str, channel.member_output)),
        "nonmember_valid_label_probabilities": [list(map(str, row)) for row in channel.nonmember_outputs],
        "member_prior": str(channel.member_prior),
        "rule_accuracy": str(metrics.rule_accuracy),
        "bayes_accuracy": str(metrics.bayes_accuracy),
        "uniform_raw_output_support_gaps": list(channel.uniform_raw_output_support_gaps),
        "joint_likelihoods": [
            {"observation": list(row.observation), "member_joint": str(row.member_joint),
             "nonmember_joint": str(row.nonmember_joint),
             "posterior_member": None if row.posterior_member is None else str(row.posterior_member)}
            for row in joint_likelihoods(channel)
        ],
    }


def nonuniform_raw_output_counterexample() -> dict:
    """Execute exact total maps whose nonmember output source misses a label.

    Uniform nonmember input keys produce a deterministic raw output. Both
    decoder classes remain nonempty, and stored members decode exactly.
    """
    public_maps = ((0, 1, 0, 0),) * 2
    decoder = (0, 1)
    stored = {0: 0, 1: 1}
    member_keys = tuple(stored)
    nonmember_keys = tuple(key for key in range(len(public_maps[0])) if key not in stored)
    labels = range(len(decoder))
    member_mass = F(1, len(member_keys))
    nonmember_mass = F(1, len(nonmember_keys))
    member_output = tuple(sum((member_mass for label in stored.values() if label == y), F(0))
                          for y in labels)
    nonmember_outputs = tuple(
        tuple(sum((nonmember_mass for key in nonmember_keys if decoder[mapping[key]] == y), F(0))
              for y in labels)
        for mapping in public_maps
    )
    actual_joint: dict[Observation, Fraction] = {}
    for key in nonmember_keys:
        observation = tuple(decoder[mapping[key]] for mapping in public_maps)
        actual_joint[observation] = actual_joint.get(observation, F(0)) + nonmember_mass
    product_joint = {}
    for observation in product(labels, repeat=len(public_maps)):
        mass = prod((row[y] for row, y in zip(nonmember_outputs, observation)), start=F(1))
        if mass:
            product_joint[observation] = mass
    classes = tuple(tuple(token for token, label in enumerate(decoder) if label == y) for y in labels)
    channel = MembershipChannel(member_output, nonmember_outputs)
    return {
        "public_maps": [list(mapping) for mapping in public_maps],
        "public_decoder": list(decoder),
        "decoder_classes": [list(tokens) for tokens in classes],
        "stored_member_outputs": [{"key": key, "label": label} for key, label in stored.items()],
        "member_input_law": [{"key": key, "mass": str(member_mass)} for key in member_keys],
        "nonmember_input_law": [{"key": key, "mass": str(nonmember_mass)} for key in nonmember_keys],
        "member_correctness_per_instance": [
            str(sum((member_mass for key in member_keys if decoder[mapping[key]] == stored[key]), F(0)))
            for mapping in public_maps
        ],
        "nonmember_tuple_law": [{"observation": list(observation), "mass": str(mass)}
                                for observation, mass in sorted(actual_joint.items())],
        "conditional_nonmember_independence": actual_joint == product_joint,
        "uniform_raw_output_decoded_probabilities": [str(F(len(tokens), len(decoder))) for tokens in classes],
        "channel": channel_record(channel),
    }


def witness_record(worlds: tuple[PrivateDecoderWorld, PrivateDecoderWorld]) -> dict:
    first, second = worlds
    latent_tv = total_variation(first.latent_joint_law(), second.latent_joint_law())
    return {
        "public_artifacts_identical": first.public_maps == second.public_maps,
        "raw_observation_laws_identical": first.raw_observation_law() == second.raw_observation_law(),
        "latent_tv": str(latent_tv),
        "labeled_joint_minimax_expected_tv_floor": str(latent_tv / 2),
        "worlds": [{
            "public_maps": [list(mapping) for mapping in world.public_maps],
            "input_token_probabilities": list(map(str, world.input_probabilities)),
            "public_raw_law": [{"tokens": list(tokens), "mass": str(mass)}
                               for tokens, mass in sorted(world.raw_observation_law().items())],
            "trusted_private_decoders": [list(decoder) for decoder in world.private_decoders],
            "latent_joint": [{"labels": list(labels), "mass": str(mass)}
                             for labels, mass in sorted(world.latent_joint_law().items())],
            "latent_mutual_information_bits": mutual_information_bits(world.latent_joint_law()),
        } for world in worlds],
    }


def run_study() -> dict:
    experiments = (
        ("binary_uniform_width8", AllocationProblem(8, 256, (F(1, 2),) * 2, (1, 1),
                                                    minimum_build_success=F(6, 25))),
        ("binary_skew_query", AllocationProblem(5, 32, (F(99, 100), F(1, 100)), (1, 1),
                                                minimum_build_success=F(1, 10))),
        ("binary_skew_query_reversed_training", AllocationProblem(5, 32, (F(99, 100), F(1, 100)), (1, 9),
                                                                  minimum_build_success=F(1, 1000))),
        ("ternary_uniform_width4", AllocationProblem(4, 16, (F(1, 3),) * 3, (1, 1, 1),
                                                     minimum_build_success=F(1, 40))),
        ("ternary_reject_asymmetric_prior", AllocationProblem(4, 12, (F(1, 2), F(1, 3), F(1, 6)), (1, 2, 3),
                                                             repetitions=3, member_prior=F(2, 5),
                                                             minimum_build_success=F(1, 10000))),
    )
    return {
        "schema_version": 2,
        "study": "finite_observer_aware_acceptance_design",
        "assumptions": [
            "Membership is a binary source variable with explicitly specified prior.",
            "Members decode correctly to one repeated label, whose query law is specified independently of training counts.",
            "For nonmembers, each instance is an independent accepted-label/reject draw; repeats are independent instances, not reuse of one fixed map.",
            "Finite allocations are arbitrary disjoint width-n regions, not necessarily single-prefix codecs.",
            "The finite allocation model additionally assumes nonmember raw outputs are uniform on the entire width-n decoder range; generic membership channels do not require that law.",
            "Positive acceptance is required for every member label in each finite allocation.",
            "One-seed build success is a product under independent uniform candidate outputs for stored keys; repeated seed trials are assumed independent.",
            "Build feasibility uses exact rational comparisons. Logarithms and continuous roots are descriptive surrogates only.",
            "No implementation storage, construction timings, or cryptographic security are measured.",
        ],
        "membership_channel": {
            "observer": "public_decoded_tuple",
            "additional_public_information_may_increase_bayes_accuracy": True,
            "closed_form_accuracy": "1 - sum_y min(pi*p_y, (1-pi)*product_i alpha_i(y))",
            "coincidence_rule_accuracy": "1 - (1-pi)*sum_y product_i alpha_i(y)",
            "counterexample": channel_record(MembershipChannel(
                (F(99, 100), F(1, 100)), ((F(1, 1024), F(1023, 1024)),) * 2)),
            "reject_and_asymmetric_example": channel_record(MembershipChannel(
                (F(1, 3), F(2, 3)), ((F(1, 4), F(1, 2)), (F(1, 2), F(1, 8))), F(2, 5))),
            "nonuniform_raw_output_counterexample": nonuniform_raw_output_counterexample(),
        },
        "independent_oracle_checks": verify_formula_grid(),
        "allocation_experiments": [allocation_experiment(name, problem) for name, problem in experiments],
        "identifiability": {
            "observer": "public_maps_and_raw_tokens_private_decoders",
            "scope": "Abstract finite maps with private latent functions; the private decoders and resulting latent functions may differ between worlds.",
            "canonical_labels": witness_record(canonical_label_witness()),
            "private_partitions": witness_record(private_partition_witness()),
        },
        "interpretation": [
            "Bayes inference from a finite likelihood table is elementary; generic channel synthesis and separable allocation are existing optimization frameworks.",
            "The balanced unconstrained continuous solution is a standard majorization argument, not a new theorem.",
            "Exhaustive constrained optima and Pareto frontiers are exact only for the declared finite grids.",
            "The identifiability witnesses have a different observer and do not refute identifiable decoder families or public fixed latent functions.",
            "Priority and scalable constrained algorithms remain unresolved; no novelty certificate follows from this pilot.",
        ],
    }


def main() -> None:
    print(json.dumps(run_study(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
