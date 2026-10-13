#!/usr/bin/env python3
"""Bounded fixed-fixture native study. Full and quick profiles are distinct laws."""
import argparse
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import subprocess
from native import Probe,ensure_probe,HERE
from laws import analyze,tv,decoded

ROOT=HERE.parents[2]
PIN='be92fa6f1ea982f0758851e830e3a9aee94ee357'
SEEDS=(42,43)
SCAN_CAP=200000

def sha(data):return hashlib.sha256(data).hexdigest()

def select(probe,seed,rows,targets,tag):
    candidates=tuple(f'native-law-{tag}-{seed}-{i}'.encode() for i in range(SCAN_CAP))
    selected=[];pending=list(targets);examined=0
    # Match requested starts in order; bounded deterministic scan once per target.
    buckets={s:[] for s in set(targets)}
    for offset in range(0,SCAN_CAP,4096):
        chunk=candidates[offset:offset+4096];_,specs=probe.rows(chunk,seed=seed,rows=rows)
        for key,(s,c) in zip(chunk,specs):
            examined+=1
            if s in buckets:buckets[s].append(key)
            if all(len(buckets[s])>=targets.count(s) for s in buckets):
                used={s:0 for s in buckets}
                for target in targets:
                    selected.append(buckets[target][used[target]]);used[target]+=1
                return selected,{'cap':SCAN_CAP,'examined':examined,'requested_starts':targets,'success':True}
    return [],{'cap':SCAN_CAP,'examined':examined,'requested_starts':targets,'success':False}

