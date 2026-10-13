"""Actual artifact-order behavior and independently derived finite laws."""
from fractions import Fraction as F
import importlib.util
import json
from math import log2
from pathlib import Path
import subprocess
import sys

import pytest

from trapdoor_framework import PublicView, analyze_ensemble
from trapdoor_framework.backends.reference import ReferenceArtifact
from trapdoor_framework.training import frame_inputs


def study_api():
    path = Path(__file__).with_name('run.py')
    assert path.is_file(), 'the artifact observation experiment is not implemented'
    name = 'research_artifact_observation'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


@pytest.mark.parametrize('encoding_name,world_count,cases', [
    ('SHARED_FLIPS', 4, 16), ('INDEPENDENT_FLIPS', 8, 32), ('JOINT_PERMUTATION', 48, 192),
])
@pytest.mark.parametrize('order_name', ['TRAINING', 'CANONICAL'])
def test_real_and_programs_match_hand_derived_artifact_and_trace_leakage(
    encoding_name, world_count, cases, order_name,
):
    study = study_api()
    encoding, order = study.Encoding[encoding_name], study.ArtifactOrder[order_name]
    program, worlds = study.build_and_ensemble(encoding, order)
    assert len(worlds) == world_count
    assert len({world.plan.input_spaces for world in worlds}) == 1
    assert len({world.plan.output_spaces for world in worlds}) == 1
    assert all(isinstance(world.plan.steps[0].artifact, ReferenceArtifact) for world in worlds)
    result = analyze_ensemble(program, worlds, secret=study.secret_for(encoding))
    assert result.cases == cases
    assert result.error_probability == F(0)
    assert all(error == 0 for error in result.per_input_error.values())
    assert result.observation.prior_guessing == F(1, 4)
    joint_canonical = encoding_name == 'JOINT_PERMUTATION' and order_name == 'CANONICAL'
    assert result.observation.posterior_guessing == (F(1, 2) if joint_canonical else F(1))
    assert result.observation.mutual_information_bits == pytest.approx(
        -F(1, 4) * log2(F(1, 4)) - F(3, 4) * log2(F(3, 4)) if joint_canonical else 2,
    )
    artifact_only = analyze_ensemble(program, worlds, observer=lambda view: view.public_context,
                                     secret=study.secret_for(encoding)).observation
    assert artifact_only.posterior_guessing == F(1, 4)
    assert artifact_only.mutual_information_bits == pytest.approx(0)


def test_canonicalization_changes_the_stored_artifact_not_only_the_observer():
    study = study_api()
    for order in study.ArtifactOrder:
        _, worlds = study.build_and_ensemble(study.Encoding.SHARED_FLIPS, order)
        reversed_world = next(world for world in worlds if world.input_codebooks[0].encode(0) == b'\x01')
        artifact = reversed_world.plan.steps[0].artifact
        actual = tuple(artifact.rows.items())
        assert reversed_world.public_context.rows == actual
        ordered_inputs = tuple(key for key, _ in actual)
        assert ordered_inputs[0] == frame_inputs(
            (b'\x00', b'\x00') if order is study.ArtifactOrder.CANONICAL else (b'\x01', b'\x01'),
        )
        assert (actual == tuple(sorted(actual))) is (order is study.ArtifactOrder.CANONICAL)
        with pytest.raises(TypeError):
            artifact.rows[ordered_inputs[0]] = b'\x00'
        event = reversed_world.plan.run((b'\x00', b'\x01')).trace[0]
        assert event.response == artifact.rows[frame_inputs(event.inputs)]


def test_canonical_joint_channel_restricts_exact_posteriors_to_and_output_fibers():
    study = study_api()
    result = study.analyze_and(study.Encoding.JOINT_PERMUTATION, study.ArtifactOrder.CANONICAL)
    channel = result.full.observation
    for (_, view), _ in channel.joint.items():
        assert isinstance(view, PublicView)
        row_outputs = [output for _, output in view.public_context.rows]
        multiplicity = row_outputs.count(view.trace[0].response)
        expected = {(1, 1): F(1)} if multiplicity == 1 else {
            (0, 0): F(1, 3), (0, 1): F(1, 3), (1, 0): F(1, 3),
        }
        assert study.posterior(channel, view) == expected


@pytest.mark.parametrize('encoding_name,agreement', [
    ('SHARED_FLIPS', F(1)), ('INDEPENDENT_FLIPS', F(1, 2)), ('JOINT_PERMUTATION', None),
])
def test_ciphertext_equality_diagnostic_is_computed_from_executed_joint_law(encoding_name, agreement):
    study = study_api()
    result = study.analyze_and(study.Encoding[encoding_name], study.ArtifactOrder.CANONICAL)
    assert result.equality_agreement == agreement


def test_direct_symmetry_oracle_obeys_prior_restriction_for_unequal_and_equal_fibers():
    study = study_api()
    skew = (F(1, 10), F(2, 10), F(3, 10), F(4, 10))
    result = study.fiber_channel((0, 0, 0, 1), skew)
    observation = study.TableQuery((0, 0, 0, 1), 0)
    assert study.posterior(result.channel, observation) == {0: F(1, 6), 1: F(1, 3), 2: F(1, 2)}
    assert result.channel.posterior_guessing == F(7, 10)
    observation = study.TableQuery((0, 0, 0, 1), 3)
    assert study.posterior(result.channel, observation) == {3: F(1)}
    equal = study.fiber_channel((0, 0, 1, 1), (F(1, 4),) * 4)
    assert equal.channel.posterior_guessing == F(1, 4)
    assert equal.channel.mutual_information_bits == pytest.approx(0)


def test_exhaustive_symmetry_check_covers_all_small_surjections_and_two_priors():
    report = study_api().check_symmetry()
    assert report['surjections'] == 92
    assert report['experiments'] == 184
    assert report['world_input_cases'] == 159438
    assert report['posterior_rows_checked'] == 16244
    assert report['posterior_law_violations'] == 0
    assert report['metric_law_violations'] == 0


def test_report_and_cli_are_deterministic_and_preserve_exact_joint_masses():
    study = study_api()
    report = study.run_study()
    assert len(report['experiments']) == 6
    for item in report['experiments']:
        assert item['error_probability'] == '0'
        for channel in item['channels']:
            assert sum(F(row['mass']) for row in channel['joint_records']) == 1
            by_view = {}
            for row in channel['joint_records']:
                by_view.setdefault(row['observation'], F(0))
                by_view[row['observation']] += F(row['posterior'])
            assert all(total == 1 for total in by_view.values())
            assert set(by_view) == set(range(len(channel['observations'])))
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('run.py'))],
                            cwd=Path(__file__).parents[3], text=True, capture_output=True, check=True)
    assert result.stderr == ''
    assert json.loads(result.stdout) == report
    assert study.run_study() == report
