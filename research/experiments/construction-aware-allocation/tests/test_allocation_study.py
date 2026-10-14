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


def test_oracle_saved_matrix_exact_pair_laws_and_scores(tmp_path):
    m = study()
    runner = importlib.import_module('allocation_runner')
    exe = ROOT/'build'/'allocation_native'
    subprocess.run([str(exe),'bank',str(tmp_path),'0','1','1'],check=True)
    rows = runner.analyze_bank(tmp_path,(F(3,4),F(1,4)),(1,1))
    assert len(rows)==255
    raw = runner.read_matrix(tmp_path,2)
    oracle = [json.loads(line) for line in (tmp_path/'allocations.jsonl').read_text().splitlines()]
    row = rows[127]
    native = oracle[127]
    indices = native['successful_indices']
    # Independent direct raw-array pair query enumeration, not bitset aggregation.
    a,b=indices[0],indices[-1]
    counts = [0]*4
    for x in range(4096):
        y0 = int(raw[a][x+2]>=128)
        y1 = int(raw[b][x+2]>=128)
        counts[2*y0+y1]+=1
    pairs = runner.read_pairs(tmp_path,native)
    pair_index = len(indices)-1
    assert pairs[pair_index]==(counts[0],counts[3])
    expected = sum(1-min(F(3,8),F(n00,8192))-min(F(1,8),F(n11,8192)) for n00,n11 in pairs)/len(pairs)
    assert row['native_mean_fixed_accuracy']==m.fraction_record(expected)
    assert runner.verify_bank(tmp_path,(1,1),0)['discrepancies']==0
    assert native['pair_count']==len(indices)**2


def test_selection_feasibility_and_control_transfer(tmp_path):
    runner = importlib.import_module('allocation_runner')
    m = study()
    p=(F(3,4),F(1,4))
    rows=[]
    for k in range(1,256):
        rows.append({'k':k,'B_bank':m.fraction_record(F(1,8) if k in (100,120) else F(0)), 'native_mean_fixed_accuracy':m.fraction_record(F(3,4) if k==100 else F(2,3))})
    chosen=runner.choose_methods(rows,p,(1,1))
    assert chosen['native-exact']['k']==120
    assert all(x['k'] in (100,120) for x in chosen.values())
    assert chosen['uniform']['raw_k']==128
    assert chosen['uniform']['repair_distance']==8
    assert chosen['probability-proportional']['raw_k']==192
    assert chosen['continuous-relaxation']['raw_k']==222
    assert chosen['continuous-relaxation']['repair_distance']==102


def test_logarithmic_interval_exact_threshold_plateau_and_empty():
    m=study()
    for e in (8,16,255,256):
        for n in ((1,1),(1,3),(3,1),(2,2)):
            peak=max(m.ideal_success(k,e,n) for k in range(1,e))
            for floor in (F(0),peak-F(1,10**20),peak,peak+F(1,10**20),F(2)):
                lo,hi,comparisons=m.ideal_interval(e,n,floor)
                feasible=[k for k in range(1,e) if m.ideal_success(k,e,n)>=floor]
                assert (lo,hi)==((min(feasible),max(feasible)) if feasible else (None,None))
                assert comparisons<=2*e.bit_length()+4
                assert len(m.ideal_candidates(e,(F(1,2),F(1,2)),n,floor))<=6


def test_native_preprocessing_charges_exact_training_work(tmp_path):
    runner=importlib.import_module('allocation_runner')
    exe=ROOT/'build'/'allocation_native'
    subprocess.run([str(exe),'bank',str(tmp_path),'1','1','3'],check=True)
    work=json.loads((tmp_path/'native-work.json').read_text())
    validation=runner.verify_bank(tmp_path,(1,3),1)
    assert work['training_cut_predicates']==validation['training_cut_predicates']


