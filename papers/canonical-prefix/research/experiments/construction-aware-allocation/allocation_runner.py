"""Frozen study runner. Scientific JSON is deterministic; timing is separate."""
from array import array
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import struct
import subprocess
import sys
import time

import allocation_study as math

ROOT = Path(__file__).resolve().parent
U = 4096
FROZEN_CONFIG_CANONICAL_SHA256 = '4a8378e18ce769d23a0b62477f31b192f85f260e9513aac2eebb1247f399d023'
FROZEN_STREAMS_CANONICAL_SHA256 = 'cebe89e20fb4166c3b7cc4b0af0ebb411c9884f1b1093fb436de8b448d65e1ba'


def validate_frozen_inputs(config, streams):
    """Pin the entire structured supported contract, independent of whitespace.

    The hashes derive from inputs frozen in 41498cc before native outcomes.
    Changing any declared parameter or saved draw is explicitly unsupported.
    """
    canonical = lambda data: hashlib.sha256(json.dumps(data, sort_keys=True, separators=(',',':')).encode()).hexdigest()
    if canonical(config) != FROZEN_CONFIG_CANONICAL_SHA256 or canonical(streams) != FROZEN_STREAMS_CANONICAL_SHA256:
        raise ValueError('unsupported deviation from frozen config/streams contract')


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')


def read_matrix(directory, n):
    raw = array('H')
    raw.frombytes((directory/'raw-matrix.u16le').read_bytes())
    if sys.byteorder != 'little':
        raw.byteswap()
    if len(raw) != 256*(n+U) or max(raw) > 255:
        raise ValueError('invalid raw matrix dimensions/token')
    return [raw[j*(n+U):(j+1)*(n+U)] for j in range(256)]


def read_pairs(directory, row):
    with (directory/'ordered-pair-diagonals.u16le').open('rb') as file:
        file.seek(row['pair_byte_offset'])
        data = file.read(row['pair_count']*4)
    if len(data) != row['pair_count']*4:
        raise ValueError('truncated ordered-pair diagonal data')
    return list(struct.iter_unpack('<HH', data))


def fraction_from_record(data):
    return None if data is None else F(data['numerator'],data['denominator'])


def analyze_bank(directory, p, n):
    r = p[0]*4
    if r not in (2,3):
        raise ValueError('frozen oracle supports p0=1/2 or 3/4')
    r = int(r)
    result=[]
    for line in (directory/'allocations.jsonl').read_text().splitlines():
        native=json.loads(line)
        k=native['k']
        m=len(native['successful_indices'])
        row={'k':k,'B_bank':math.fraction_record(F(m,256)),
             'B_ideal':math.fraction_record(math.ideal_success(k,256,n)),
             'ideal_accuracy':math.fraction_record(math.ideal_accuracy(k,256,p)),
             'successful_indices':native['successful_indices'], 'pair_count':native['pair_count'],
             'pair_byte_offset':native['pair_byte_offset'], 'native_mean_fixed_accuracy':None,
             'pooled_accuracy':None,'ensemble_law':None,'same_key_variance_gap':None,
             'success_conditioning_marginal_shift':None}
        if m:
            pairs=read_pairs(directory,native)
            score=sum(min(r*U,4*a)+min((4-r)*U,4*b) for a,b in pairs)
            assert score==native['sum_min_r'+str(r)], 'Python/native pair-risk discrepancy'
            assert sum(a for a,b in pairs)==native['sum_counts'][0]
            assert sum(b for a,b in pairs)==native['sum_counts'][3]
            q=tuple(F(value,m*m*U) for value in native['sum_counts'])
            pooled=math.bayes_accuracy(p,q)
            assert pooled==math.likelihood_accuracy(p,q)
            marginal=F(native['successful_query_zero'],m*U)
            assert q[0]+q[1]==marginal and q[0]+q[2]==marginal
            variance=(q[0]-marginal**2,q[3]-(1-marginal)**2)
            assert min(variance)>=0
            row.update(native_mean_fixed_accuracy=math.fraction_record(1-F(score,8*U*m*m)),
                       pooled_accuracy=math.fraction_record(pooled),
                       ensemble_law=[math.fraction_record(value) for value in q],
                       success_marginal=[math.fraction_record(marginal),math.fraction_record(1-marginal)],
                       same_key_variance_gap=[math.fraction_record(value) for value in variance],
                       success_conditioning_marginal_shift=math.fraction_record(marginal-F(native['unconditioned_query_zero'],256*U)))
        result.append(row)
    if [row['k'] for row in result]!=list(range(1,256)):
        raise ValueError('oracle must enumerate all 255 positive cuts')
    return result


