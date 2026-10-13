"""Behavioral tests of the finite native-law study (independent enumeration)."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import struct
import importlib.util
import sys
import pytest

HERE = Path(__file__).parent

@pytest.fixture(scope='session')
def study_module():
    # Other studies also have run.py. Never reuse or replace their module.
    name = 'research_native_law_deletion_runner'
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, HERE / 'run.py')
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]

@pytest.fixture(scope='session')
def api():
    import native
    return native.Probe(native.ensure_probe())

def test_native_api_exists():
    assert (HERE / 'native.py').exists(), 'typed native adapter not implemented'

def test_empty_build_records_zero_attempts(api):
    result = api.build((), seed=43)
    assert not result.success and result.attempts == 0

def test_successful_seed_is_rng_draw(api):
    result = api.build(((b'long-member', 1 << 31),), seed=43, epsilon=2)
    assert result.success and result.attempts == 1
    assert result.artifact.seed == api.rows((b'x',), seed=43, rows=65)[0]
    assert result.artifact.seed != 43

def test_row_reconstruction_and_member_lookup(api):
    result = api.build(((b'member-a', 1 << 31), (b'member-b', 1 << 30)), seed=42)
    report = api.diagnose(result.artifact, (b'member-a', b'member-b', b'\x00\xff'))
    assert report.outputs[:2] == (1 << 31, 1 << 30)
    assert report.query_count == 3
    assert sum(sum(c.values()) for c in report.counts) == 3

def test_bridge_matches_nondefault_artifact(api):
    result = api.build(((b'member-a', 1 << 31),), seed=43, epsilon=2)
    queries = (b'', b'\0\xff', b'member-a')
    assert api.bridge_apply(result.artifact, queries) == api.diagnose(result.artifact, queries).outputs

@pytest.mark.parametrize('pairs', [((b'', 0),), ((b'a', 0), (b'a', 1))])
def test_invalid_member_keys_rejected(api, pairs):
    with pytest.raises(ValueError): api.build(pairs)

@pytest.mark.parametrize('eps', [-1, float('nan'), float('inf')])
def test_invalid_epsilon_rejected(api, eps):
    with pytest.raises(ValueError): api.build(((b'a',0),), epsilon=eps)

def test_zero_attempt_cap_records_failure(api):
    result = api.build(((b'a',0),), max_attempts=0)
    assert not result.success and result.attempts == 0

def test_malformed_serialization_rejected(api):
    import native
    artifact = api.build(((b'a',1),)).artifact
    for raw in (artifact.serialize()[:-1], artifact.serialize()+b'X', b'', struct.pack('<IQQQQ',32,42,65,1,64)+b'\0'*256):
        with pytest.raises(ValueError): native.Artifact.parse(raw)

def test_span_enumeration():
    from laws import span
    assert span([0, 3, 5, 6, 3]) == (0, 3, 5, 6)

def test_tv_exact_and_zero_weights():
    from laws import tv
    assert tv({0:F(1)}, {0:F(1,2), 1:F(1,2)}) == F(1,2)

def test_zero_rank_law():
    from laws import analyze
    r = analyze([0]*64, [{0:7}], [0])
    assert r['delta'] == 0 and r['beta'] == 0 and r['forced_zero_mass'] == 1

def test_boundary_coset_forced_head():
    from laws import analyze
    r = analyze([8]+[0]*64, [{8:3}, {0:1}], [8])
    assert r['P'] == r['Q'] == {0:F(1,4),8:F(3,4)}
    assert r['delta'] == F(1,4) and r['beta'] == F(1,2)
    assert r['conditional_discrepancy'] == 0

def test_full_tail_rank_and_biased_coefficients():
    from laws import analyze
    r = analyze([0,1,2]+[0]*61, [{0:4}], [1,2])
    assert r['Q'] == {v:F(1,4) for v in range(4)}
    assert r['delta'] == F(3,4) and r['beta'] == 0
    assert r['conditional_discrepancy'] == F(3,4)

def test_signed_geometry_cancels():
    from laws import analyze
    r=analyze([1]+[0]*64,[{1:1},{0:1}],[1])
    assert r['geometry_energy'] == 0 and r['parity_energy'] == 0
    assert r['delta'] == 0

def test_invalid_counts_and_physical_span():
    from laws import analyze
    for words, counts, rhs in [([0]*64,[{}],[0]),([0]*64,[{0:-1}],[0]),([1]*64,[{1:1}],[2])]:
        with pytest.raises(ValueError): analyze(words, counts, rhs)

def test_comb_decoder_msb_convention():
    from laws import decode
    assert [decode(i<<29) for i in range(8)] == ['0']*4+['10']*2+['110','111']

def test_transfer_triangle_bound():
    from laws import tv
    p0={0:F(3,4),1:F(1,4)}; u0={0:F(1,2),1:F(1,2)}; p1={0:F(1)}; u1={0:F(1)}
    assert abs(tv(p0,p1)-tv(u0,u1)) <= tv(p0,u0)+tv(p1,u1)

def test_fixture_selection_is_declared_and_disjoint(api,study_module):
    configs=study_module.fixtures(api)
    assert len(configs)==6
    assert {c['seed'] for c in configs} == {42,43}
    for c in configs:
        assert len({k for k,v in c['pairs']})==len(c['pairs'])
        assert all(len(k)>2 for k,v in c['pairs'])
        assert len(c['pairs']) == (2 if c['family']=='short' else 64)
    for c in configs:
        if c['family']=='short':
            assert [s for s,coef in api.rows(tuple(k for k,v in c['pairs']),seed=c['seed'],rows=65)[1]] == [0,1]
        if c['layout']=='concentrated':
            assert max(s for s,coef in api.rows(tuple(k for k,v in c['pairs']),seed=c['seed'],rows=192)[1])<=31

def test_quick_cli_reproducible(tmp_path):
    import subprocess,sys,json
    target=tmp_path/'results.json'
    command=[sys.executable,str(HERE/'run.py'),'--profile','quick','--output',str(target)]
    subprocess.run(command,check=True,capture_output=True)
    before=target.read_bytes();r=json.loads(before)
    assert r['profile']=='quick' and r['query_count']==256
    assert r['summary']['failed_builds'] == 2
    assert r['summary']['successful_builds']>0
    subprocess.run(command,check=True,capture_output=True)
    assert target.read_bytes()==before

def test_support_ceiling_is_explicit():
    from laws import analyze
    r=analyze([0,1,2,4]+[0]*60,[{0:1}],[1,2,4])
    assert r['support_ceiling']==F(7,8)
    assert r['bound']<=F(7,8)
    assert r['actual_fourier_bound']<=F(7,8)

def test_mixed_geometry_certificate():
    from laws import analyze
    r=analyze([0,1,2]+[0]*61,[{0:1,1:1,2:1,3:1}],[1,2])
    assert r['residual_energy']==0
    assert r['mixed_bound']==0

def test_aggregate_law_matches_independent_xor_enumeration():
    from laws import analyze
    words=[1,2,4,3]+[0]*61
    counts=[]
    # Fixed finite tails with coefficients0,1,2,3. This is not fair on63bits.
    for s,coefficients in enumerate(((0,1,2,3),(0,0,0,1))):
        counts.append(dict(Counter(words[s]^((words[s+1] if c&1 else 0)^(words[s+2] if c&2 else 0)) for c in coefficients)))
    r=analyze(words,counts,[1,2,4])
    direct=Counter()
    for c in counts:direct.update(c)
    assert r['P']=={y:F(n,8) for y,n in direct.items()}
    assert r['delta']<=r['bound']
    assert r['local_global_tv']<=r['beta']

def test_zero_weight_start_contributes_zero():
    from laws import analyze
    r=analyze([1]+[0]*64,[{1:4},{}],[1])
    assert r['P']=={1:F(1)}
    assert r['Q'].get(0,0)==0 and r['Q'][1]==1
    assert r['delta']==F(1,2) and r['forced_zero_mass']==0

def test_safe_sqrt_never_rounds_down():
    from laws import sqrt_upper
    for q in (F(1,7),F(1,4),F(2),F(1,10**27)):
        assert sqrt_upper(q)**2>=q

def test_direct_quick_study_checks_all_declared_transfers(api,study_module):
    report=study_module.study('quick',api)
    assert len(report['records'])==24
    assert all(t['certificate_transfer_uncertainty']>=abs(t['native_raw_loss']-t['ideal_raw_loss']) for t in report['transfers'])
    assert all(r['bridge_all_queries_equal'] for r in report['records'] if r['success'])

def test_zero_member_artifact_rejected(api):
    import native
    artifact=api.build(((b'member',0),)).artifact
    raw=struct.pack('<IQQQQ',32,artifact.seed,artifact.rows,0,artifact.rows)+b'\0'*(4*artifact.rows)
    with pytest.raises(ValueError):native.Artifact.parse(raw)
    with pytest.raises(ValueError):api.call('diagnose',native.blob(raw)+native.u64(0)+native.u64(0))

def test_exhausted_key_selection_is_explicit(api,monkeypatch,study_module):
    monkeypatch.setattr(study_module,'SCAN_CAP',0)
    report=study_module.study('quick',api)
    assert report['summary']['failed_selections']==6
    assert report['summary']['successful_builds']==0
    assert {r['failure_kind'] for r in report['records']} == {'key-selection-exhausted'}

def test_retry_seed_recovery_and_nonempty_exhaustion(api,study_module):
    keys,selection=study_module.select(api,42,128,[0]*64,'retry-test')
    assert selection['success']
    pairs=tuple((k,(i%8)<<29) for i,k in enumerate(keys))
    exhausted=api.build(pairs,seed=42,max_attempts=1)
    assert not exhausted.success and exhausted.attempts==1
    retried=api.build(pairs,seed=42,max_attempts=5)
    assert retried.success and retried.attempts==2
    assert retried.artifact.seed==11788048577503494824
    assert api.diagnose(retried.artifact,keys).outputs==tuple(v for k,v in pairs)

def test_decoder_annihilator_ignores_unobserved_low_coordinate():
    from laws import analyze
    high=1<<31
    r=analyze([0,1,high]+[0]*61,[{0:1,high:1}],[1,high])
    assert r['delta']==F(1,2) and r['decoded_delta']==0
    assert r['decoder_parity_bound']==0 and r['decoder_bound']==0

def test_decoder_parity_bound_controls_comb_leaf_law():
    from laws import analyze
    high=[1<<31,1<<30,1<<29]
    r=analyze([0]+high+[0]*60,[{0:1}],[*high])
    assert r['decoded_delta']==F(1,2)
    assert r['decoded_delta']<=r['decoder_bound']<=r['bound']

def test_counts_outside_local_coset_rejected():
    from laws import analyze
    with pytest.raises(ValueError):analyze([1]+[0]*63,[{0:1}],[1])

def test_truncated_and_trailing_native_protocol_rejected(api):
    import native
    for payload in (b'',native.u64(42)+native.u64(65)+native.u64(0)+b'X'):
        with pytest.raises(ValueError):api.call('rows',payload)

def test_reader_requires_exact_end():
    import native
    r=native.Reader(b'\0'*8+b'X')
    assert r.integer()==0
    with pytest.raises(ValueError):r.end()
    with pytest.raises(ValueError):r.take(2)
