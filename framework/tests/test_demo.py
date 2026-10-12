"""Run the documented demo and consume its structured results."""
import importlib
import json
import os
from pathlib import Path
import subprocess
import sys
import pytest


def demo():
    try:
        return importlib.import_module('trapdoor_framework.demo')
    except ModuleNotFoundError:
        pytest.fail('demo API is not implemented')


def helper():
    return Path(os.environ.get('TRAPDOOR_RIBBON_BRIDGE', 'build/native/ribbon_bridge')).resolve()


def test_demo_exercises_actual_backends_and_reports_exact_results():
    pytest.importorskip('phobic', reason='optional PHF integration unavailable')
    result = demo().run_demo(helper())
    assert result['public_only_masking_rejected'] is True
    assert len(result['backends']) == 4
    assert {row['name'] for row in result['backends']} == {'reference', 'phf_token', 'phf_masked', 'ribbon'}
    for row in result['backends']:
        assert row['available'] is True
        assert row['cases'] == 8
        assert row['error_probability'] == '0'
        assert tuple(case['decoded'][0] for case in row['executions']) == (1, 1, 0, 0, 1, 1, 0, 0)
        assert row['recovery_steps'] == ([0, 1] if row['name'] == 'phf_masked' else [])
        if row['name'] == 'ribbon':
            assert len(row['idealized_span_laws']) == 2
            for law in row['idealized_span_laws']:
                assert law['evidence_kind'] == 'model_conditional'
                assert 'uniform' in law['assumption'].lower()
    assert result['identity_channel']['prior_guessing'] == '1/8'
    assert result['identity_channel']['posterior_guessing'] == '1'
    assert result['identity_channel']['mutual_information_bits'] == 3
    assert 'finite ensemble' in result['observation_scope']


def test_demo_explicitly_reports_missing_optional_backends(monkeypatch):
    api = demo()
    monkeypatch.setattr(api.importlib.util, 'find_spec', lambda name: None)
    result = api.run_demo(Path('/missing/native/helper'))
    rows = {row['name']: row for row in result['backends']}
    assert rows['reference']['available'] is True
    for name in ('phf_token', 'phf_masked', 'ribbon'):
        assert rows[name]['available'] is False
        assert rows[name]['reason']
    assert result['public_only_masking_rejected'] is None


def test_module_cli_json_and_configured_native_path():
    pytest.importorskip('phobic', reason='optional PHF integration unavailable')
    demo()
    process = subprocess.run([sys.executable, '-m', 'trapdoor_framework.demo', '--ribbon-helper', str(helper())], capture_output=True, text=True, check=True)
    result = json.loads(process.stdout)
    assert all(row['available'] for row in result['backends'])
    assert process.stderr == ''