def verify_bank(directory,n,mode):
    raw=read_matrix(directory,sum(n))
    checked=0
    # Independent Python primitives: every training output and deterministic query
    # samples from every seed, plus every query for eight distributed seeds.
    for j,seed in enumerate(math.seed_bank()):
        columns=list(range(sum(n)))+[sum(n)+x for x in range(0,U,257)]
        if j%32==0:
            columns=list(range(sum(n)+U))
        for col in columns:
            key=col if col<sum(n) else 1024+col-sum(n)
            assert raw[j][col]==math.raw_hash(key,seed,mode), 'independent hash mismatch'
            checked+=1
    native=[json.loads(line) for line in (directory/'allocations.jsonl').read_text().splitlines()]
    predicates=0
    for row in native:
        successful=[]
        for j in range(256):
            for i in range(sum(n)):
                predicates+=1
                if int(raw[j][i]>=row['k']) != int(i>=n[0]):
                    break
            else:
                successful.append(j)
        assert successful==row['successful_indices'], 'training-success discrepancy'
    return {'independent_hash_outputs_checked':checked,'all_training_cuts_checked':255,
            'independent_python_hash_primitive_calls':2*checked,
            'training_cut_predicates':predicates,'discrepancies':0}


def choose_methods(rows,p,n):
    feasible=[row['k'] for row in rows if fraction_from_record(row['B_bank'])>=F(1,16)]
    ideal=math.ideal_exhaustive_optimum(256,p,n,F(1,16))
    assert ideal==math.ideal_candidate_optimum(256,p,n,F(1,16))
    relaxation=math.continuous_relaxation(256,p)
    native=min(feasible,key=lambda k:(fraction_from_record(rows[k-1]['native_mean_fixed_accuracy']),k)) if feasible else None
    proposals={'uniform':128,'probability-proportional':math.round_positive(tuple(x*256 for x in p),256)[0],
               'continuous-relaxation':relaxation['rounded'],'ideal-discrete':ideal,'native-exact':native}
    result={}
    for method,raw in proposals.items():
        k=math.project(raw,feasible) if raw is not None else None
        result[method]={'raw_k':raw,'k':k,'raw_feasible':raw in feasible,'repair_distance':abs(raw-k) if raw is not None and k is not None else None,
                        'reason':'already feasible' if raw in feasible else ('nearest actual bank-feasible cut' if feasible else 'empty actual feasible set'),
                        'storage_bytes_two_artifacts':32,'training_feasibility_scan_rows':255,
                        'query_oracle_required_for_selection':method=='native-exact'}
        if method=='continuous-relaxation':
            result[method]['unconstrained_relaxation']=relaxation
        if method=='ideal-discrete':
            result[method]['candidate_cuts']=math.ideal_candidates(256,p,n,F(1,16))
            result[method]['reduced_feasibility_product_comparisons']=math.ideal_interval(256,n,F(1,16))[2]
            result[method]['exhaustive_feasibility_product_comparisons']=255
            result[method]['objective_evaluations_exhaustive']=sum(math.ideal_success(x,256,n)>=F(1,16) for x in range(1,256))
            result[method]['objective_evaluations_reduced']=len(result[method]['candidate_cuts'])
        if method=='native-exact':
            result[method]['objective_evaluations']=len(feasible)
    return result


