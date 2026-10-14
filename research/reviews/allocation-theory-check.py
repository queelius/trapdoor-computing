"""Independent exact checks for the binary allocation derivation.

This checker imports no experiment implementation. It enumerates all allocations
in each bounded problem and compares the elementary candidate reduction.
"""
from fractions import Fraction as F
from itertools import product
import json


def feasible_interval(total, counts, minimum_product):
    """Product floor is integer: prod(k_i**n_i) >= minimum_product."""
    if total < 2:
        return None
    a, b = counts
    value = lambda k: k**a * (total-k)**b
    center = total*a // (a+b)
    peak = max({max(1, min(total-1, center)),
                max(1, min(total-1, center+1))}, key=value)
    if value(peak) < minimum_product:
        return None
    lo, hi = 1, peak
    while lo < hi:
        mid = (lo+hi)//2
        if value(mid) >= minimum_product:
            hi = mid
        else:
            lo = mid+1
    left = lo
    lo, hi = peak, total-1
    while lo < hi:
        mid = (lo+hi+1)//2
        if value(mid) >= minimum_product:
            lo = mid
        else:
            hi = mid-1
    return left, lo


def first_true(left, right, predicate):
    """First true integer, or right+1, for a nondecreasing Boolean predicate."""
    lo, hi = left, right+1
    while lo < hi:
        mid = (lo+hi)//2
        if predicate(mid):
            hi = mid
        else:
            lo = mid+1
    return lo


