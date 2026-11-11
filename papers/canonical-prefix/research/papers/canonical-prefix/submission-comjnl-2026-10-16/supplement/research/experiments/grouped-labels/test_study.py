"""Study integration tests exercise exact reports and actual JSON output."""
import importlib.util
import json
from pathlib import Path
import sys

import pytest


def api():
    path = Path(__file__).with_name('run_study.py')
    assert path.is_file(), 'the bounded grouped study runner is missing'
    name = 'research_grouped_labels_study'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def small_config(a):
    return a.StudyConfig(sparse_widths=(1,), graph_vertices=3, quadratic_ms=(0, 1), witness_m=0,
                         check_quadratic_rank_three=False)


def test_small_study_runs_real_oracles_and_derives_counts():
    """Catches skipped families, incorrect counting, and lost rank-zero laws."""
    a = api()
    result = a.run_study(small_config(a))
    report = a.json_value(result.summary)
    assert report['sparse']['instances'] == 2
    assert report['sparse']['space_target_checks'] == 4
    assert report['sparse']['prefix_checks'] == 4
    assert report['sparse']['refinements_checked'] == 1
    assert report['graphs']['instances'] == 8
    assert report['graphs']['subspaces'] == 16
    assert report['graphs']['space_checks'] == 128
    assert report['graphs']['feasible_instances'] == 8
    assert report['quadratic']['subspaces_checked'] == 6
    assert report['quadratic']['witnesses_checked'] == 1
    assert result.summary.mismatches == 0


def test_every_quadratic_rank_three_refinement_is_rejected():
    """Catches omitting zero-absent supports or accepting an affine support."""
    a = api()
    results = a.quadratic_rank_three_refinements()
    assert len(results) == 5040
    assert sum(0 not in record.support for record in results) == 2520
    assert all(not record.accepted for record in results)
    assert all(record.obstruction is not None for record in results)


def test_cli_writes_deterministic_raw_data_and_exact_rationals(tmp_path):
    """Catches a report-only runner, lossy floats, or nondeterministic output."""
    a = api()
    config = tmp_path / 'config.json'
    config.write_text(json.dumps(a.json_value(small_config(a))))
    output = tmp_path / 'out'
    a.main(['--config', str(config), '--output-dir', str(output)])
    first = {path.name: path.read_bytes() for path in output.glob('*.json')}
    a.main(['--config', str(config), '--output-dir', str(output)])
    assert first == {path.name: path.read_bytes() for path in output.glob('*.json')}
    assert set(first) == {'results.json', 'raw-results.json'}
    raw = json.loads(first['raw-results.json'])
    assert raw['sparse'][0]['sources'][0]['probability'] == {'numerator': 0, 'denominator': 1}
    assert raw['sparse'][0]['sources'][0]['basis'] == []
    assert len(raw['graphs']['records']) == 8


@pytest.mark.parametrize('changes', [
    {'sparse_widths': [4]}, {'sparse_widths': [True]}, {'sparse_widths': [1, 1]},
    {'sparse_widths': '1'}, {'graph_vertices': 6}, {'graph_vertices': 2},
    {'quadratic_ms': [3]}, {'quadratic_ms': [0.0]}, {'witness_m': 4},
    {'check_quadratic_rank_three': 1}, {'schema_version': 2}, {'unknown_field': 1},
])
def test_study_rejects_out_of_scope_or_malformed_configuration(changes):
    """Catches accidentally expanding the predeclared finite domain."""
    a = api()
    payload = a.json_value(small_config(a))
    payload.update(changes)
    with pytest.raises((TypeError, ValueError)):
        a.read_config(payload)


def test_nonobject_configuration_is_rejected():
    a = api()
    with pytest.raises(TypeError):
        a.read_config([])
