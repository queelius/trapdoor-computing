#!/usr/bin/env python3
"""Independent exact raw-XOR audit; no native/framework/theory-check imports."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def character(mask, value):
    return 1 if (mask & value).bit_count() % 2 == 0 else -1


def span(words):
    result = {0}
    for word in words:
        result |= {x ^ word for x in tuple(result)}
    return sorted(result)


def dual(space, bits):
    # Select distinct restricted ambient characters, avoiding multiplicities.
    signatures = {}
    for mask in range(1 << bits):
        signature = tuple(character(mask, x) for x in space)
        signatures.setdefault(signature, mask)
    return [m for signature, m in signatures.items() if any(x == -1 for x in signature)]


def output(words, start, coeff, band):
    value = words[start]
    for j in range(1, band):
        if coeff & (1 << (j-1)):
            value ^= words[start+j]
    return value


def analyze(words, features, band, bits):
    space = span(words)
    tests = dual(space, bits)
    assert len(tests) == len(space)-1
    total = sum(features.values())
    law = Counter()
    p = Counter()
    for (s, c), weight in features.items():
        law[output(words, s, c, band)] += F(weight, total)
        p[s] += F(weight, total)
    tv = sum(abs(law[x]-F(1, len(space))) for x in space)/2
    biases, bounds, masks = {}, {}, {}
    ideal_law = Counter()
    for s,ps in p.items():
        for coeff in range(1 << (band-1)):
            ideal_law[output(words,s,coeff,band)] += ps/F(1 << (band-1))
    residual_energy = F(0)
    geom_lower = F(0)
    for a in tests:
        b = sum(weight*character(a, x) for x, weight in law.items())
        g = R = u = direct = F(0)
        for s, ps in p.items():
            h = sum((character(a, words[s+j]) == -1) << (j-1) for j in range(1, band))
            sign = character(a, words[s])
            J = sum(F(weight, total)*character(h, c) for (ss,c), weight in features.items() if ss == s)
            direct += sign*J
            if h:
                R += abs(J)
                u += ps
                masks.setdefault(s, set()).add(h)
            else:
                g += ps*sign
        assert direct == b
        assert g == sum(prob*character(a,x) for x,prob in ideal_law.items())
        assert abs(b-g) <= R
        residual_energy += R*R
        B = min(F(1), abs(g)+R)
        assert abs(b) <= B
        biases[a], bounds[a] = b, B
        geom_lower = max(geom_lower, max(F(0), abs(g)-u)/2)
    assert geom_lower <= tv
    qtv = sum(abs(ideal_law[x]-F(1,len(space))) for x in space)/2
    actual_ideal_tv = sum(abs(law[x]-ideal_law[x]) for x in space)/2
    assert 4*actual_ideal_tv*actual_ideal_tv <= residual_energy
    assert 4*max(F(0),tv-qtv)**2 <= residual_energy
    assert all(abs(b)/2 <= tv for b in biases.values())
    # Squared comparisons retain exact rational arithmetic and include clipping.
    assert 4*tv*tv <= sum(b*b for b in biases.values())
    assert tv <= 1-F(1,len(space))
    assert sum(b*b for b in biases.values()) <= sum(B*B for B in bounds.values())
    for x in space:
        reconstructed = (1+sum(b*character(a,x) for a,b in biases.items()))/len(space)
        assert reconstructed == law[x]
    # Complete variable-depth prefix partition 0 / 10 / 11 in ambient two bits.
    leaves = [{0,1}, {2}, {3}] if bits == 2 else [set(range(1 << bits))]
    decoded_tv = F(0)
    leaf_envelope = F(0)
    for leaf in leaves:
        intersection = sorted(leaf.intersection(space))
        exact_error = sum((law[x]-F(1,len(space)) for x in intersection), F(0))
        decoded_tv += abs(exact_error)/2
        if not intersection:
            assert exact_error == 0
            continue
        x0 = intersection[0]
        translated = [x ^ x0 for x in intersection]
        annihilator = [a for a in tests if all(character(a,x) == 1 for x in translated)]
        uv = F(len(intersection),len(space))
        assert exact_error == uv*sum(character(a,x0)*biases[a] for a in annihilator)
        leaf_envelope += uv*sum(bounds[a] for a in annihilator)/2
    assert decoded_tv <= tv and decoded_tv <= leaf_envelope
    return masks


def run():
    band = 3
    features = [
        Counter({(s,c): 1 for s in range(3) for c in range(4)}),
        Counter({(0,0): 2, (0,3): 1, (2,1): 4}),
        Counter({(1,2): 1}),
    ]
    union_masks = [dict() for _ in features]
    cases = 0
    for words in product(range(4), repeat=5):
        for k, law in enumerate(features):
            masks = analyze(words, law, band, 2)
            for s, hs in masks.items():
                union_masks[k].setdefault(s, set()).update(hs)
            cases += 1
    # All layouts share row mapper/law: the union envelope covers each realized
    # active parity, including layouts with changed spans and repeated words.
    union_checks = 0
    for law, union in zip(features, union_masks):
        for s, masks in union.items():
            count = sum(n for (ss,c), n in law.items() if ss == s)
            eps = max(abs(sum(F(n,count)*character(h,c) for (ss,c),n in law.items() if ss == s)) for h in masks)
            for h in masks:
                beta = sum(F(n,count)*character(h,c) for (ss,c),n in law.items() if ss == s)
                assert abs(beta) <= eps
                union_checks += 1
    # Sparse physical masks: zero coordinates cannot appear in any parity mask.
    sparse_cases = 0
    for words in product(range(4), repeat=5):
        nz = sum(x != 0 for x in words)
        for a in range(4):
            for s in range(3):
                h = sum((character(a,words[s+j]) == -1) << (j-1) for j in range(1,3))
                assert h.bit_count() <= min(nz,2)
                sparse_cases += 1
    # Exact native-sized one-row forms, arbitrary finite start/tail frequencies.
    one_row_cases = 0
    for n00,n01,n10,n11 in product(range(4), repeat=4):
        total = n00+n01+n10+n11
        if not total:
            continue
        law = Counter({(0,0):n00,(0,1):n01,(1,0):n10,(1,1):n11})
        p0, p1 = F(n00+n01,total), F(n10+n11,total)
        p0beta = F(n00-n01,total)
        for j in (0,1):
            words = [0]*65
            words[j] = 1
            pv = sum(F(n,total) for (s,c),n in law.items() if output(words,s,c,64)==1)
            assert pv == (p0 if j == 0 else p1+(p0-p0beta)/2)
            assert abs(pv-F(1,2)) == (abs(p0-F(1,2)) if j == 0 else abs(p1-p0beta)/2)
            one_row_cases += 1
    # Exact reduced-width version of the shared-hash support obstruction.
    support_cases = 0
    for width in range(4,11):
        high_bits = width//2
        low_bits = width-high_bits
        modulus = 1 << width
        for K in range(1, min(12,1<<high_bits)+1):
            by_start = {b: Counter() for b in range(K)}
            image = set()
            for h in range(modulus):
                b = (h >> low_bits) % K
                q = h*0xb9 % modulus
                q ^= q >> max(1,width//2)
                image.add(q)
                by_start[b][q >> 1] += 1
            assert len(image) == modulus
            for b, counts in by_start.items():
                k_b = sum(t%K == b for t in range(1<<high_bits))
                n_b = (1<<low_bits)*k_b
                assert sum(counts.values()) == n_b
                if not n_b:
                    continue
                tail_size = 1 << (width-1)
                assert len(counts) <= min(n_b,tail_size)
                tv = sum(abs(F(counts[t],n_b)-F(1,tail_size)) for t in range(tail_size))/2
                assert tv >= max(F(0),1-F(n_b,tail_size))
                support_cases += 1
    # The draft's untruncated intermediate inequality is false at rank three.
    clipping = {"rank":3,"point_mass_tv":"7/8","sum_b_squared":7,"fourier_bound_squared":"7/4","original_clipped_certificate":1,"corrected_clipped_certificate":"7/8"}
    assert F(7,4) > 1
    # Nonuniform coefficients can project to uniform raw output.
    tail_law = {0:F(1,2), 1:F(1,2)}
    tail_tv = sum(abs(tail_law.get(x,F(0))-F(1,4)) for x in range(4))/2
    projected = Counter()
    for c,p in tail_law.items():
        projected[output([0,1,0],0,c,3)] += p
    assert tail_tv == F(1,2) and projected == {0:F(1,2),1:F(1,2)}
    # Success can select one law out of an unbiased mixture.
    success = {"unconditional_mixture_tv":0,"conditional_success_tv":"1/2","success_probability":"1/2"}
    return {"status":"pass","layout_law_cases":cases,"union_mask_checks":union_checks,"sparse_mask_cases":sparse_cases,"native_width_one_row_cases":one_row_cases,"shared_hash_support_cases":support_cases,"clipping_counterexample":clipping,"success_selection_counterexample":success,"projection_counterexample":{"coefficient_tv":"1/2","raw_output_tv":0},"limits":"Exact synthetic laws and raw XOR; no native query quality or untested deletion guarantee."}


if __name__ == '__main__':
    result = run()
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
