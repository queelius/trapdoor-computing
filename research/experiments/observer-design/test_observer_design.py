"""Independent finite likelihood checks, feasibility, and observer boundaries."""
from fractions import Fraction as F
import importlib.util
from itertools import product
import json
from math import comb, sqrt
from pathlib import Path
import subprocess
import sys

import pytest


def study_api():
    path = Path(__file__).with_name("run.py")
    assert path.is_file(), "the observer-aware acceptance study is not implemented"
    name = "research_observer_design"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def test_full_channel_preserves_prior_mass_and_independent_reject_events():
    # Catches dropping reject rows, multiplying the wrong instance marginals,
    # and counting a member's label independently across repetitions.
    study = study_api()
    channel = study.MembershipChannel(
        (F(1, 3), F(2, 3)),
        ((F(1, 4), F(1, 2)), (F(1, 2), F(1, 8))),
        F(2, 5),
    )
    rows = {row.observation: row for row in study.joint_likelihoods(channel)}
    assert len(rows) == 9
    assert sum(row.member_joint for row in rows.values()) == F(2, 5)
    assert sum(row.nonmember_joint for row in rows.values()) == F(3, 5)
    assert rows[0, 0].member_joint == F(2, 15)
    assert rows[1, 1].member_joint == F(4, 15)
    assert rows[0, 1].member_joint == 0
    assert rows[0, 1].nonmember_joint == F(3, 160)
    assert rows[None, None].nonmember_joint == F(9, 160)
    assert rows[None, 0].nonmember_joint == F(3, 40)
    assert study.formula_metrics(channel) == study.likelihood_metrics(channel)


def test_finite_counterexample_distinguishes_coincidence_and_bayes_accuracy():
    study = study_api()
    channel = study.MembershipChannel(
        (F(99, 100), F(1, 100)), ((F(1, 1024), F(1023, 1024)),) * 2,
    )
    metrics = study.formula_metrics(channel)
    assert metrics.rule_accuracy == F(525311, 1048576)
    assert metrics.bayes_accuracy == F(52166631, 52428800)
    assert metrics.rule_accuracy < F(51, 100)
    assert metrics.bayes_accuracy > F(99, 100)
    rows = {row.observation: row for row in study.joint_likelihoods(channel)}
    assert rows[0, 0].member_joint > rows[0, 0].nonmember_joint
    assert rows[1, 1].member_joint < rows[1, 1].nonmember_joint
    assert study.likelihood_metrics(channel) == metrics


@pytest.mark.parametrize("prior,rule,bayes", [
    (F(0), F(1, 2), F(1)),
    (F(1, 10), F(11, 20), F(9, 10)),
    (F(1, 2), F(3, 4), F(3, 4)),
    (F(9, 10), F(19, 20), F(19, 20)),
    (F(1), F(1), F(1)),
])
def test_asymmetric_membership_prior_is_used_in_the_decision(prior, rule, bayes):
    study = study_api()
    channel = study.MembershipChannel((F(1, 2),) * 2, ((F(1, 2),) * 2,) * 2, prior)
    metrics = study.formula_metrics(channel)
    assert metrics.rule_accuracy == rule
    assert metrics.bayes_accuracy == bayes
    assert study.likelihood_metrics(channel) == metrics


def test_zero_mass_rows_are_retained_without_a_spurious_posterior():
    study = study_api()
    channel = study.MembershipChannel((F(1), F(0)), ((F(1), F(0)),) * 3)
    rows = {row.observation: row for row in study.joint_likelihoods(channel)}
    assert len(rows) == 27
    assert rows[0, 0, 0].posterior_member == F(1, 2)
    assert rows[1, 1, 1].posterior_member is None
    assert rows[None, 0, 1].posterior_member is None
    assert study.likelihood_metrics(channel).bayes_accuracy == F(1, 2)


def test_zero_nonmember_mass_only_conflicts_with_uniform_raw_output_model():
    study = study_api()
    channel = study.MembershipChannel((F(1, 2), F(1, 2)), ((F(1), F(0)),) * 2)
    assert channel.uniform_raw_output_support_gaps == (1,)
    assert study.formula_metrics(channel).bayes_accuracy == F(3, 4)
    assert study.likelihood_metrics(channel) == study.formula_metrics(channel)


