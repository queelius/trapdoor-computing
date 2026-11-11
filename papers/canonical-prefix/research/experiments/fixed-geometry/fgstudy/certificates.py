"""Two coefficient-side certificates and standard signed Fourier evaluation."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

from .coefficients import CoefficientBank, affine_indicator

LEAVES = ('0', '10', '110', '111')


def span(words):
    generated = {0}
    for word in words:
        if not isinstance(word, int) or not 0 <= word < 1 << 32:
            raise ValueError('uint32 words required')
        if word not in generated:
            generated |= {value ^ word for value in generated}
        if len(generated) > 8:
            raise ValueError('declared study requires rank at most three')
    return tuple(sorted(generated))


def decode(word):
    for leaf in LEAVES:
        if all(((word >> (31 - index)) & 1) == int(bit) for index, bit in enumerate(leaf)):
            return leaf
    raise AssertionError('complete prefix partition failed')


def decoded(law):
    result = {leaf: F(0) for leaf in LEAVES}
    for word, mass in law.items():
        result[decode(word)] += mass
    return result


def tv(left, right):
    return sum((abs(left.get(key, 0) - right.get(key, 0))
                for key in left.keys() | right.keys()), F(0)) / 2


def sqrt_upper(square, scale=10**12):
    if square < 0:
        raise ValueError('nonnegative square required')
    ceiling = (square.numerator * scale * scale + square.denominator - 1) // square.denominator
    root = isqrt(ceiling)
    if root * root < ceiling:
        root += 1
    return F(root, scale)


def functionals(space):
    coordinates = {0: 0}
    dimension = 0
    for word in space:
        if word not in coordinates:
            coordinates.update({value ^ word: coordinate ^ (1 << dimension)
                                for value, coordinate in list(coordinates.items())})
            dimension += 1
    return [{word: (coordinate & functional).bit_count() & 1
             for word, coordinate in coordinates.items()}
            for functional in range(1, 1 << dimension)]


def prefix_table(words):
    table = []
    for start in range(len(words) - 63):
        local = {}
        masks = {}
        for index in range(3):
            bit = 31 - index
            masks[bit] = sum(((words[start + tail] >> bit) & 1) << (tail - 1)
                             for tail in range(1, 64))
        for leaf in LEAVES:
            constraints = tuple((masks[31 - index], int(value) ^ ((words[start] >> (31 - index)) & 1))
                                for index, value in enumerate(leaf))
            local[leaf] = affine_indicator(constraints)
        table.append(local)
    return tuple(table)


@dataclass(frozen=True)
class Certificate:
    mapper: object
    words: tuple
    rhs: tuple
    ideal: dict
    raw_ideal: dict
    raw_bound: F
    decoder_bound: F
    parity_bound: F
    mixed_bound: F
    parity_energy: F
    residual_energy: F
    geometry_tv: F
    parities: tuple
    coefficients: tuple
    raw_mixture: dict
    decoder_mixture: dict


def certify(words, rhs, bank):
    """No output-law argument exists at the certificate construction boundary."""
    if not isinstance(bank, CoefficientBank):
        raise TypeError('typed coefficient bank required')
    words, rhs = tuple(words), tuple(rhs)
    if len(words) != bank.mapper.rows or span(words) != span(rhs):
        raise ValueError('physical geometry or logical/physical span mismatch')
    space = span(rhs)
    uniform = {word: F(1, len(space)) for word in space}
    mixture = {word: F(0) for word in space}
    for start in range(len(bank.counts)):
        weight = bank.weight(start)
        if not weight:
            continue
        tail = span(words[start + 1:start + 64])
        for word in tail:
            mixture[words[start] ^ word] += weight / len(tail)
    parities = []
    for functional in functionals(space):
        geometry = F(0)
        residual = F(0)
        masks = []
        for start in range(len(bank.counts)):
            if not bank.counts[start]:
                continue
            mask = sum(functional[words[start + index]] << (index - 1)
                       for index in range(1, 64))
            sign = 1 - 2 * functional[words[start]]
            masks.append((start, mask, sign))
            if mask:
                residual += abs(bank.j(start, mask))
            else:
                geometry += sign * bank.weight(start)
        envelope = min(F(1), abs(geometry) + residual)
        parities.append({'functional': functional, 'g': geometry, 'R': residual,
                         'B': envelope, 'masks': tuple(masks)})
    energy = sum((p['B'] ** 2 for p in parities), F(0))
    residual_energy = sum((p['R'] ** 2 for p in parities), F(0))
    ceiling = 1 - F(1, len(space))
    parity_bound = min(ceiling, sqrt_upper(energy) / 2)
    geometry_tv = tv(mixture, uniform)
    mixed = min(ceiling, geometry_tv + sqrt_upper(residual_energy) / 2)
    raw_bound = min(parity_bound, mixed)
    decoder_envelope = F(0)
    for leaf in LEAVES:
        for parity in parities:
            coefficient = sum(1 - 2 * parity['functional'][word]
                              for word in space if decode(word) == leaf) / F(len(space))
            decoder_envelope += abs(coefficient) * parity['B'] / 2
    return Certificate(bank.mapper, words, rhs, decoded(uniform), uniform, raw_bound,
                       min(raw_bound, decoder_envelope), parity_bound, mixed, energy,
                       residual_energy, geometry_tv, tuple(parities), prefix_table(words), mixture, decoded(mixture))


@dataclass(frozen=True)
class TransferCertificate:
    shared_mapper: bool
    approach_a: F
    leaf_bound: F | None
    subset_bound: F | None
    bound: F
    geometry: dict
    differences: tuple


def coupled(before, after, bank_before, bank_after):
    if before.mapper != bank_before.mapper or after.mapper != bank_after.mapper:
        raise ValueError('certificate/bank mapper mismatch')
    approach_a = min(F(1), before.decoder_bound + after.decoder_bound)
    if before.mapper != after.mapper:
        return TransferCertificate(False, approach_a, None, None, approach_a, {}, ())
    differences = []
    geometry = {leaf: before.ideal[leaf] - after.ideal[leaf] for leaf in LEAVES}
    residual = {leaf: F(0) for leaf in LEAVES}
    for start, (left, right) in enumerate(zip(before.coefficients, after.coefficients)):
        local = {}
        for leaf in LEAVES:
            delta = {mask: right[leaf].get(mask, 0) - left[leaf].get(mask, 0)
                     for mask in left[leaf].keys() | right[leaf].keys()}
            delta = {mask: coefficient for mask, coefficient in delta.items() if coefficient}
            local[leaf] = delta
            geometry[leaf] += delta.get(0, 0) * bank_after.weight(start)
            for mask, coefficient in delta.items():
                if mask:
                    residual[leaf] += abs(coefficient) * abs(bank_after.j(start, mask))
        differences.append(local)
    leaf_bound = min(F(1), sum(abs(geometry[leaf]) + residual[leaf] for leaf in LEAVES) / 2)
    # Every complement pair has exactly one subset containing the first leaf.
    events = [(LEAVES[0],) + rest for size in range(3)
              for rest in combinations(LEAVES[1:], size)]
    subset_bound = F(0)
    for event in events:
        envelope = abs(sum(geometry[leaf] for leaf in event))
        for start, local in enumerate(differences):
            masks = set().union(*(local[leaf].keys() for leaf in event))
            for mask in masks:
                if mask:
                    coefficient = sum(local[leaf].get(mask, 0) for leaf in event)
                    if coefficient:
                        envelope += abs(coefficient) * abs(bank_after.j(start, mask))
        subset_bound = max(subset_bound, min(F(1), envelope))
    return TransferCertificate(True, approach_a, leaf_bound, subset_bound,
                               min(approach_a, leaf_bound, subset_bound), geometry,
                               tuple(differences))


def exact_decoded(certificate, bank):
    """Standard signed Fourier reconstruction with the same cache privileges."""
    if certificate.mapper != bank.mapper:
        raise ValueError('certificate/bank mapper mismatch')
    result = {leaf: F(0) for leaf in LEAVES}
    for start, local in enumerate(certificate.coefficients):
        for leaf in LEAVES:
            result[leaf] += sum((coefficient * bank.j(start, mask)
                                 for mask, coefficient in local[leaf].items()), F(0))
    if any(value < 0 for value in result.values()) or sum(result.values()) != 1:
        raise AssertionError('Fourier reconstruction is not a probability law')
    return result
