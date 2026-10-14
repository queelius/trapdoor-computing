"""Second-review exact checks. No imports from theory or experiment implementation."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json


def accuracy(member, nonmember, pi):
    return sum((max(pi * member.get(z, 0), (1-pi) * nonmember.get(z, 0))
                for z in member.keys() | nonmember.keys()), F(0))


def cap_checks():
    cases = 0
    for size in range(1, 5):
        for successful in range(size + 1):
            for cap in range(1, 5):
                work = 0
                accepted = Counter()
                success_work = 0
                streams = size**cap
                for stream in product(range(size), repeat=cap):
                    for step, seed in enumerate(stream, 1):
                        if seed < successful:
                            accepted[seed] += 1
                            success_work += step
                            break
                    work += step
                rho = F(successful, size)
                if successful:
                    success = 1-(1-rho)**cap
                    assert F(sum(accepted.values()), streams) == success
                    assert F(work, streams) == success/rho
                    expected_conditional = (1-(cap+1)*(1-rho)**cap
                                            + cap*(1-rho)**(cap+1))/(rho*success)
                    assert F(success_work, sum(accepted.values())) == expected_conditional
                    assert len(set(accepted.values())) == 1
                else:
                    assert not accepted and work == cap*streams
                cases += 1
    return {"exhaustive_stream_models": cases, "mismatches": 0}


def bank_checks():
    size = 3
    # Complete set of raw functions on two training keys and two common queries.
    functions = tuple(product(range(size), repeat=4))
    cases = successful_cases = strict_jensen = 0
    for bank in product(functions, repeat=2):
        for end in (2, 3):
            cover = [0] * (end + 1)
            for row in bank:
                left, right = max(1, row[0]+1), min(end-1, row[1])
                if row[1] < end and left <= right:
                    cover[left] += 1
                    cover[right+1] -= 1
            running = 0
            for k in range(1, end):
                def decode(raw):
                    return 0 if raw < k else 1 if raw < end else None
                selected = tuple(row for row in bank
                                 if decode(row[0]) == 0 and decode(row[1]) == 1)
                running += cover[k]
                assert running == len(selected)
                cases += 1
                if not selected:
                    continue
                successful_cases += 1
                laws = []
                average = Counter()
                for left, right in product(selected, repeat=2):
                    joint = Counter((decode(left[x]), decode(right[x])) for x in (2, 3))
                    law = {z: F(n, 2) for z, n in joint.items()}
                    laws.append(law)
                    for z, probability in law.items():
                        average[z] += probability / len(selected)**2
                for y in (0, 1, None):
                    eta = [F(sum(decode(row[x]) == y for row in selected), len(selected))
                           for x in (2, 3)]
                    diagonal = sum(v*v for v in eta)/2
                    marginal = sum(eta)/2
                    assert average[(y, y)] == diagonal
                    assert diagonal - marginal*marginal == sum((v-marginal)**2 for v in eta)/2
                for p, pi in ((F(1,2), F(1,2)), (F(3,4), F(1,2)), (F(1,3), F(2,3))):
                    member = {(0,0): p, (1,1): 1-p}
                    fixed_scores = [accuracy(member, law, pi) for law in laws]
                    for law, score in zip(laws, fixed_scores):
                        assert score == 1-min(pi*p, (1-pi)*law.get((0,0), 0))-min(pi*(1-p), (1-pi)*law.get((1,1), 0))
                    mean = sum(fixed_scores)/len(laws)
                    pooled = accuracy(member, dict(average), pi)
                    assert mean >= pooled
                    strict_jensen += mean > pooled
    return {"bank_allocation_cases": cases, "positive_cases": successful_cases,
            "strict_mean_over_pooled_cases": strict_jensen, "mismatches": 0}


def candidate_checks():
    # Independent characterization: partition the integer interval into cap-status
    # runs, then retain each run's endpoints. This checks the geometric proof;
    # the author's checker separately checks its logarithmic search algorithm.
    cases = 0
    for size in range(2, 14):
        for end in sorted({2, size, max(2, size-1)}):
            for n0, n1 in ((1,1), (1,3), (3,1), (2,5)):
                products = {k: k**n0*(end-k)**n1 for k in range(1, end)}
                peak = max(products.values())
                for threshold in (0, 1, peak//2, peak, peak+1):
                    feasible = [k for k,v in products.items() if v >= threshold]
                    if feasible:
                        assert feasible == list(range(feasible[0], feasible[-1]+1))
                    for p, pi, t in product((F(0),F(1,4),F(1,2),F(3,4),F(1)), (F(0),F(1,3),F(1,2),F(1)), (1,2,5)):
                        if not feasible:
                            continue
                        def state(k):
                            return ((1-pi)*F(k,size)**t >= pi*p,
                                    (1-pi)*F(end-k,size)**t <= pi*(1-p))
                        candidates = {feasible[0], feasible[-1]}
                        for previous, current in zip(feasible, feasible[1:]):
                            if state(previous) != state(current):
                                candidates.update((previous,current))
                        assert len(candidates) <= 6
                        def score(k):
                            return min(pi*p, (1-pi)*F(k,size)**t) + min(pi*(1-p), (1-pi)*F(end-k,size)**t)
                        assert max(map(score, feasible)) == max(map(score, candidates))
                        cases += 1
    return {"nonempty_problems": cases, "mismatches": 0}


def witnesses():
    member = {(0,0): F(1,2), (1,1): F(1,2)}
    independent = {z:F(1,4) for z in product((0,1), repeat=2)}
    fixed = sum(accuracy(member,{z:F(1)},F(1,2)) for z in independent)/4
    pooled = accuracy(member, independent, F(1,2))
    assert (fixed, pooled) == (F(7,8), F(3,4))
    assert accuracy(member,member,F(1,2)) == F(1,2)
    # All bank pairs include self-pairs. In this deterministic two-seed witness,
    # excluding equal seed indices changes accuracy from 7/8 to 1.
    self_included = sum(accuracy(member,{(a,b):F(1)},F(1,2))
                        for a,b in product((0,1),repeat=2))/4
    distinct_only = sum(accuracy(member,{(a,b):F(1)},F(1,2))
                        for a,b in ((0,1),(1,0)))/2
    assert distinct_only > self_included
    return {"one_key_mean":str(fixed), "one_key_pooled":str(pooled),
            "including_self_pairs":str(self_included), "distinct_only":str(distinct_only),
            "feasible_pair_availability_floor":float((1-F(15,16)**128)**2)}


if __name__ == '__main__':
    print(json.dumps({"cap":cap_checks(), "finite_bank":bank_checks(),
                      "candidate_geometry":candidate_checks(), "witnesses":witnesses()}, indent=2))