def test_exact_map_has_represented_label_with_zero_nonmember_output_mass():
    # Catches interpreting a source probability as a decoder-class cardinality.
    # Uniform nonmember INPUT keys need not produce uniform raw OUTPUT tokens.
    study = study_api()
    witness = study.nonuniform_raw_output_counterexample()
    assert witness["public_maps"] == [[0, 1, 0, 0], [0, 1, 0, 0]]
    assert witness["public_decoder"] == [0, 1]
    assert witness["decoder_classes"] == [[0], [1]]
    assert witness["stored_member_outputs"] == [{"key": 0, "label": 0}, {"key": 1, "label": 1}]
    assert witness["nonmember_input_law"] == [{"key": 2, "mass": "1/2"}, {"key": 3, "mass": "1/2"}]
    assert witness["member_correctness_per_instance"] == ["1", "1"]
    assert witness["nonmember_tuple_law"] == [{"observation": [0, 0], "mass": "1"}]
    assert witness["conditional_nonmember_independence"] is True
    assert witness["uniform_raw_output_decoded_probabilities"] == ["1/2", "1/2"]
    channel = witness["channel"]
    assert channel["member_output_probabilities"] == ["1/2", "1/2"]
    assert channel["nonmember_valid_label_probabilities"] == [["1", "0"], ["1", "0"]]
    assert channel["uniform_raw_output_support_gaps"] == [1]
    assert channel["rule_accuracy"] == "1/2"
    assert channel["bayes_accuracy"] == "3/4"


@pytest.mark.parametrize("member,nonmember,prior", [
    ((), ((F(1),),), F(1, 2)),
    ((F(1, 3), F(1, 3)), ((F(1, 2), F(1, 2)),), F(1, 2)),
    ((F(-1), F(2)), ((F(1, 2), F(1, 2)),), F(1, 2)),
    ((F(1),), (), F(1, 2)),
    ((F(1),), ((F(1, 2), F(1, 2)),), F(1, 2)),
    ((F(1),), ((F(2),),), F(1, 2)),
    ((F(1),), ((F(-1),),), F(1, 2)),
    ((F(1),), ((F(1),),), F(-1, 2)),
    ((F(1),), ((F(1),),), F(3, 2)),
    ((0.5, 0.5), ((F(1, 2), F(1, 2)),), F(1, 2)),
    ((F(1),), ((True,),), F(1, 2)),
    ((F(1),), ((F(1),),), 0.5),
])
def test_channel_rejects_invalid_or_inexact_parameters(member, nonmember, prior):
    with pytest.raises((ValueError, TypeError)):
        study_api().MembershipChannel(member, nonmember, prior)


def test_formula_matches_direct_likelihood_decisions_over_small_rational_grid():
    # This oracle constructs conditional source events itself. It never calls
    # the production likelihood table or closed-form coincidence helper.
    study = study_api()
    marginals = [(F(a, 3), F(b, 3)) for a in range(4) for b in range(4 - a)]
    for p0, prior, alpha1, alpha2 in product(range(4), (F(0), F(1, 4), F(1, 2), F(1)), marginals, marginals):
        p = (F(p0, 3), 1 - F(p0, 3))
        channel = study.MembershipChannel(p, (alpha1, alpha2), prior)
        nonmember1 = (*alpha1, 1 - sum(alpha1))
        nonmember2 = (*alpha2, 1 - sum(alpha2))
        accuracy = F(0)
        for a, b in product(range(3), repeat=2):
            member = prior * p[a] if a == b and a < 2 else F(0)
            nonmember = (1 - prior) * nonmember1[a] * nonmember2[b]
            accuracy += max(member, nonmember)
        assert study.formula_metrics(channel).bayes_accuracy == accuracy
        assert study.likelihood_metrics(channel).bayes_accuracy == accuracy


def test_unknown_canonical_labels_preserve_public_law_with_tv_three_fifths():
    study = study_api()
    first, second = study.canonical_label_witness()
    assert first.public_maps == second.public_maps
    assert first.raw_observation_law() == second.raw_observation_law()
    assert first.latent_joint_law() == {
        (0, 0): F(2, 5), (0, 1): F(1, 10), (1, 0): F(1, 10), (1, 1): F(2, 5),
    }
    assert second.latent_joint_law() == {
        (0, 0): F(1, 10), (0, 1): F(2, 5), (1, 0): F(2, 5), (1, 1): F(1, 10),
    }
    assert study.total_variation(first.latent_joint_law(), second.latent_joint_law()) == F(3, 5)


