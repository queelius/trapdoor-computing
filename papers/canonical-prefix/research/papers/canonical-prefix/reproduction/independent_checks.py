"""Exact exploratory checks accompanying prospectus-canonical-realizability.md.

Temporary research artifact, 2026-10-13. No repository code is imported.
Coordinate zero is the low bit; printed words put that coordinate first.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from random import Random


def add_basis(basis, vector):
    x = vector
    while x:
        pivot = x.bit_length() - 1
        if pivot not in basis:
            basis[pivot] = x
            return True
        x ^= basis[pivot]
    return False


@lru_cache(None)
def trees(depth):
    out = [((0, 0),)]
    if depth:
        for left in trees(depth - 1):
            for right in trees(depth - 1):
                out.append(tuple((p << 1, ell + 1) for p, ell in left)
                           + tuple(((p << 1) | 1, ell + 1) for p, ell in right))
    return tuple(out)


def subspaces(depth):
    spaces = {frozenset({0})}
    frontier = list(spaces)
    for space in frontier:
        for x in range(1 << depth):
            if x not in space:
                extended = space | frozenset(u ^ x for u in space)
                if extended not in spaces:
                    spaces.add(extended)
                    frontier.append(extended)
    return spaces


def decode(word, leaves):
    for prefix, length in leaves:
        if word & ((1 << length) - 1) == prefix:
            return prefix, length
    raise AssertionError('uncovered word')


def law(space, leaves):
    counts = Counter(decode(u, leaves) for u in space)
    return tuple(Fraction(counts[leaf], len(space)) for leaf in leaves)


def map_from_chosen(chosen):
    mapping = {0: 0}
    for original, canonical, _ in chosen:
        mapping.update({u ^ original: v ^ canonical
                        for u, v in list(mapping.items())})
    return mapping


def verify_map(mapping, leaves):
    assert all(decode(u, leaves) == decode(v, leaves)
               for u, v in mapping.items())
    image = set(mapping.values())
    assert len(mapping) % len(image) == 0
    assert law(mapping, leaves) == law(image, leaves)
    return image


def exhaustive_point_construct(space, leaves):
    elimination = {}
    chosen = []
    for u in sorted(space, key=lambda x: (-decode(x, leaves)[1], x)):
        if add_basis(elimination, u):
            prefix, length = decode(u, leaves)
            chosen.append((u, prefix, length))
    mapping = map_from_chosen(chosen)
    assert set(mapping) == set(space)
    return verify_map(mapping, leaves)


def solve(equations, dimension):
    rows = {}
    for row, rhs in equations:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in rows:
                rows[pivot] = row, rhs
                break
            existing, value = rows[pivot]
            row ^= existing
            rhs ^= value
        else:
            if rhs:
                return None

    def complete(x, inhomogeneous):
        for pivot in sorted(rows):
            row, rhs = rows[pivot]
            target = rhs if inhomogeneous else 0
            if ((row & x).bit_count() & 1) != target:
                x ^= 1 << pivot
        return x

    return (complete(0, True),
            [complete(1 << free, False)
             for free in range(dimension) if free not in rows])


def encode(seed, basis):
    word = 0
    for i, row in enumerate(basis):
        if seed >> i & 1:
            word ^= row
    return word


def polynomial_construct(basis, leaves, width):
    dimension = len(basis)
    elimination = {}
    chosen = []
    columns = [sum(((row >> j) & 1) << i for i, row in enumerate(basis))
               for j in range(width)]
    for prefix, length in sorted(leaves, key=lambda leaf: (-leaf[1], leaf[0])):
        solution = solve([(columns[j], (prefix >> j) & 1)
                          for j in range(length)], dimension)
        if solution is None:
            continue
        particular, kernel = solution
        for seed in [particular] + [particular ^ k for k in kernel]:
            word = encode(seed, basis)
            assert decode(word, leaves) == (prefix, length)
            if add_basis(elimination, word):
                chosen.append((word, prefix, length))
    assert len(chosen) == dimension
    mapping = map_from_chosen(chosen)
    assert len(mapping) == 1 << dimension
    image = verify_map(mapping, leaves)
    for j in range(width + 1):
        span_all = {}
        span_chosen = {}
        for word in mapping:
            if decode(word, leaves)[1] >= j:
                add_basis(span_all, word)
        for word, _, length in chosen:
            if length >= j:
                add_basis(span_chosen, word)
        assert len(span_all) == len(span_chosen)
    return image


def exact_small_checks():
    for depth in range(1, 5):
        all_trees = trees(depth)
        all_spaces = subspaces(depth)
        checked = reduced = 0
        for tree in all_trees:
            for space in all_spaces:
                image = exhaustive_point_construct(space, tree)
                checked += 1
                reduced += len(image) < len(space)
        print(dict(depth=depth, trees=len(all_trees), subspaces=len(all_spaces),
                   pairs_verified=checked, dimension_reduced_pairs=reduced))


def random_polynomial_checks():
    rng = Random(20261013)
    checked = reduced = max_leaves = 0
    for width in range(5, 13):
        for _ in range(64):
            leaves = [(0, 0)]
            target = rng.randint(2, min(1 << width, 90))
            while len(leaves) < target:
                eligible = [i for i, (_, ell) in enumerate(leaves) if ell < width]
                if not eligible:
                    break
                i = rng.choice(eligible)
                prefix, length = leaves.pop(i)
                leaves.extend([(prefix, length + 1),
                               (prefix | (1 << length), length + 1)])
            rank = rng.randint(0, min(width, 8))
            basis = []
            elimination = {}
            while len(basis) < rank:
                word = rng.randrange(1 << width)
                if add_basis(elimination, word):
                    basis.append(word)
            image = polynomial_construct(basis, leaves, width)
            checked += 1
            reduced += len(image) < 1 << rank
            max_leaves = max(max_leaves, len(leaves))
    print(dict(seed=20261013, random_cases=checked, depths='5..12',
               maximum_rank=8, maximum_leaves=max_leaves,
               dimension_reduced_cases=reduced))


def span(generators):
    space = {0}
    for generator in generators:
        space |= {u ^ generator for u in space}
    return space


def parse(word):
    return sum(int(bit) << j for j, bit in enumerate(word))


def obstruction_checks():
    leaves = [(parse(word), len(word)) for word in ('00', '01', '1')]
    arbitrary = law(span([parse('10'), parse('11')]), leaves)
    canonical = law(span([parse('10')]), leaves)
    assert arbitrary == (Fraction(1, 4), Fraction(1, 4), Fraction(1, 2))
    assert canonical == (Fraction(1, 2), Fraction(0), Fraction(1, 2))
    print(dict(fixed_label_arbitrary=list(map(str, arbitrary)),
               fixed_label_canonical=list(map(str, canonical))))
    words = ('00', '010', '011', '100', '101', '1100', '1101', '111')
    leaves = [(parse(word), len(word)) for word in words]
    original = span(map(parse, ('1000', '0110', '0101')))
    target = law(original, leaves)
    greedy = law(span(map(parse, ('1101', '1000', '0100'))), leaves)
    correct = law(span(map(parse, ('1101', '1000', '0110'))), leaves)
    assert target == correct
    assert target != greedy
    print(dict(target=list(map(str, target)), bad_greedy=list(map(str, greedy))))


if __name__ == '__main__':
    exact_small_checks()
    random_polynomial_checks()
    obstruction_checks()
