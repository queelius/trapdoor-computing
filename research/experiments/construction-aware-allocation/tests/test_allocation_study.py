"""Regression contracts for allocation math, actual laws, and stopping behavior."""
import importlib
from fractions import Fraction as F
from pathlib import Path
import json
import struct
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def study():
    return importlib.import_module('allocation_study')


def test_joint_likelihood_uses_shared_key_not_product_marginals():
    m = study()
    q = (F(1, 2), F(0), F(0), F(1, 2))
    assert m.bayes_accuracy((F(1, 2), F(1, 2)), q) == F(1, 2)
    assert m.bayes_accuracy((F(1, 2), F(1, 2)), (F(1, 4),) * 4) == F(3, 4)
    assert m.likelihood_accuracy((F(1, 2), F(1, 2)), q) == F(1, 2)


def test_allocation_bounds_rounding_repair_and_empty_feasibility():
    m = study()
    assert m.round_positive((F(3, 2), F(3, 2)), 3) == (2, 1)
    assert m.round_positive((F(1, 100), F(299, 100)), 3) == (1, 2)
    assert m.project(5, [3, 7]) == 3
    assert m.project(8, [3, 7]) == 7
    assert m.project(5, []) is None
    import pytest
    with pytest.raises(ValueError):
        m.round_positive((F(1), F(1)), 1)


def test_cap_work_formulas_include_failures_and_conditioning():
    m = study()
    assert m.capped_work(F(0), 3) == {'success_probability': F(0), 'mean_attempts': F(3), 'success_conditioned_attempts': None}
    assert m.capped_work(F(1), 3) == {'success_probability': F(1), 'mean_attempts': F(1), 'success_conditioned_attempts': F(1)}
    d = m.capped_work(F(1, 2), 3)
    assert d['mean_attempts'] == F(7, 4)
    assert d['success_conditioned_attempts'] == F(11, 7)


def test_hash_bank_and_artifact_roundtrip_boundaries():
    m = study()
    assert len(set(m.seed_bank())) == 256
    a = m.Artifact(0, 256, 128, m.seed_bank()[0])
    assert m.Artifact.unpack(a.pack()) == a
    assert len(a.pack()) == 16
    assert m.decode(127, 128, 256) == 0
    assert m.decode(128, 128, 256) == 1
    assert m.decode(200, 128, 200) is None
    import pytest
    for args in ((0, 0, 256), (0, 256, 256), (0, 128, 257)):
        with pytest.raises(ValueError):
            m.decode(*args)
    with pytest.raises(ValueError):
        m.Artifact.unpack(bytes(16))


def test_exact_candidate_reduction_agrees_with_exhaustion():
    m = study()
    for e in (8, 16, 32, 256):
        for p0 in (F(1, 8), F(1, 2), F(3, 4), F(7, 8)):
            for n in ((1, 1), (1, 3), (3, 1)):
                assert m.ideal_candidate_optimum(e, (p0, 1-p0), n, F(1, 16)) == m.ideal_exhaustive_optimum(e, (p0, 1-p0), n, F(1, 16))


def test_native_independent_hash_and_rejection():
    m = study()
    exe = ROOT / 'build' / 'allocation_native'
    assert exe.is_file(), 'native facade not built yet'
    for mode in (0, 1):
        for key in (0, 1, 1024, 5119, 2**64-1):
            seed = m.seed_bank()[17]
            row = json.loads(subprocess.check_output([str(exe), 'probe', str(key), str(seed), str(mode), '200', '73']))
            assert row['raw'] == m.raw_hash(key, seed, mode)
            assert row['decoded'] == m.decode(row['raw'], 73, 200)
            assert bytes.fromhex(row['artifact']) == m.Artifact(mode, 200, 73, seed).pack()


def test_native_builder_success_failure_and_full_attempt_work(tmp_path):
    m = study()
    exe = ROOT / 'build' / 'allocation_native'
    assert exe.is_file(), 'native facade not built yet'
    seeds = m.seed_bank()
    good = next(j for j,s in enumerate(seeds) if m.raw_hash(0,s,0)<128<=m.raw_hash(1,s,0))
    bad = next(j for j,s in enumerate(seeds) if not(m.raw_hash(0,s,0)<128<=m.raw_hash(1,s,0)))
    request = tmp_path/'request.bin'
    request.write_bytes(struct.pack('>BHHHHH', 0,256,128,1,1,2)+bytes([bad]*128)+bytes([bad,good]+[good]*126)+bytes([good]*128)+bytes([good]*128))
    rows = [json.loads(line) for line in subprocess.check_output([str(exe), 'build',str(request)]).splitlines()]
    assert rows[0]['first']['success'] is False
    assert rows[0]['first']['attempts'] == 128
    assert rows[0]['first']['training_calls'] >= 128
    assert rows[0]['second']['attempts'] == 2
    assert rows[0]['joint_counts'] is None
    assert rows[1]['first']['attempts'] == 1
    assert rows[1]['first']['verification_calls'] == 2
    assert sum(rows[1]['joint_counts']) == 4096
    assert rows[1]['shared_counts'][1:3] == [0,0]
    assert rows[1]['first']['artifact_bytes'] == 16


def test_native_zero_success_unsupported_label_control(tmp_path):
    m = study()
    exe = ROOT / 'build' / 'allocation_native'
    assert exe.is_file(), 'native facade not built yet'
    # E=2 k=1: use a fixed bank candidate rejecting a required member.
    bad = next(j for j,s in enumerate(m.seed_bank()) if m.raw_hash(0,s,0)>=2)
    request = tmp_path/'request.bin'
    request.write_bytes(struct.pack('>BHHHHH',0,2,1,1,1,1)+bytes([bad]*256))
    row=json.loads(subprocess.check_output([str(exe),'build',str(request)]))
    assert row['first']['success'] is False and row['second']['success'] is False
    assert row['shared_counts'] is None
    result=subprocess.run([str(exe),'probe','0','0','0','256','256'],capture_output=True)
    assert result.returncode != 0