def candidate_solution(range_size, total, counts, floor, p, pi, repetitions):
    threshold = floor * range_size**sum(counts)
    minimum_product = -(-threshold.numerator // threshold.denominator)
    interval = feasible_interval(total, counts, minimum_product)
    if interval is None:
        return None, (), interval
    left, right = interval
    first = first_true(left, right, lambda k:
        (1-pi)*k**repetitions >= pi*p*range_size**repetitions)
    second = first_true(left, right, lambda k:
        (1-pi)*(total-k)**repetitions <= pi*(1-p)*range_size**repetitions)
    candidates = tuple(sorted(k for k in {left, right, first-1, first, second-1, second}
                              if left <= k <= right))
    score = lambda k: sum((min(pi*mass, (1-pi)*F(size, range_size)**repetitions)
                          for mass, size in ((p,k), (1-p,total-k))), F(0))
    return max(score(k) for k in candidates), candidates, interval


def exhaustive(range_size, total, counts, floor, p, pi, repetitions):
    rows = []
    for k in range(1, total):
        build = F(k,range_size)**counts[0] * F(total-k,range_size)**counts[1]
        if build >= floor:
            overlap = min(pi*p, (1-pi)*F(k,range_size)**repetitions)
            overlap += min(pi*(1-p), (1-pi)*F(total-k,range_size)**repetitions)
            rows.append((overlap,k,build))
    return rows


def check_binary_grid():
    cases = allocations = 0
    for width in range(1,9):
        size = 2**width
        totals = sorted({2, size, max(2,size-1), max(2,3*size//4)})
        for total, counts, floor, p, pi, repetitions in product(
            totals, ((1,1),(1,3),(3,1),(2,2)),
            (F(0),F(1,64),F(1,16),F(1,4)),
            (F(1,4),F(1,2),F(3,4)), (F(1,4),F(1,2),F(3,4)), (1,2,3)):
            predicted,candidates,interval = candidate_solution(size,total,counts,floor,p,pi,repetitions)
            rows = exhaustive(size,total,counts,floor,p,pi,repetitions)
            expected = max((row[0] for row in rows), default=None)
            assert predicted == expected, (width,total,counts,floor,p,pi,repetitions)
            assert bool(rows) == bool(interval)
            if rows:
                assert [r[1] for r in rows] == list(range(interval[0],interval[1]+1))
            assert len(candidates) <= 6
            cases += 1
            allocations += total-1
    # Endpoint priors and rational thresholds immediately above attainable products.
    for pi, floor in product((F(0),F(1)), (F(1,4), F(1,4)+F(1,10**30))):
        predicted,_,_ = candidate_solution(16,16,(1,1),floor,F(1,2),pi,2)
        rows = exhaustive(16,16,(1,1),floor,F(1,2),pi,2)
        assert predicted == max((r[0] for r in rows), default=None)
        cases += 1
        allocations += 15
    return {"problems":cases,"allocations_checked":allocations,"mismatches":0}


def bayes(pi, member, nonmember):
    return sum(max(pi*member.get(z,F(0)), (1-pi)*nonmember.get(z,F(0)))
               for z in member.keys() | nonmember.keys())


def check_controls():
    member = {(0,0):F(1,2),(1,1):F(1,2)}
    independent = {(a,b):F(1,4) for a,b in product(range(2), repeat=2)}
    shared = {(0,0):F(1,2),(1,1):F(1,2)}
    # Independent artifacts can retain deterministic common-key strata.
    assert bayes(F(1,2),member,independent) == F(3,4)
    assert bayes(F(1,2),member,shared) == F(1,2)
    # Every candidate's two key outputs are uniform marginally; conditioning on
    # correct training label makes the nonmember output deterministically zero.
    candidates = ((0,0),(1,1))
    selected = [row for row in candidates if row[0] == 0]
    assert [row[1] for row in selected] == [0]
    # One-query empirical laws under ideal random functions: averaging Bayes
    # after revealing the artifact differs from Bayes after averaging laws.
    artifact_average = sum(bayes(F(1,2),member,{z:F(1)}) for z in independent)/4
    assert artifact_average == F(7,8)
    assert bayes(F(1,2),member,independent) == F(3,4)
    # Finite enumeration: q successes in S seeds; all orderings with cap L.
    from itertools import permutations
    S,q,L = 4,2,2
    runs = list(permutations(range(S)))
    stopped = [next((i+1 for i,s in enumerate(order[:L]) if s<q), L) for order in runs]
    successes = sum(any(s<q for s in order[:L]) for order in runs)
    assert F(sum(stopped),len(runs)) == F(3,2)
    assert F(successes,len(runs)) == F(5,6)
    return {"independent_accuracy":"3/4", "shared_key_stratum_accuracy":"1/2",
            "mean_fixed_one_key_accuracy":"7/8", "mixture_accuracy":"3/4",
            "without_replacement_cap2_success":"5/6", "without_replacement_mean_work":"3/2"}


def check_finite_banks():
    # Each row holds raw words at one training key per label and two nonmembers.
    seed_types = [(a,b,(a+1)%4,(b+2)%4) for a,b in product(range(4),repeat=2)]
    checked = 0
    member = {(0,0):F(1,2),(1,1):F(1,2)}
    for bank in product(seed_types, repeat=2):
        coverage = [0]*5
        for a,b,_,_ in bank:
            left,right = max(1,a+1),min(3,b)
            if left <= right:
                coverage[left] += 1
                coverage[right+1] -= 1
        count = 0
        for k in range(1,4):
            count += coverage[k]
            successful = [row for row in bank if row[0]<k<=row[1]]
            assert count == len(successful)
            if not count:
                checked += 1
                continue
            decode = lambda v: int(v>=k)
            mixture = {z:F(0) for z in product(range(2),repeat=2)}
            risks = []
            for a,b in product(successful,repeat=2):
                law = {z:F(0) for z in mixture}
                for x in (2,3):
                    law[(decode(a[x]),decode(b[x]))] += F(1,2)
                risks.append(bayes(F(1,2),member,law))
                for z,mass in law.items():
                    mixture[z] += mass/F(count**2)
            for y in range(2):
                eta = [F(sum(decode(row[x])==y for row in successful),count)
                       for x in (2,3)]
                diagonal = sum(v*v for v in eta)/2
                marginal = sum(eta)/2
                variance = sum((v-marginal)**2 for v in eta)/2
                assert mixture[(y,y)] == diagonal
                assert diagonal-marginal**2 == variance
            assert sum(risks)/len(risks) >= bayes(F(1,2),member,mixture)
            checked += 1
    assert [k for k in range(1,4)
            if sum(a<k<=b for a,b in ((0,1),(2,3))) >= 1] == [1,3]
    return {"bank_allocation_cases":checked,"mismatches":0,
            "disconnected_feasible_witness":[1,3]}


def frozen_scenarios():
    results = []
    for p,counts in ((F(1,2),(1,1)),(F(3,4),(1,1)),(F(3,4),(1,3))):
        rows = exhaustive(256,256,counts,F(1,16),p,F(1,2),2)
        best = max(r[0] for r in rows)
        results.append({"p":[str(p),str(1-p)],"n":counts,"feasible":len(rows),
            "accuracy":str(1-best),"optima":[{"k":[k,256-k],"B":str(b)}
                for score,k,b in rows if score == best]})
    return results


if __name__ == "__main__":
    print(json.dumps({"binary_grid":check_binary_grid(), "controls":check_controls(),
                      "finite_banks":check_finite_banks(), "frozen_scenarios":frozen_scenarios()}, indent=2))
