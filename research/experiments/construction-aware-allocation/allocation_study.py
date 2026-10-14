"""Exact finite-law analysis, independently encoded pinned hash, and typed artifacts."""
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt
import struct

MASK = (1 << 64) - 1
FNV_OFFSET = 14695981039346656037
FNV_PRIME = 0x100000001b3


def remix(z):
    z = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) & MASK
    z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) & MASK
    return z ^ (z >> 31)


def hash_bytes(data, seed):
    for byte in data:
        seed = ((seed ^ byte) * FNV_PRIME) & MASK
    return remix(seed)


def seed_bank():
    return tuple(remix((0x9e3779b97f4a7c15 * (j + 1)) & MASK) for j in range(256))


def raw_hash(key, seed, mode):
    if mode not in (0, 1):
        raise ValueError('unsupported hash mode')
    base = hash_bytes(key.to_bytes(8, 'big'), FNV_OFFSET)
    mixed = hash_bytes(base.to_bytes(8, 'big'), seed)
    return (mixed & 127) if mode == 1 and mixed & 256 else (mixed & 255)


def decode(raw, k, e):
    if not 1 <= k < e <= 256 or not 0 <= raw < 256:
        raise ValueError('invalid decoder range or raw token')
    return 0 if raw < k else (1 if raw < e else None)


@dataclass(frozen=True)
class Artifact:
    mode: int
    e: int
    k: int
    seed: int

    def pack(self):
        decode(0, self.k, self.e)
        if self.mode not in (0, 1):
            raise ValueError('unsupported hash mode')
        return struct.pack('>BBBBHHQ', 1, 8, self.mode, 0, self.e, self.k, self.seed)

    @classmethod
    def unpack(cls, data):
        version, width, mode, reserved, e, k, seed = struct.unpack('>BBBBHHQ', data)
        if (version, width, reserved) != (1, 8, 0):
            raise ValueError('unsupported artifact header')
        result = cls(mode, e, k, seed)
        result.pack()
        return result


def bayes_accuracy(p, q, pi=Fraction(1, 2)):
    if len(p) != 2 or len(q) != 4 or sum(p) != 1 or sum(q) != 1 or min(*p, *q) < 0:
        raise ValueError('invalid binary probability law')
    return 1 - min(pi*p[0], (1-pi)*q[0]) - min(pi*p[1], (1-pi)*q[3])


def likelihood_accuracy(p, q, pi=Fraction(1, 2)):
    # All four observable tuples; diagonal member law and calibrated joint Q.
    members = (p[0], Fraction(0), Fraction(0), p[1])
    return sum(max(pi*m, (1-pi)*n) for m, n in zip(members, q))


def round_positive(quotas, total):
    if total < len(quotas) or any(x <= 0 for x in quotas) or sum(quotas) != total:
        raise ValueError('positive quotas must sum to total and support all labels')
    floors = [int(x) for x in quotas]
    remainder_order = sorted(range(len(quotas)), key=lambda i: (-(quotas[i]-floors[i]), i))
    for i in remainder_order[:total-sum(floors)]:
        floors[i] += 1
    # Positivity repair takes from the largest allocation, later labels on ties.
    for i, amount in enumerate(floors):
        if amount == 0:
            donor = max(range(len(floors)), key=lambda j: (floors[j], j))
            floors[donor] -= 1
            floors[i] = 1
    return tuple(floors)


def project(k, feasible):
    return min(feasible, key=lambda x: (abs(k-x), x)) if feasible else None


def capped_work(b, cap):
    if not 0 <= b <= 1 or cap < 1:
        raise ValueError('invalid success probability or cap')
    q = 1-b
    success = 1-q**cap
    mean = sum(q**j for j in range(cap))
    conditioned = sum((j+1)*b*q**j for j in range(cap))/success if success else None
    return {'success_probability': success, 'mean_attempts': mean, 'success_conditioned_attempts': conditioned}


def ideal_success(k, e, n):
    return Fraction(k, e)**n[0] * Fraction(e-k, e)**n[1]


def ideal_accuracy(k, e, p):
    alpha = Fraction(k, e)
    q = (alpha**2, alpha*(1-alpha), alpha*(1-alpha), (1-alpha)**2)
    return bayes_accuracy(p, q)


def ideal_exhaustive_optimum(e, p, n, floor):
    feasible = [k for k in range(1, e) if ideal_success(k, e, n) >= floor]
    return min(feasible, key=lambda k: (ideal_accuracy(k, e, p), k)) if feasible else None


def ideal_interval(e, n, floor):
    """Exact log-concave product interval, using O(log E) comparisons.

    These ideal helpers use full raw range R=E. Rejection E<R is a separate
    native control and must not substitute E for the raw alphabet size.
    """
    if e < 2 or min(n) < 1 or floor < 0:
        raise ValueError('invalid ideal full-range problem')
    peak_floor = e*n[0]//sum(n)
    peaks = sorted({max(1, min(e-1, x)) for x in (peak_floor, peak_floor+1)})
    comparisons = len(peaks)
    peak = max(peaks, key=lambda k: (ideal_success(k,e,n), -k))
    comparisons += 1
    if ideal_success(peak,e,n) < floor:
        return None, None, comparisons
    left, right = 1, peak
    while left < right:
        middle = (left+right)//2
        comparisons += 1
        if ideal_success(middle,e,n) >= floor:
            right = middle
        else:
            left = middle+1
    lo = left
    left, right = peak, e-1
    while left < right:
        middle = (left+right+1)//2
        comparisons += 1
        if ideal_success(middle,e,n) >= floor:
            left = middle
        else:
            right = middle-1
    return lo, left, comparisons


def ideal_candidates(e, p, n, floor):
    lo, hi, _ = ideal_interval(e,n,floor)
    if lo is None:
        return []
    lower0 = isqrt(p[0].numerator*e*e // p[0].denominator)
    lower1 = isqrt(p[1].numerator*e*e // p[1].denominator)
    return sorted({max(lo, min(hi, x)) for x in (lo, hi, lower0, lower0+1, e-lower1-1, e-lower1)})


def ideal_candidate_optimum(e, p, n, floor):
    candidates = ideal_candidates(e, p, n, floor)
    return min(candidates, key=lambda k: (ideal_accuracy(k, e, p), k)) if candidates else None


def continuous_relaxation(e, p):
    # Balanced membership prior, scenario-specific member label prior.
    with localcontext() as context:
        context.prec = 80
        maximum = max(p)
        root = (Decimal(maximum.numerator)/Decimal(maximum.denominator)).sqrt()
        alpha = 1-root if p[0] <= p[1] else root
        quotas = (Fraction(alpha*e), Fraction((1-alpha)*e))
        # Form the second quota by complement to avoid Decimal rounding drift.
        quotas = (quotas[0], e-quotas[0])
        lower = 1-(Decimal(maximum.numerator)/Decimal(maximum.denominator)+(1-root)**2)/2
        return {'alpha0_decimal': str(alpha), 'lower_bound_decimal': str(lower), 'rounded': round_positive(quotas, e)[0]}


def fraction_record(value):
    return None if value is None else {'numerator': value.numerator, 'denominator': value.denominator, 'value': float(value)}
