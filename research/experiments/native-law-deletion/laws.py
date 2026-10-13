"""Exact finite law diagnostics; no independent native-coefficient assumption."""
from fractions import Fraction as F
from math import isqrt


def span(words):
    result={0}
    for word in words:
        if not isinstance(word,int) or not 0<=word<1<<32: raise ValueError('uint32 word required')
        if word not in result: result|={x^word for x in result}
        if len(result)>8: raise ValueError('study requires rank at most three')
    return tuple(sorted(result))


def tv(p,q): return sum((abs(p.get(x,F(0))-q.get(x,F(0))) for x in p.keys()|q.keys()),F(0))/2

def decode(word):
    if not word&(1<<31): return '0'
    if not word&(1<<30): return '10'
    if not word&(1<<29): return '110'
    return '111'

def decoded(law):
    result={}
    for word,mass in law.items():
        leaf=decode(word);result[leaf]=result.get(leaf,F(0))+mass
    return result

def sqrt_upper(square,scale=10**12):
    if square<=0:return F(0)
    ceil_num=(square.numerator*scale*scale+square.denominator-1)//square.denominator
    n=isqrt(ceil_num)
    if n*n<ceil_num:n+=1
    return F(n,scale)

def functionals(W):
    # Derive a basis of W and enumerate its dual by linear coordinate assignments.
    basis=[]; generated={0}
    for word in W:
        if word not in generated:
            basis.append(word);generated|={x^word for x in generated}
    coordinates={0:0}
    for i,b in enumerate(basis):coordinates.update({v^b:c^(1<<i) for v,c in list(coordinates.items())})
    return [dict((v,(c&a).bit_count()%2) for v,c in coordinates.items()) for a in range(1,len(W))]

def analyze(words,counts,rhs):
    W=span(rhs)
    if span(words)!=W: raise ValueError('physical/logical span mismatch')
    if len(words)<64 or len(counts)!=len(words)-63: raise ValueError('invalid window geometry')
    if any(not isinstance(n,int) or n<=0 or y not in W for c in counts for y,n in c.items()): raise ValueError('invalid counts')
    N=sum(sum(c.values()) for c in counts)
    if not N: raise ValueError('empty query law')
    U={y:F(1,len(W)) for y in W};P={};Q={}; beta=F(0); discrepancy=F(0); forced=F(0);windows=[]
    for s,c in enumerate(counts):
        n=sum(c.values());weight=F(n,N);tail=span(words[s+1:s+64]);coset=tuple(sorted(words[s]^x for x in tail))
        local={y:F(1,len(tail)) for y in coset}
        if any(y not in local for y in c): raise ValueError('output outside physical window coset')
        for y,m in c.items():P[y]=P.get(y,F(0))+F(m,N)
        for y,m in local.items():Q[y]=Q.get(y,F(0))+weight*m
        if n:discrepancy+=weight*tv({y:F(m,n) for y,m in c.items()},local)
        beta+=weight*(1-F(len(tail),len(W)))
        if coset==(0,):forced+=weight
        windows.append({'start':s,'count':n,'tail_rank':len(tail).bit_length()-1,'coset':coset})
    geometry=F(0);actual=F(0);energy=F(0);residual=F(0);parities=[]; lower=F(0)
    for a in functionals(W):
        g=F(0);R=F(0);b=F(0);moving=F(0)
        for s,c in enumerate(counts):
            p=F(sum(c.values()),N);sign=1-2*a[words[s]]
            bias=sum((F(n,N)*(1-2*a[y]) for y,n in c.items()),F(0));b+=bias
            h_nonzero=any(a[z] for z in words[s+1:s+64])
            if h_nonzero:R+=abs(bias);moving+=p
            else:g+=p*sign
        B=min(F(1),abs(g)+R);geometry+=g*g;actual+=b*b;energy+=B*B;residual+=R*R
        lower=max(lower,max(F(0),abs(g)-moving)/2)
        parities.append({'functional_values':[(v,a[v]) for v in W],'g':g,'R':R,'b':b,'B':B})
    delta=tv(P,U); ceiling=1-F(1,len(W));bound=min(ceiling,sqrt_upper(energy/4));old_bound=min(ceiling,beta+discrepancy);mixed=min(ceiling,tv(Q,U)+sqrt_upper(residual/4))
    assert 4*delta*delta<=energy and delta<=old_bound
    decoder_parity=F(0)
    for leaf in decoded(U):
        A=[v for v in W if decode(v)==leaf]
        for parity in parities:
            a=dict(parity['functional_values'])
            coefficient=sum(1-2*a[v] for v in A)/F(len(W))
            decoder_parity+=abs(coefficient)*parity['B']/2
    raw_bound=min(bound,old_bound,mixed)
    decoder_bound=min(raw_bound,decoder_parity)
    assert tv(decoded(P),decoded(U))<=decoder_bound
    return {'P':P,'Q':Q,'U':U,'delta':delta,'local_global_tv':tv(Q,U),'conditional_discrepancy':discrepancy,
            'beta':beta,'bound':min(bound,old_bound,mixed),'parity_bound':bound,'rank_bound':old_bound,
            'support_ceiling':ceiling,'improves_support_ceiling':min(bound,old_bound,mixed)<ceiling,'actual_fourier_bound':min(ceiling,sqrt_upper(actual/4)),'residual_energy':residual,'mixed_bound':mixed,'parity_energy':energy,'geometry_energy':geometry,'actual_energy':actual,'geometry_lower':lower,
            'forced_zero_mass':forced,'windows':windows,'parities':parities,'query_count':N,
            'decoder_parity_bound':decoder_parity,'decoder_bound':decoder_bound,'decoded_P':decoded(P),'decoded_Q':decoded(Q),'decoded_U':decoded(U),'decoded_delta':tv(decoded(P),decoded(U)),
            'finite_support_floor':max(F(0),1-F(N,len(W))),
            'divisibility_floor':F((N%len(W))*(len(W)-N%len(W)),N*len(W))}