def test_unknown_partitions_preserve_raw_transcripts_but_change_latent_dependence():
    study = study_api()
    first, second = study.private_partition_witness()
    assert first.public_maps == second.public_maps == ((0, 1, 2, 3),) * 2
    assert first.raw_observation_law() == second.raw_observation_law() == {
        (0, 0, 0): F(1, 4), (1, 1, 1): F(1, 4), (2, 2, 2): F(1, 4), (3, 3, 3): F(1, 4),
    }
    assert first.latent_joint_law() == {(0, 0): F(1, 2), (1, 1): F(1, 2)}
    assert second.latent_joint_law() == dict.fromkeys(product(range(2), repeat=2), F(1, 4))
    assert study.total_variation(first.latent_joint_law(), second.latent_joint_law()) == F(1, 2)
    assert study.mutual_information_bits(first.latent_joint_law()) == 1
    assert study.mutual_information_bits(second.latent_joint_law()) == 0


@pytest.mark.parametrize("probabilities,maps,decoders", [
    ((F(1, 2),), ((0,), (0,)), ((0,), (0,))),
    ((F(1),), (), ()),
    ((F(1),), ((0,),), ((0,),)),
    ((F(1),), ((0, 1), (0,)), ((0, 1), (0,))),
    ((F(1),), ((1,), (0,)), ((0,), (0,))),
    ((F(1),), ((0,), (0,)), ((-1,), (0,))),
])
def test_private_world_rejects_incoherent_artifacts(probabilities, maps, decoders):
    with pytest.raises((ValueError, TypeError)):
        study_api().PrivateDecoderWorld(probabilities, maps, decoders)


def test_integer_compositions_are_complete_positive_and_have_no_duplicates():
    study = study_api()
    assert tuple(study.integer_compositions(5, 3)) == (
        (1, 1, 3), (1, 2, 2), (1, 3, 1), (2, 1, 2), (2, 2, 1), (3, 1, 1),
    )
    assert tuple(study.integer_compositions(2, 3)) == ()
    assert tuple(study.integer_compositions(3, 1)) == ((3,),)
    assert tuple(study.integer_compositions(0, 3, minimum=0)) == ((0, 0, 0),)
    for total, parts in product(range(3, 9), range(1, 4)):
        values = tuple(study.integer_compositions(total, parts))
        assert len(values) == len(set(values)) == comb(total - 1, parts - 1)
        assert all(sum(value) == total and min(value) > 0 for value in values)


@pytest.mark.parametrize("total,parts,minimum", [(3, 0, 1), (-1, 2, 1), (3, 2, -1), (3.0, 2, 1), (3, True, 1)])
def test_compositions_reject_invalid_integer_parameters(total, parts, minimum):
    with pytest.raises((ValueError, TypeError)):
        tuple(study_api().integer_compositions(total, parts, minimum=minimum))


def test_build_success_uses_stored_counts_separately_from_query_frequency():
    study = study_api()
    first = study.AllocationProblem(2, 4, (F(1, 4), F(3, 4)), (1, 3))
    second = study.AllocationProblem(2, 4, (F(1, 4), F(3, 4)), (3, 1))
    third = study.AllocationProblem(2, 4, (F(3, 4), F(1, 4)), (1, 3))
    a, b, c = (study.evaluate_allocation(problem, (1, 3)) for problem in (first, second, third))
    assert a.build_success == c.build_success == F(27, 256)
    assert b.build_success == F(3, 256)
    assert a.metrics == b.metrics
    assert a.metrics.bayes_accuracy == F(11, 16)
    assert c.metrics.bayes_accuracy == F(27, 32)
    assert a.expected_seed_trials == F(256, 27)


def test_exact_build_feasibility_distinguishes_equality_from_tiny_rational_gap():
    study = study_api()
    base = dict(width=2, acceptance_budget=4, member_output=(F(1, 2),) * 2, stored_counts=(1, 1))
    equality = study.AllocationProblem(**base, minimum_build_success=F(3, 16))
    above = study.AllocationProblem(**base, minimum_build_success=F(3, 16) + F(1, 10**30))
    assert study.evaluate_allocation(equality, (1, 3)).build_feasible
    assert not study.evaluate_allocation(above, (1, 3)).build_feasible
    assert study.evaluate_allocation(above, (2, 2)).build_feasible


