import json,hashlib,struct
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
ROOT=Path.cwd()
p=ROOT/'research/experiments/native-law-deletion/results.json'
r=json.loads(p.read_text())
def closure(words):
 out={0}
 for word in words:out|={v^word for v in tuple(out)}
 return out
def tv(a,b):return sum((abs(a.get(v,0)-b.get(v,0)) for v in set(a)|set(b)),F(0))/2
def dec(v):return '0' if v<1<<31 else ('10' if not v&(1<<30) else ('110' if not v&(1<<29) else '111'))
def push(a):
 out={}
 for v,m in a.items():out[dec(v)]=out.get(dec(v),0)+m
 return out
law={};successes=0;retries=0
configs={c['id']:c for c in r['configurations']}
for rec in r['records']:
 if not rec['success']:continue
 successes+=1;retries+=rec['attempts']-1
 cfg=configs[rec['config']];words=rec['physical_words'];rhs=[pair[1] for i,pair in enumerate(cfg['pairs']) if i not in rec['deleted_indices']]
 W=closure(words);assert W==closure(rhs)
 assert len(words)==len(rhs)+max(64,int(len(rhs)*(.08 if cfg['epsilon']==0 else cfg['epsilon'])))
 counts=[{int(v):n for v,n in c.items()} for c in rec['raw_per_start_counts']];N=sum(sum(c.values()) for c in counts)
 assert N==r['query_count'] and len(counts)==len(words)-63
 assert all(len(bytes.fromhex(pair[0]))>2 for pair in cfg['pairs'])
 P=Counter();Q={v:F(0) for v in W}
 for s,c in enumerate(counts):
  P.update(c);T=closure(words[s+1:s+64]);n=sum(c.values())
  assert set(c)<=set(words[s]^v for v in T)
  for v in T:Q[words[s]^v]+=F(n,N*len(T))
 P={v:F(n,N) for v,n in P.items()};U={v:F(1,len(W)) for v in W}
 stats=rec['statistics']
 assert {int(v):F(m) for v,m in stats['P'].items()}==P
 assert all(F(stats['Q'].get(str(v),'0'))==m for v,m in Q.items())
 assert F(stats['delta'])==tv(P,U) and F(stats['decoded_delta'])==tv(push(P),push(U))
 assert F(stats['local_global_tv'])==tv(Q,U)
 assert F(stats['delta'])<=F(stats['bound'])<F(stats['support_ceiling'])
 raw=struct.pack('<IQQQQ',32,rec['successful_seed'],rec['rows'],rec['survivor_count'],rec['rows'])+struct.pack('<'+'I'*len(words),*words)
 assert hashlib.sha256(raw).hexdigest()==rec['artifact_sha256']
 law[(rec['config'],tuple(rec['deleted_indices']))]=(P,U,push(P),push(U))
for t in r['transfers']:
 P0,U0,D0,V0=law[(t['config'],())];P,U,D,V=law[(t['config'],tuple(t['deleted_indices']))]
 assert F(t['native_raw_loss'])==tv(P0,P) and F(t['ideal_raw_loss'])==tv(U0,U)
 assert F(t['native_decoded_loss'])==tv(D0,D) and F(t['ideal_decoded_loss'])==tv(V0,V)
 assert t['strict_target_met']==(F(t['certificate_transfer_uncertainty'])<=F(1,8))
 assert t['improves_support_only_transfer']==(min(F(1),F(t['certificate_transfer_uncertainty']))<F(t['support_only_transfer_ceiling']))
assert successes==r['summary']['successful_builds'] and retries==r['summary']['retries']
result={'results_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'successful_record_counts_and_laws':successes,'transfer_laws':len(r['transfers']),'artifact_hashes_verified':successes,'profile':r['profile'],'source_hash_mismatches':[name for name,h in r['source_sha256'].items() if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=h]}
Path('/tmp/native-law-report-audit.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
