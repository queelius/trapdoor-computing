"""Hand-derived field, correlation, and exact-channel regression targets."""
from collections import Counter
from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import pytest


def study_api():
    path = Path(__file__).with_name('run.py')
    assert path.is_file(), 'the finite history experiment is not implemented'
    name = 'research_history_refresh'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def test_polynomial_field_arithmetic_matches_hand_computed_alpha_cycle():
    study = study_api()
    # Integer arithmetic modulo four would fail this cycle and a+a=0.
    assert tuple(study.gf4_multiply(2, x) for x in range(4)) == (0, 2, 3, 1)
    assert study.gf4_multiply(3, 3) == 2
    assert study.gf4_add(2, 2) == 0
    assert study.gf4_add(2, 1) == 3


@pytest.mark.parametrize('regime_name,count,key_pairs', [
    ('SHARED', 64, 4), ('INDEPENDENT', 256, 16),
])
def test_enumeration_preserves_the_declared_hidden_key_correlations(regime_name, count, key_pairs):
    study = study_api()
    regime = study.KeyRegime[regime_name]
    cases = study.enumerate_histories(regime)
    assert len(cases) == count
    assert sum(case.mass for case in cases) == 1
    assert {case.mass for case in cases} == {F(1, count)}
    assert len({case.keys for case in cases}) == key_pairs
    assert Counter(case.secret for case in cases) == {x: count // 4 for x in range(4)}
    assert {tuple(epoch.randomizer for epoch in case.history) for case in cases} == {
        (0, 0), (0, 1), (1, 0), (1, 1),
    }
    if regime is study.KeyRegime.SHARED:
        assert all(left == right for left, right in (case.keys for case in cases))
        # C0+C1=(a+1)X, and a is the inverse of a+1.
        for case in cases:
            c0, c1 = (epoch.ciphertext for epoch in case.history)
            assert study.gf4_multiply(2, c0 ^ c1) == case.secret
    else:
        assert sum(case.mass for case in cases if case.keys[0] == case.keys[1]) == F(1, 4)


@pytest.mark.parametrize('regime_name,joint_guess,joint_information', [
    ('SHARED', F(1), 2), ('INDEPENDENT', F(1, 4), 0),
])
def test_epoch_marginals_are_secret_independent_but_shared_key_history_recovers_x(
    regime_name, joint_guess, joint_information,
):
    study = study_api()
    result = study.analyze_history(study.KeyRegime[regime_name])
    for scope, channel in result.channels.items():
        assert channel.prior_guessing == F(1, 4)
        if scope is study.HistoryScope.JOINT:
            assert channel.posterior_guessing == joint_guess
            assert channel.mutual_information_bits == pytest.approx(joint_information)
        else:
            assert channel.posterior_guessing == F(1, 4)
            assert channel.mutual_information_bits == pytest.approx(0)
            assert len(channel.joint) == 32
            assert set(channel.joint.values()) == {F(1, 32)}
    joint = result.channels[study.HistoryScope.JOINT]
    zero_history = (study.EpochView(0, 0), study.EpochView(0, 0))
    posterior = study.posterior(joint, zero_history)
    assert posterior == ({0: F(1)} if regime_name == 'SHARED' else dict.fromkeys(range(4), F(1, 4)))


def test_report_retains_exact_laws_and_matches_cli_without_nondeterministic_data():
    study = study_api()
    report = study.run_study()
    assert [item['cases'] for item in report['experiments']] == [64, 256]
    for item in report['experiments']:
        for channel in item['channels']:
            records = channel['joint_records']
            assert sum(F(row['mass']) for row in records) == 1
            by_view = {}
            for row in records:
                view = tuple((epoch['ciphertext'], epoch['randomizer']) for epoch in row['observation'])
                by_view.setdefault(view, {})[row['secret']] = F(row['posterior'])
            assert all(sum(distribution.values()) == 1 for distribution in by_view.values())
    result = subprocess.run([sys.executable, str(Path(__file__).with_name('run.py'))],
                            cwd=Path(__file__).parents[3], text=True, capture_output=True, check=True)
    assert result.stderr == ''
    assert json.loads(result.stdout) == report
    assert study.run_study() == report
