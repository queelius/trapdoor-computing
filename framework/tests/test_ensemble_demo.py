"""Hand-derived finite key experiments executed through real identity graphs."""
from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import pytest

from trapdoor_framework import PublicView, analyze_ensemble
from trapdoor_framework.backends.reference import ReferenceArtifact


def demo_api():
    # Missing behavior produces an assertion failure during the initial RED run.
    spec = importlib.util.find_spec('trapdoor_framework.ensemble_demo')
    assert spec is not None, 'reference-backed ensemble demo is not implemented'
    from trapdoor_framework import ensemble_demo
    return ensemble_demo


@pytest.mark.parametrize('groups,reveal,world_count,cases,prior,posterior,information', [
    ((0,), False, 2, 4, F(1, 2), F(1, 2), 0),
    ((0,), True, 2, 4, F(1, 2), F(1), 1),
    ((0, 0), False, 2, 8, F(1, 4), F(1, 2), 1),
    ((0, 1), False, 4, 16, F(1, 4), F(1, 4), 0),
])
def test_four_key_experiments_have_exact_hand_derived_metrics(
    groups, reveal, world_count, cases, prior, posterior, information,
):
    demo = demo_api()
    program, worlds = demo.build_identity_ensemble(groups, reveal_keys=reveal)
    assert len(worlds) == world_count
    assert all(isinstance(step.artifact, ReferenceArtifact)
               for world in worlds for step in world.plan.steps)
    result = analyze_ensemble(program, worlds, observer=demo.ciphertext_inputs)
    assert result.cases == cases
    assert result.error_probability == F(0)
    assert all(error == F(0) for error in result.per_input_error.values())
    assert result.observation.prior_guessing == prior
    assert result.observation.posterior_guessing == posterior
    assert result.observation.mutual_information_bits == pytest.approx(information)
    # The observer deliberately coarsens PublicView and preserves context.
    for world in worlds:
        execution = world.plan.run(tuple(book.encode(0) for book in world.input_codebooks))
        assert demo.ciphertext_inputs(PublicView(world.public_context, execution.trace)) == (
            world.public_context, tuple(event.inputs[0] for event in execution.trace),
        )


def test_reused_key_ciphertext_equality_is_input_equality_in_exact_channel():
    demo = demo_api()
    program, worlds = demo.build_identity_ensemble((0, 0))
    result = analyze_ensemble(program, worlds, observer=demo.ciphertext_inputs)
    assert len(result.observation.joint) == 8
    for (latent, (context, ciphertext)), mass in result.observation.joint.items():
        assert mass == F(1, 8)
        assert context == ()
        assert (ciphertext[0] == ciphertext[1]) == (latent[0] == latent[1])
    assert {ciphertext for _, (_, ciphertext) in result.observation.joint} == {
        (b'\x00', b'\x00'), (b'\x00', b'\x01'),
        (b'\x01', b'\x00'), (b'\x01', b'\x01'),
    }


def test_key_groups_derive_arbitrary_cartesian_combinations():
    demo = demo_api()
    program, worlds = demo.build_identity_ensemble((7, 3, 7), reveal_keys=True)
    assert len(worlds) == 4
    assert {world.public_context for world in worlds} == {(0, 0), (0, 1), (1, 0), (1, 1)}
    for world in worlds:
        assert world.probability == F(1, 4)
        assert len(world.input_law) == 8
        assert set(world.input_law.values()) == {F(1, 8)}
        assert world.input_codebooks[0].words == world.input_codebooks[2].words
        keys = world.public_context
        assert tuple(book.encode(0) for book in world.input_codebooks) == (
            bytes([keys[0]]), bytes([keys[1]]), bytes([keys[0]]),
        )
    assert analyze_ensemble(program, worlds, observer=demo.ciphertext_inputs).cases == 32


def test_empty_key_groups_are_rejected():
    with pytest.raises(ValueError, match='at least one'):
        demo_api().build_identity_ensemble(())


def test_alternative_worlds_share_nominal_ports_and_do_not_reveal_key_labels():
    demo = demo_api()
    program, worlds = demo.build_identity_ensemble((0,))
    assert worlds[0].plan.input_spaces == worlds[1].plan.input_spaces
    assert worlds[0].plan.output_spaces == worlds[1].plan.output_spaces
    default = analyze_ensemble(program, worlds)
    projected = analyze_ensemble(program, worlds, observer=demo.ciphertext_inputs)
    assert default.observation.mutual_information_bits == pytest.approx(0)
    assert projected.observation.mutual_information_bits == pytest.approx(0)
    for _, view in default.observation.joint:
        assert isinstance(view, PublicView)
        assert view.public_context == ()
        assert view.trace[0].output_port.space == worlds[0].plan.output_spaces[0]
    assert all(world.observation.posterior_guessing == F(1)
               and world.observation.mutual_information_bits == pytest.approx(1)
               for world in projected.per_world)


def test_json_report_preserves_exact_laws_and_observer_assumptions():
    report = demo_api().run_demo()
    assert report['observer_scope']['included'] == ['ciphertext input bytes', 'declared public context']
    assert report['observer_scope']['default_view_includes_nominal_port_metadata'] is True
    assert report['observer_scope']['projection_includes_nominal_port_metadata'] is False
    assert set(report['assumptions']) == {
        'input_law', 'key_law', 'encoding', 'execution', 'nominal_spaces',
        'artifact_visibility', 'security_claim',
    }
    assert all(isinstance(value, str) and value for value in report['assumptions'].values())
    experiments = report['experiments']
    assert len(experiments) == 4
    assert [item['worlds'] for item in experiments] == [2, 2, 2, 4]
    assert [item['cases'] for item in experiments] == [4, 4, 8, 16]
    assert [item['prior_guessing'] for item in experiments] == ['1/2', '1/2', '1/4', '1/4']
    assert [item['posterior_guessing'] for item in experiments] == ['1/2', '1', '1/2', '1/4']
    assert [item['mutual_information_bits'] for item in experiments] == pytest.approx([0, 1, 1, 0])
    assert all(item['error_probability'] == '0' for item in experiments)
    for item in experiments:
        assert sum(F(row['mass']) for row in item['joint_observations']) == F(1)
        assert all(F(value) == F(1) for value in item['per_world_posterior_guessing'])
    assert {tuple(row['public_context']) for row in experiments[1]['joint_observations']} == {(0,), (1,)}
    assert experiments[2]['ciphertext_equality_agreement_probability'] == '1'
    assert experiments[3]['ciphertext_equality_agreement_probability'] == '1/2'
    for row in experiments[2]['joint_observations']:
        assert (row['ciphertext_inputs'][0] == row['ciphertext_inputs'][1]) == (
            row['latent_input'][0] == row['latent_input'][1]
        )
    assert json.loads(json.dumps(report)) == report


def test_module_cli_emits_only_valid_json():
    demo_api()
    result = subprocess.run([sys.executable, '-m', 'trapdoor_framework.ensemble_demo'],
                            cwd=Path(__file__).parents[1], capture_output=True, text=True, check=True)
    assert result.stderr == ''
    report = json.loads(result.stdout)
    assert [item['cases'] for item in report['experiments']] == [4, 4, 8, 16]