def test_native_timing_is_separate_from_scientific_records(tmp_path):
    runner=importlib.import_module('allocation_runner')
    request=tmp_path/'request.bin'
    request.write_bytes(runner.request_bytes(0,128,(1,1),[[[0]*128,[0]*128]]))
    timing=tmp_path/'timings.jsonl'
    exe=ROOT/'build'/'allocation_native'
    result=subprocess.run([str(exe),'build',str(request),str(timing)],capture_output=True)
    assert result.returncode==0, result.stderr
    scientific=json.loads(result.stdout)
    runtime=json.loads(timing.read_text())
    assert scientific['pair_index']==runtime['pair_index']
    assert runtime['first_training_seconds']>=0
    assert not any('seconds' in k for k in scientific['first'])


def test_frozen_study_reproduces_every_scientific_file(tmp_path):
    runner=importlib.import_module('allocation_runner')
    a=tmp_path/'a'; b=tmp_path/'b'
    result=runner.run_study(a)
    repeated=runner.run_study(b)
    assert result==repeated
    assert len(result['scenarios'])==6
    assert len(result['controls'])==15
    assert len(result['banks'])==4
    for file in a.rglob('*'):
        if file.is_file() and file.name!='timings.json' and not file.name.endswith('.timings.jsonl'):
            assert file.read_bytes()==(b/file.relative_to(a)).read_bytes(), file
    assert all(row['discrepancies']==0 for row in result['validation'].values())
    assert all(c['selection']['raw_k'] is not None for s in result['scenarios'] for c in s['comparisons'])
    import pytest
    with pytest.raises(ValueError):
        runner.run_study(a)


def test_invalid_laws_artifacts_modes_and_binary_requests(tmp_path):
    import pytest
    m=study(); runner=importlib.import_module('allocation_runner')
    for call in (lambda:m.raw_hash(0,0,2),lambda:m.Artifact(2,256,128,0).pack(),
                 lambda:m.bayes_accuracy((F(1),F(0)),(F(1),F(1),F(0),F(0))),
                 lambda:m.capped_work(F(-1),128),lambda:m.capped_work(F(1,2),0),
                 lambda:m.ideal_interval(1,(1,1),F(1,16))):
        with pytest.raises(ValueError):
            call()
    corrupt=tmp_path/'raw-matrix.u16le'; corrupt.write_bytes(bytes(2))
    with pytest.raises(ValueError):
        runner.read_matrix(tmp_path,2)
    (tmp_path/'ordered-pair-diagonals.u16le').write_bytes(bytes(2))
    with pytest.raises(ValueError):
        runner.read_pairs(tmp_path,{'pair_byte_offset':0,'pair_count':1})
    exe=ROOT/'build'/'allocation_native'
    request=tmp_path/'request.bin'
    for data in (b'\x00',runner.request_bytes(0,128,(0,1),[[[0]*128,[0]*128]]),
                 runner.request_bytes(0,128,(1,1),[[[0]*128,[0]*128]])+b'\x00'):
        request.write_bytes(data)
        result=subprocess.run([str(exe),'build',str(request)],capture_output=True)
        assert result.returncode!=0


def test_actual_empty_feasible_set_and_zero_success_prediction():
    runner=importlib.import_module('allocation_runner'); m=study()
    rows=[{'k':k,'B_bank':m.fraction_record(F(0)), 'native_mean_fixed_accuracy':None}for k in range(1,256)]
    methods=runner.choose_methods(rows,(F(1,2),F(1,2)),(1,1))
    assert all(row['k'] is None for row in methods.values())
    failed={'success':False,'attempts':128,'training_calls':128,'verification_calls':0,'query_calls':0,'hash_primitive_calls':256,'artifact_bytes':0}
    result=runner.measured_summary([{'first':failed,'second':failed,'joint_counts':None,'shared_counts':None,'shared_control_query_calls':0}],(F(1,2),F(1,2)),F(0),F(0))
    assert result['failures']==2
    assert result['totals']['attempts']==256
    assert result['observed_mean_fixed_accuracy'] is None
    assert result['bank_predictions']['success_probability']['value']==0