def request_bytes(mode,k,n,streams,e=256):
    return struct.pack('>BHHHHH',mode,e,k,n[0],n[1],len(streams))+bytes(x for pair in streams for draws in pair for x in draws)


def measured_summary(records,p,b_bank,b_ideal):
    builds=[row[side] for row in records for side in ('first','second')]
    successes=[row for row in builds if row['success']]
    law_rows=[row for row in records if row['joint_counts'] is not None]
    risks=[]
    shared=[]
    for row in records:
        if row['joint_counts'] is not None:
            q=tuple(F(x,U) for x in row['joint_counts'])
            value=math.bayes_accuracy(p,q)
            assert value==math.likelihood_accuracy(p,q)
            risks.append(value)
        if row['shared_counts'] is not None:
            q=tuple(F(x,U) for x in row['shared_counts'])
            value=math.bayes_accuracy(p,q)
            assert value==math.likelihood_accuracy(p,q)
            shared.append(value)
    mean=lambda xs: sum(xs)/len(xs) if xs else None
    totals={key:sum(row[key] for row in builds) for key in ('attempts','training_calls','verification_calls','query_calls','hash_primitive_calls','artifact_bytes')}
    return {'builds':len(builds),'successes':len(successes),'failures':len(builds)-len(successes),
            'complete_pairs':len(law_rows),'totals':totals,
            'observed_mean_attempts_all':math.fraction_record(F(totals['attempts'],len(builds))),
            'observed_mean_attempts_success_conditioned':math.fraction_record(F(sum(x['attempts'] for x in successes),len(successes))) if successes else None,
            'observed_mean_fixed_accuracy':math.fraction_record(mean(risks)),
            'bank_predictions':{key:math.fraction_record(value) for key,value in math.capped_work(b_bank,128).items()},
            'ideal_predictions':{key:math.fraction_record(value) for key,value in math.capped_work(b_ideal,128).items()},
            'bank_unbounded_expected_attempts':math.fraction_record(1/b_bank) if b_bank else None,
            'ideal_unbounded_expected_attempts':math.fraction_record(1/b_ideal) if b_ideal else None,
            'shared_replica_control':{'successful_rows':len(shared),'failures':len(records)-len(shared),
                 'mean_fixed_accuracy':math.fraction_record(mean(shared)),
                 'construction_attempts':sum(row['first']['attempts'] for row in records),
                 'training_calls':sum(row['first']['training_calls'] for row in records),
                 'verification_calls':sum(row['first']['verification_calls'] for row in records),
                 'query_calls':sum(row['shared_control_query_calls'] for row in records),
                 'hash_primitive_calls':2*sum(row['first']['training_calls']+row['first']['verification_calls']+row['shared_control_query_calls'] for row in records),
                 'artifact_bytes_total':sum(row['first']['artifact_bytes'] for row in records),
                 'artifact_bytes_per_success':16,'not_equal_cost_main_competitor':True}}


def source_manifest(executable):
    files=['config.json','streams.json','allocation_study.py','allocation_runner.py','run.py','CMakeLists.txt',
           'native/allocation_native.cpp','snapshots/hash.hpp','snapshots/hash_map.hpp']
    digest=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
    config=json.loads((ROOT/'config.json').read_text())
    for source in config['sources']:
        if digest(ROOT/source['file'])!=source['sha256']:
            raise ValueError('pinned source hash mismatch')
    return {'files':{name:digest(ROOT/name) for name in files},'native_executable_sha256':digest(executable),
            'baseline_spec_commit':'22ff160','frozen_inputs_commit':'41498cc',
            'evaluator_commit':'12e5e8e983295836dc036c30545e085758b1cf12',
            'evaluator_blob':'0a0ae00d1f7f95a79f19b837e556356f524f562b',
            'builder_provenance':'New research-only bounded rejection builder; archived evaluator unchanged.',
            'hash_warning':'FNV/SplitMix is noncryptographic; no security or random-oracle instantiation claim.'}