def fixtures(probe):
    configs=[]
    for seed in SEEDS:
        for family,layout,rows,targets in [('short','opposite-survivor',65,[0,1]),
            ('long','diffuse',192,[i*129//64 for i in range(64)]),
            ('long','concentrated',192,[i%32 for i in range(64)])]:
            keys,selection=select(probe,seed,rows,targets,layout)
            values=[1<<31]*2 if family=='short' else [(i%8)<<29 for i in range(64)]
            configs.append({'id':f'{family}-{layout}-{seed}','family':family,'layout':layout,'seed':seed,
                            'epsilon':0 if family=='short' else 2,'max_attempts':50,
                            'pairs':tuple(zip(keys,values)),'selection':selection})
    return configs

def json_value(obj):
    if isinstance(obj,Fraction): return f'{obj.numerator}/{obj.denominator}'
    if isinstance(obj,bytes):return obj.hex()
    if isinstance(obj,dict):return {str(k):json_value(v) for k,v in obj.items()}
    if isinstance(obj,(tuple,list)):return [json_value(x) for x in obj]
    return obj

def study(profile,probe):
    query_count=65536 if profile=='full' else 256
    queries=tuple(i.to_bytes(2,'big') for i in range(query_count))
    configs=fixtures(probe);records=[];transfers=[]
    for config in configs:
        if not config['selection']['success']:
            records.append({'config':config['id'],'success':False,'failure_kind':'key-selection-exhausted','declared_member_count':2 if config['family']=='short' else 64})
            continue
        n=len(config['pairs']);deletions=[()]
        if config['family']=='short':deletions+=list(combinations(range(n),1))+list(combinations(range(n),2))
        else:deletions+=[(i,) for i in (range(n) if profile=='full' else (0,31,63))]
        initial=None
        for deletion in deletions:
            pairs=tuple(p for i,p in enumerate(config['pairs']) if i not in deletion)
            built=probe.build(pairs,seed=config['seed'],epsilon=config['epsilon'],max_attempts=config['max_attempts'])
            record={'config':config['id'],'deleted_indices':deletion,'success':built.success,'attempts':built.attempts,
                    'requested_seed':built.requested_seed,'survivor_count':len(pairs)}
            if not built.success:
                record['failure_kind']='empty-input' if not pairs else 'attempt-cap-exhausted';records.append(record);continue
            artifact=built.artifact
            diagnostic=probe.diagnose(artifact,queries)
            bridge=probe.bridge_apply(artifact,queries)
            assert bridge==diagnostic.outputs
            stats=analyze(artifact.words,diagnostic.counts,[v for k,v in pairs])
            assert stats['delta']<=stats['bound']
            if config['layout']=='concentrated' and not deletion and built.attempts==1:
                assert all(v==0 for v in artifact.words[95:])
            record.update({'successful_seed':artifact.seed,'rows':artifact.rows,'physical_words':artifact.words,
                'artifact_sha256':sha(artifact.serialize()),'raw_per_start_counts':diagnostic.counts,
                'bridge_all_queries_equal':True,'statistics':stats,
                'nonzero_indices':[i for i,w in enumerate(artifact.words) if w]})
            records.append(record)
            if not deletion:initial=record
            elif initial:
                before=initial['statistics'];after=stats
                native_loss=tv(before['P'],after['P']);ideal_loss=tv(before['U'],after['U'])
                decoded_native=tv(before['decoded_P'],after['decoded_P']);decoded_ideal=tv(before['decoded_U'],after['decoded_U'])
                uncertainty=before['bound']+after['bound'];decoded_uncertainty=before['decoder_bound']+after['decoder_bound'];ceiling=min(Fraction(1),before['support_ceiling']+after['support_ceiling'])
                assert abs(native_loss-ideal_loss)<=before['delta']+after['delta']<=uncertainty
                assert abs(decoded_native-decoded_ideal)<=before['decoded_delta']+after['decoded_delta']<=decoded_uncertainty
                transfers.append({'config':config['id'],'deleted_indices':deletion,'native_raw_loss':native_loss,'ideal_raw_loss':ideal_loss,
                    'native_decoded_loss':decoded_native,'ideal_decoded_loss':decoded_ideal,
                    'exact_raw_transfer_uncertainty':before['delta']+after['delta'],
                    'decoded_certificate_transfer_uncertainty':decoded_uncertainty,'decoded_strict_target_met':decoded_uncertainty<=Fraction(1,8),'certificate_transfer_uncertainty':uncertainty,'support_only_transfer_ceiling':ceiling,
                    'improves_support_only_transfer':min(Fraction(1),uncertainty)<ceiling,
                    'strict_target_met':uncertainty<=Fraction(1,8)})
        print(config['id']+' complete',flush=True)
    successful=[r for r in records if r['success']]
    summary={'failed_selections':sum(not c['selection']['success'] for c in configs),'successful_builds':len(successful),'failed_builds':sum(not r['success'] and r['failure_kind']!='key-selection-exhausted' for r in records),
             'retries':sum(r['attempts']-1 for r in successful),'max_delta':max((r['statistics']['delta'] for r in successful),default=None),
             'max_decoded_delta':max((r['statistics']['decoded_delta'] for r in successful),default=None),
             'max_transfer_uncertainty':max((t['certificate_transfer_uncertainty'] for t in transfers),default=None),
             'decoded_strict_target_met_all':bool(transfers) and all(t['decoded_strict_target_met'] for t in transfers),'strict_target_met_all':bool(transfers) and all(t['strict_target_met'] for t in transfers),
             'artifacts_improving_support_ceiling':sum(r['statistics']['improves_support_ceiling'] for r in successful),
             'transfers_improving_support_ceiling':sum(t['improves_support_only_transfer'] for t in transfers)}
    sources=[HERE/'CMakeLists.txt',HERE/'native_probe.cpp',HERE/'native.py',HERE/'laws.py',HERE/'run.py',ROOT/'framework/native/ribbon_bridge.cpp',ROOT/'framework/native/CMakeLists.txt']
    sources+=sorted((ROOT/'papers/codec-controlled-retrieval/artifact/include').rglob('*.hpp'))
    compiler=json.loads((probe.executable.parent/'compiler.json').read_text())
    return {'schema_version':1,'profile':profile,'query_count':query_count,'query_definition':f'uniform all two-byte big-endian encodings of integers [0,{query_count})',
            'pin':PIN,'compiler':compiler,'source_sha256':{str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in sources},
            'decoder_leaves':['0','10','110','111'],'decoder_convention':'leading MSB bits 31,30,29 of uint32',
            'configurations':configs,'records':records,'transfers':transfers,'summary':summary,
            'scope':'Fixed artifacts and declared common finite query law only; fixtures are not independent construction samples; empty builds excluded only from successful-artifact bounds.'}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--profile',choices=['quick','full'],default='full');parser.add_argument('--output',type=Path,default=HERE/'results.json')
    args=parser.parse_args();report=study(args.profile,Probe(ensure_probe()));args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(json_value(report),sort_keys=True,indent=2)+'\n')
    print(json.dumps(json_value(report['summary']),sort_keys=True))

if __name__=='__main__':main()