def test_known_binary_width_eight_optimum_and_constrained_boundary():
    study = study_api()
    problem = study.AllocationProblem(8, 256, (F(1, 2),) * 2, (1, 1), minimum_build_success=F(6, 25))
    result = study.search_allocations(problem)
    assert len(result.points) == 255
    assert [point.counts for point in result.unconstrained_optima] == [(75, 181), (181, 75)]
    assert {point.metrics.bayes_accuracy for point in result.unconstrained_optima} == {F(46343, 65536)}
    assert [point.counts for point in result.feasible_optima] == [(103, 153), (153, 103)]
    assert {point.metrics.bayes_accuracy for point in result.feasible_optima} == {F(48527, 65536)}
    assert len([point for point in result.points if point.build_feasible]) == 51
    assert [point.counts for point in result.rule_optima] == [(1, 255), (255, 1)]
    assert [point.counts for point in result.build_optima] == [(128, 128)]


def test_pareto_frontier_keeps_symmetric_ties_and_drops_dominated_allocations():
    study = study_api()
    problem = study.AllocationProblem(3, 8, (F(1, 2),) * 2, (1, 1))
    result = study.search_allocations(problem)
    expected = [(2, 6), (6, 2), (3, 5), (5, 3), (4, 4)]
    assert [point.counts for point in result.pareto] == expected
    assert study.pareto_frontier(tuple(reversed(result.points))) == result.pareto
    assert study.pareto_frontier(()) == ()
    # Independent pairwise definition, not the production frontier sweep.
    for point in result.points:
        dominated = any(other.metrics.bayes_accuracy <= point.metrics.bayes_accuracy
                        and other.build_success >= point.build_success
                        and (other.metrics.bayes_accuracy < point.metrics.bayes_accuracy
                             or other.build_success > point.build_success)
                        for other in result.points)
        assert (point in result.pareto) is not dominated


def test_positive_support_cost_is_measured_against_an_explicitly_unrealizable_relaxation():
    study = study_api()
    problem = study.AllocationProblem(4, 16, (F(1, 3),) * 3, (1, 1, 1))
    result = study.search_allocations(problem)
    assert len(result.points) == 105
    assert len(result.unconstrained_optima) == 6
    assert {tuple(sorted(point.counts)) for point in result.unconstrained_optima} == {(1, 6, 9)}
    assert result.unconstrained_optima[0].metrics.bayes_accuracy == F(197, 256)
    assert result.zero_support_relaxation.bayes_accuracy == F(191, 256)
    assert {tuple(sorted(k)) for k in result.zero_support_relaxation.counts} == {(0, 7, 9)}
    assert result.unconstrained_optima[0].metrics.bayes_accuracy - result.zero_support_relaxation.bayes_accuracy == F(3, 128)
    for point in result.points:
        assert study.likelihood_metrics(study.MembershipChannel(problem.member_output, (point.acceptance,) * 2)) == point.metrics


def test_infeasible_build_floor_is_reported_without_inventing_an_optimizer():
    study = study_api()
    problem = study.AllocationProblem(2, 4, (F(1, 2),) * 2, (1, 1), minimum_build_success=F(1))
    result = study.search_allocations(problem)
    assert result.feasible_optima == ()
    assert len(result.unconstrained_optima) == 2


def test_one_label_boundary_and_member_labels_require_training_support():
    study = study_api()
    singleton = study.AllocationProblem(0, 1, (F(1),), (1,))
    point, = study.search_allocations(singleton).feasible_optima
    assert point.counts == (1,)
    assert point.build_success == 1
    assert point.metrics.bayes_accuracy == F(1, 2)
    # A positive member-query probability cannot come from a label absent
    # among the stored keys, even when an acceptance region is nonempty.
    with pytest.raises(ValueError):
        study.AllocationProblem(2, 4, (F(1, 2),) * 2, (0, 2))


def test_infeasible_report_preserves_none_instead_of_an_empty_minimum():
    study = study_api()
    problem = study.AllocationProblem(2, 4, (F(1, 2),) * 2, (1, 1), minimum_build_success=F(1))
    report = study.allocation_experiment("infeasible", problem)
    assert report["build_feasible_allocations"] == 0
    assert report["constrained_optimum"] is None
    assert report["unconstrained_positive_optimum"]["bayes_accuracy"] == "23/32"


def test_zero_probability_inputs_do_not_create_latent_or_raw_mass():
    study = study_api()
    world = study.PrivateDecoderWorld((F(1), F(0)), ((0, 1), (0, 1)), ((0, 1), (0, 1)))
    assert world.raw_observation_law() == {(0, 0, 0): F(1)}
    assert world.latent_joint_law() == {(0, 0): F(1)}
    assert study.mutual_information_bits({(0, 0): F(1), (1, 1): F(0)}) == 0