def run_study(output,executable=None):
    pipeline_start=time.perf_counter()
    executable=executable or ROOT/'build'/'allocation_native'
    config=json.loads((ROOT/'config.json').read_text())
    streams=json.loads((ROOT/'streams.json').read_text())
    validate_frozen_inputs(config,streams)
    output=Path(output)
    if output.exists() and any(output.iterdir()):
        raise ValueError('output directory must be empty to preserve prior results')
    output.mkdir(parents=True,exist_ok=True)
    # Freeze production provenance before asking native code for any outcome.
    manifest=source_manifest(executable)
    write_json(output/'sources.json',manifest)
    (output/'config.json').write_bytes((ROOT/'config.json').read_bytes())
    (output/'streams.json').write_bytes((ROOT/'streams.json').read_bytes())
    timings={'native_banks':{},'verification':{},'analysis':{},'selections':{},'measured_builds':{}}
    banks={}; validations={}; measured={}; result={'schema_version':1,'scenarios':[],'banks':{},'controls':[]}
    selections={}
    for mode in config['hash_modes']:
        for scenario in config['scenarios']:
            mode_id=mode['id']; n=tuple(scenario['n']); p=tuple(F(*x) for x in scenario['p'])
            bank_id=mode_id+'-n'+'-'.join(map(str,n))
            directory=output/'banks'/bank_id
            if bank_id not in banks:
                start=time.perf_counter()
                subprocess.run([str(executable),'bank',str(directory),str(mode['code']),*map(str,n)],check=True)
                timings['native_banks'][bank_id]=time.perf_counter()-start
                start=time.perf_counter()
                validations[bank_id]=verify_bank(directory,n,mode['code'])
                timings['verification'][bank_id]=time.perf_counter()-start
                banks[bank_id]=directory
                work=json.loads((directory/'native-work.json').read_text())
                work['training_cut_predicates_actual']=validations[bank_id]['training_cut_predicates']
                result['banks'][bank_id]={'path':'banks/'+bank_id,'work':work,
                    'query_universe':{'start':1024,'size':U},'training_counts':list(n),
                    'matrix_layout':'256 seed rows; training in label order then query keys; uint16 little-endian',
                    'pair_layout':'allocation k ascending; ordered successful-index pairs (including equal); n00,n11 uint16 little-endian',
                    'shared_scenarios':[x['id'] for x in config['scenarios'] if x['n']==list(n)]}
            start=time.perf_counter()
            rows=analyze_bank(directory,p,n)
            timings['analysis'][mode_id+'/'+scenario['id']]=time.perf_counter()-start
            analysis_path=output/'allocations'/mode_id/(scenario['id']+'.json')
            analysis_path.parent.mkdir(parents=True,exist_ok=True)
            write_json(analysis_path,rows)
            start=time.perf_counter(); methods=choose_methods(rows,p,n)
            timings['selections'][mode_id+'/'+scenario['id']]=time.perf_counter()-start
            selections[(mode_id,scenario['id'])]=methods
            comparisons=[]
            for method,selected in methods.items():
                k=selected['k']
                if k is None:
                    comparisons.append({'method':method,'selection':selected,'infeasible':True})
                    continue
                record_id=mode_id+'-n'+'-'.join(map(str,n))+'-k'+str(k)
                if record_id not in measured:
                    target=output/'builds'/record_id
                    target.mkdir(parents=True)
                    request=target/'request.bin'; request.write_bytes(request_bytes(mode['code'],k,n,streams))
                    start=time.perf_counter()
                    data=subprocess.check_output([str(executable),'build',str(request),str(target/'native.timings.jsonl')])
                    timings['measured_builds'][record_id]=time.perf_counter()-start
                    (target/'records.jsonl').write_bytes(data)
                    measured[record_id]=[json.loads(line) for line in data.splitlines()]
                selected_row=rows[k-1]
                comparisons.append({'method':method,'selection':selected,'allocation':selected_row,
                    'records':'builds/'+record_id+'/records.jsonl','artifact_record_id':record_id,
                    'measured':measured_summary(measured[record_id],p,fraction_from_record(selected_row['B_bank']),fraction_from_record(selected_row['B_ideal']))})
            # Biased transfer deliberately retains every unbiased selection without repair.
            if mode_id=='biased':
                for method,selected in selections[('unbiased',scenario['id'])].items():
                    k=selected['k']
                    if k is None:
                        continue
                    record_id=mode_id+'-n'+'-'.join(map(str,n))+'-k'+str(k)
                    if record_id not in measured:
                        target=output/'builds'/record_id; target.mkdir(parents=True)
                        request=target/'request.bin'; request.write_bytes(request_bytes(mode['code'],k,n,streams))
                        start=time.perf_counter(); data=subprocess.check_output([str(executable),'build',str(request),str(target/'native.timings.jsonl')])
                        timings['measured_builds'][record_id]=time.perf_counter()-start
                        (target/'records.jsonl').write_bytes(data)
                        measured[record_id]=[json.loads(line) for line in data.splitlines()]
                    selected_row=rows[k-1]
                    result['controls'].append({'control':'unbiased-selection-in-biased-mode-no-repair',
                        'scenario':scenario['id'],'method':method,'k':k,
                        'bank_floor_satisfied':fraction_from_record(selected_row['B_bank'])>=F(1,16),
                        'allocation':selected_row,'records':'builds/'+record_id+'/records.jsonl',
                        'measured':measured_summary(measured[record_id],p,fraction_from_record(selected_row['B_bank']),fraction_from_record(selected_row['B_ideal']))})
            uniform=next(x for x in comparisons if x['method']=='uniform')
            native=next(x for x in comparisons if x['method']=='native-exact')
            improvement=fraction_from_record(uniform['allocation']['native_mean_fixed_accuracy'])-fraction_from_record(native['allocation']['native_mean_fixed_accuracy'])
            result['scenarios'].append({'scenario':scenario['id'],'mode':mode_id,'p':scenario['p'],'n':list(n),'pi':[1,2],
                'bank':bank_id,'all_allocations':'allocations/'+mode_id+'/'+scenario['id']+'.json',
                'feasible_cut_count':sum(fraction_from_record(row['B_bank'])>=F(1,16) for row in rows),
                'comparisons':comparisons,'native_improvement_over_uniform':math.fraction_record(improvement),
                'useful_finite_effect':improvement>=F(1,64)})
    # Saved execution aliases identify cached result reuse, not cached candidate work.
    aliases={}
    for scenario in result['scenarios']:
        for comparison in scenario['comparisons']:
            aliases.setdefault(comparison['artifact_record_id'],[]).append(scenario['mode']+'/'+scenario['scenario']+'/'+comparison['method'])
    for control in result['controls']:
        record_id=Path(control['records']).parent.name
        aliases.setdefault(record_id,[]).append('transfer/'+control['scenario']+'/'+control['method'])
    result['execution_aliases']=[{'record_id':key,'aliases':value,'executed_once':True,
                                  'saved_duplicate_batches':len(value)-1,'saved_duplicate_artifact_builds':128*(len(value)-1)}for key,value in sorted(aliases.items())]
    result['validation']=validations
    result['scientific_reproduction_files_exclude']=['timings.json','builds/*/native.timings.jsonl','sources.json:native_executable_sha256 (toolchain-dependent)']
    write_json(output/'study.json',result)
    timings['total_pipeline_seconds']=time.perf_counter()-pipeline_start
    write_json(output/'timings.json',timings)
    return result
