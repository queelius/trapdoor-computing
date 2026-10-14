"""Reusable coefficient-only bit-sliced parity bank and affine indicators."""
from dataclasses import dataclass
from fractions import Fraction
import sys


@dataclass(frozen=True)
class Mapper:
    seed: int
    rows: int
    query_law: str
    pin: str

    def __post_init__(self):
        if not isinstance(self.seed, int) or not 0 <= self.seed < 1 << 64:
            raise ValueError('uint64 actual seed required')
        if not isinstance(self.rows, int) or not 64 <= self.rows <= 1000000:
            raise ValueError('invalid physical geometry')
        if not self.query_law or not self.pin:
            raise ValueError('query law and pinned formula identity required')


def affine_indicator(constraints):
    """Fourier coefficients of an affine system; no independent-row assumption."""
    pivots = {}
    for mask, rhs in constraints:
        if not isinstance(mask, int) or not 0 <= mask < 1 << 63 or rhs not in (0, 1):
            raise ValueError('invalid binary affine constraint')
        while mask:
            bit = mask.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = (mask, rhs)
                break
            other, target = pivots[bit]
            mask ^= other
            rhs ^= target
        else:
            if rhs:
                return {}
    phases = {0: 0}
    for mask, rhs in pivots.values():
        phases.update({old ^ mask: phase ^ rhs for old, phase in list(phases.items())})
    scale = Fraction(1, 1 << len(pivots))
    return {mask: scale * (1 - 2 * phase) for mask, phase in phases.items()}


class CoefficientBank:
    """J_s(h) from literal native coefficients, never from artifact outputs.

    A bank owns one mapper identity. The cache key includes that identity even
    though each bank is already isolated. Bit positions enumerate queries local
    to a start, so XOR/popcount never mixes starts or divides by zero weight.
    """
    def __init__(self, mapper, features):
        if not isinstance(mapper, Mapper):
            raise TypeError('typed Mapper required')
        self.mapper = mapper
        self.features = tuple(features)
        if not self.features:
            raise ValueError('nonempty finite query law required')
        grouped = [[] for _ in range(mapper.rows - 63)]
        for start, coefficient in self.features:
            if not isinstance(start, int) or not 0 <= start < len(grouped):
                raise ValueError('invalid query start')
            if not isinstance(coefficient, int) or not 0 <= coefficient < 1 << 64 or not coefficient & 1:
                raise ValueError('uint64 forced-head coefficient required')
            grouped[start].append(coefficient >> 1)
        self.counts = tuple(len(values) for values in grouped)
        # Byte arrays avoid repeatedly reallocating large ints during preprocessing.
        planes = []
        for values in grouped:
            width = (len(values) + 7) // 8
            local = [bytearray(width) for _ in range(63)]
            for index, coefficient in enumerate(values):
                byte, bit = divmod(index, 8)
                while coefficient:
                    coordinate = (coefficient & -coefficient).bit_length() - 1
                    local[coordinate][byte] |= 1 << bit
                    coefficient &= coefficient - 1
            planes.append(tuple(int.from_bytes(bits, 'little') for bits in local))
        self.planes = tuple(planes)
        self.cache = {}
        self.work = {'feature_count': len(features), 'bitplanes': len(grouped) * 63,
                     'plane_bit_updates': sum((c >> 1).bit_count() for s, c in features),
                     'cache_hits': 0, 'cache_misses': 0, 'bitplane_xors': 0,
                     'popcounts': 0, 'cache_bytes': 0}
        self.work['resident_bytes'] = self.memory_bytes()
        grouped_bytes = sum(sys.getsizeof(values) + sum(sys.getsizeof(value) for value in values)
                            for values in grouped)
        transient_planes = max((63 * (((len(values) + 7) // 8) + sys.getsizeof(bytearray()))
                                for values in grouped), default=0)
        self.work['preprocessing_peak_bytes_estimate'] = self.memory_bytes() + grouped_bytes + transient_planes

    @property
    def size(self):
        return len(self.features)

    def weight(self, start):
        return Fraction(self.counts[start], self.size)

    def j(self, start, mask):
        if not isinstance(start, int) or not 0 <= start < len(self.counts):
            raise ValueError('invalid parity start')
        if not isinstance(mask, int) or not 0 <= mask < 1 << 63:
            raise ValueError('invalid tail mask')
        key = (self.mapper, start, mask)
        if key in self.cache:
            self.work['cache_hits'] += 1
            return self.cache[key]
        self.work['cache_misses'] += 1
        parity = 0
        remaining = mask
        while remaining:
            coordinate = (remaining & -remaining).bit_length() - 1
            parity ^= self.planes[start][coordinate]
            self.work['bitplane_xors'] += 1
            remaining &= remaining - 1
        negative = parity.bit_count()
        self.work['popcounts'] += 1
        result = Fraction(self.counts[start] - 2 * negative, self.size)
        self.cache[key] = result
        self.work['cache_bytes'] += sys.getsizeof(key) + sys.getsizeof(mask) + sys.getsizeof(result)
        return result

    def memory_bytes(self):
        return (sys.getsizeof(self.features)
                + sum(sys.getsizeof(pair) + sum(sys.getsizeof(x) for x in pair) for pair in self.features)
                + sys.getsizeof(self.planes)
                + sum(sys.getsizeof(p) + sum(sys.getsizeof(x) for x in p) for p in self.planes)
                + sys.getsizeof(self.cache)
                + sum(sys.getsizeof(k) + sys.getsizeof(v) + sys.getsizeof(v.numerator) + sys.getsizeof(v.denominator) + sys.getsizeof(k[2]) for k, v in self.cache.items()))