@pytest.mark.parametrize("changes", [
    {"width": -1}, {"width": 2.0}, {"acceptance_budget": 1}, {"acceptance_budget": 5},
    {"member_output": (F(1), F(0))}, {"stored_counts": (1,)},
    {"stored_counts": (0, 0)}, {"stored_counts": (-1, 2)}, {"stored_counts": (1, True)},
    {"repetitions": 0}, {"repetitions": 1.5}, {"member_prior": F(4, 3)},
    {"minimum_build_success": F(2)}, {"minimum_build_success": 0.25},
])
def test_allocation_problem_rejects_invalid_or_inexact_constraints(changes):
    arguments = dict(width=2, acceptance_budget=4, member_output=(F(1, 2),) * 2, stored_counts=(1, 1))
    arguments.update(changes)
    with pytest.raises((ValueError, TypeError)):
        study_api().AllocationProblem(**arguments)


@pytest.mark.parametrize("counts", [(1,), (1, 2), (0, 4), (-1, 5), (1, 1.5), (True, 3)])
def test_evaluation_rejects_invalid_acceptance_regions(counts):
    study = study_api()
    problem = study.AllocationProblem(2, 4, (F(1, 2),) * 2, (1, 1))
    with pytest.raises((ValueError, TypeError)):
        study.evaluate_allocation(problem, counts)


def test_continuous_balanced_baseline_matches_the_known_majorization_solution():
    study = study_api()
    binary = study.continuous_balanced_relaxation((F(1, 2),) * 2, 2)
    assert binary.acceptance == pytest.approx((1 / sqrt(2), 1 - 1 / sqrt(2)))
    assert binary.bayes_accuracy == pytest.approx(1 / sqrt(2))
    ternary = study.continuous_balanced_relaxation((F(1, 3),) * 3, 2)
    assert ternary.acceptance == pytest.approx((1 / sqrt(3), 1 - 1 / sqrt(3), 0))
    assert ternary.bayes_accuracy < F(191, 256)
    with_reject = study.continuous_balanced_relaxation((F(1, 2),) * 2, 1, acceptance_budget=F(1, 4))
    assert with_reject.acceptance == pytest.approx((0.25, 0))
    assert with_reject.bayes_accuracy == pytest.approx(0.875)
    with pytest.raises(ValueError):
        study.continuous_balanced_relaxation((F(1),), 0)


def test_exhaustive_report_covers_heterogeneous_instances_and_ternary_rejects():
    report = study_api().verify_formula_grid()
    assert report["channels_checked"] == 6124
    assert report["observation_rows_checked"] == 100608
    assert report["formula_mismatches"] == 0
    assert report["normalization_failures"] == 0
    assert report["independent_nonmember_instances"] is True
    assert report["channels_incompatible_with_uniform_raw_output_model"] == 5221


def test_cli_reproduces_exact_results_and_separates_observers():
    study = study_api()
    report = study.run_study()
    assert report["schema_version"] == 2
    assert report["membership_channel"]["nonuniform_raw_output_counterexample"] == study.nonuniform_raw_output_counterexample()
    assert len(report["allocation_experiments"]) >= 4
    binary = next(case for case in report["allocation_experiments"] if case["name"] == "binary_uniform_width8")
    assert binary["positive_allocations_checked"] == 255
    assert binary["constrained_optimum"]["bayes_accuracy"] == "48527/65536"
    assert report["membership_channel"]["observer"] == "public_decoded_tuple"
    assert report["identifiability"]["observer"] == "public_maps_and_raw_tokens_private_decoders"
    assert report["identifiability"]["canonical_labels"]["latent_tv"] == "3/5"
    assert report["identifiability"]["private_partitions"]["latent_tv"] == "1/2"
    for case in report["allocation_experiments"]:
        for point in case["pareto_frontier"]:
            assert all(count > 0 for count in point["counts"])
            assert sum(point["counts"]) == case["parameters"]["acceptance_budget"]
    command = [sys.executable, str(Path(__file__).with_name("run.py"))]
    completed = subprocess.run(command, check=True, capture_output=True, text=True)
    assert completed.stderr == ""
    assert json.loads(completed.stdout) == report
    assert json.loads(Path(__file__).with_name("results.json").read_text()) == report
