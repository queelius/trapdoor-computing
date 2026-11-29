import sys, random, json
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
sys.path.insert(0,str(ROOT/'research/experiments/native-law-deletion'))
from laws import analyze, sqrt_upper
from native import Probe

def close(xs):
 out={0}
 for x in xs: out|={v^x for v in tuple(out)}
 return sorted(out)
def dist(a,b):return sum((abs(a.get(v,0)-b.get(v,0)) for v in set(a)|set(b)),F(0))/2
rng=random.Random(778903)
for trial in range(1000):
 M=rng.randrange(64,69);choices=close([rng.getrandbits(32) for _ in range(3)]);words=[rng.choice(choices) if rng.random()<.13 else 0 for _ in range(M)]
 W=close(words);counts=[]
 for s in range(M-63):
  c=Counter()
  for _ in range(rng.randrange(0,17)):
   coefficients=rng.getrandbits(64)|1;y=0
   for j in range(64):
    if coefficients>>j&1:y^=words[s+j]
   c[y]+=1
  counts.append(dict(c))
 if not any(counts):counts[0]={words[0]:1}
 a=analyze(words,counts,words);N=sum(sum(c.values()) for c in counts)
 P=Counter();Q={v:F(0) for v in W};rankbound=F(0);discrepancy=F(0);forced=F(0)
 for s,c in enumerate(counts):
  P.update(c);n=sum(c.values());T=close(words[s+1:s+64]);coset=[words[s]^v for v in T]
  local={v:F(1,len(T)) for v in coset}
  for v,p in local.items():Q[v]+=F(n,N)*p
  if n:discrepancy+=F(n,N)*dist({v:F(k,n) for v,k in c.items()},local)
  rankbound+=F(n,N)*(1-F(len(T),len(W)))
  if coset==[0]:forced+=F(n,N)
 P={v:F(k,N) for v,k in P.items()};U={v:F(1,len(W)) for v in W}
 assert a['P']==P and all(a['Q'].get(v,0)==Q[v] for v in W)
 assert a['delta']==dist(P,U) and a['local_global_tv']==dist(Q,U)
 assert a['beta']==rankbound and a['conditional_discrepancy']==discrepancy and a['forced_zero_mass']==forced
 for parity in a['parities']:
  f=dict(parity['functional_values'])
  b=sum((p*(1-2*f[v]) for v,p in P.items()),F(0))
  g=sum((p*(1-2*f[v]) for v,p in Q.items()),F(0))
  R=sum((abs(sum((F(k,N)*(1-2*f[v]) for v,k in c.items()),F(0))) for s,c in enumerate(counts) if any(f[v] for v in words[s+1:s+64])),F(0))
  assert (parity['b'],parity['g'],parity['R'])==(b,g,R)
  assert abs(b-g)<=R and abs(b)<=parity['B']
 assert a['delta']<=a['bound'] and a['geometry_lower']<=a['delta']
 assert a['decoded_delta']<=a['decoder_bound']<=a['bound']
 assert a['delta']<=a['actual_fourier_bound'] and dist(P,Q)**2<=a['residual_energy']/4
for _ in range(1000):
 q=F(rng.randrange(1,10**16),rng.randrange(1,10**20));assert sqrt_upper(q)**2>=q
probe=Probe(ROOT/'research/experiments/native-law-deletion/build/native_probe')
zero=probe.build(((b'independent-zero-a',0),(b'independent-zero-b',0)),seed=43,epsilon=2)
d=probe.diagnose(zero.artifact,tuple(i.to_bytes(2,'big') for i in range(256)))
assert zero.success and not any(zero.artifact.words) and set(d.outputs)=={0}
assert analyze(zero.artifact.words,d.counts,[0,0])['bound']==0
retry=None
for requested in range(42,47):
 ks=tuple(f'independent-retry-{requested}-{i}'.encode() for i in range(20000))
 seed,specs=probe.rows(ks,seed=requested,rows=128)
 chosen=[k for k,(s,c) in zip(ks,specs) if s==0][:64]
 assert len(chosen)==64
 pairs=tuple((k,(i%2)<<31) for i,k in enumerate(chosen))
 built=probe.build(pairs,seed=requested,max_attempts=50)
 if built.success and built.attempts>1:
  prefix=probe.build(pairs,seed=requested,max_attempts=built.attempts-1)
  exact=probe.build(pairs,seed=requested,max_attempts=built.attempts)
  assert not prefix.success and prefix.attempts==built.attempts-1
  assert exact==built
  assert probe.diagnose(built.artifact,tuple(k for k,v in pairs)).outputs==tuple(v for k,v in pairs)
  retry={'requested_seed':requested,'attempts':built.attempts,'successful_seed':built.artifact.seed};break
assert retry
result={'random_raw_xor_laws':1000,'random_rational_sqrt_checks':1000,'all_zero_nonempty_native_pass':True,'retry_fixture':retry}
Path('/tmp/native-law-independent-review.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result))
