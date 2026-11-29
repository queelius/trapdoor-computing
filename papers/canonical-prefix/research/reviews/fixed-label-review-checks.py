"""Independent bounded review probes; no production or prior-check imports."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path
import random


def span(rows):
    points = frozenset({0})
    for row in rows:
        points = points | frozenset(x ^ row for x in points)
    return points


def rank(rows):
    return len(span(rows)).bit_length() - 1


def attainable(fibers):
    spaces = {frozenset({0})}
    for fiber in fibers:
        spaces = {space | frozenset(x ^ v for x in space)
                  for space in spaces for v in fiber}
    return spaces


def tree(rng, depth, word=0, length=0):
    if length == depth or rng.random() < 0.30:
        return [(word, length)]
    return (tree(rng, depth, word, length + 1)
            + tree(rng, depth, word | (1 << length), length + 1))


def fiber(points, leaf):
    word, length = leaf
    return frozenset(x for x in points if x & ((1 << length) - 1) == word)


def law(points, leaves):
    return tuple(Fraction(len(fiber(points, leaf)), len(points)) for leaf in leaves)


def prefix_condition(points, labels):
    if any(not fiber(points, leaf) for leaf in labels):
        return False
    if len(labels) < rank(points):
        return False
    return all(sum(n < ell for _, n in labels)
               + rank(w & ((1 << ell) - 1) for w, n in labels if n >= ell)
               >= rank(x & ((1 << ell) - 1) for x in points)
               for ell in {n for _, n in labels})


def law_condition(q, leaves, labels):
    mass = dict(zip(leaves, q))
    if any(not mass[a] for a in labels):
        return False
    k = max(p.denominator.bit_length() - 1 for p in q if p)
    return len(labels) >= k and all(
        sum(n < ell for _, n in labels)
        + rank(w & ((1 << ell) - 1) for w, n in labels if n >= ell)
        >= mass[(w0, ell)].denominator.bit_length() - 1
        for w0, ell in labels)


def main():
    rng = random.Random(13720261013)
    checks = Counter()
    for _ in range(400):
        ambient = 1 << rng.randrange(0, 7)
        witness = span(rng.randrange(ambient) for _ in range(rng.randrange(5)))
        fibers = [frozenset(x for x in witness if rng.random() < 0.4)
                  for _ in range(rng.randrange(6))]
        m = len(fibers)
        bound = min(m - len(js) + rank(x for j in js for x in fibers[j])
                    for size in range(m + 1) for js in combinations(range(m), size))
        spaces = attainable(fibers)
        assert (witness in spaces) == (all(fibers) and bound >= rank(witness))
        if all(fibers):
            assert max(map(rank, spaces)) == bound
        checks['arbitrary_set_rank_cases'] += 1

    for _ in range(400):
        depth = rng.randrange(0, 8)
        leaves = tree(rng, depth)
        witness = span(rng.randrange(1 << depth) for _ in range(rng.randrange(5)))
        labels = [rng.choice(leaves) for _ in range(rng.randrange(6))]
        fibers = [fiber(witness, leaf) for leaf in labels]
        assert (witness in attainable(fibers)) == prefix_condition(witness, labels)
        checks['supplied_prefix_cases'] += 1
        for size in range(1, len(labels) + 1):
            for js in combinations(range(len(labels)), size):
                if not all(fibers[j] for j in js):
                    continue
                ell = min(labels[j][1] for j in js)
                projected = rank(labels[j][0] & ((1 << ell) - 1) for j in js)
                rhs = rank(witness) - rank(x & ((1 << ell) - 1) for x in witness) + projected
                assert rank(x for j in js for x in fibers[j]) == rhs
                checks['prefix_union_identities'] += 1

    for _ in range(300):
        depth = rng.randrange(0, 5)
        leaves = tree(rng, depth)
        ambient = range(1 << depth)
        witness = span(rng.randrange(1 << depth) for _ in range(rng.randrange(6)))
        q = law(witness, leaves)
        labels = [rng.choice(leaves) for _ in range(rng.randrange(6))]
        spaces = attainable([fiber(ambient, leaf) for leaf in labels])
        assert any(law(space, leaves) == q for space in spaces) == law_condition(q, leaves, labels)
        checks['conditional_law_cases'] += 1

    for _ in range(150):
        depth = rng.randrange(0, 8)
        leaves = tree(rng, depth)
        rows = [rng.randrange(1 << depth) for _ in range(rng.randrange(10))]
        witness = span(rows)
        q = law(witness, leaves)
        h = max(n for (_, n), p in zip(leaves, q) if p)
        mask = (1 << h) - 1
        original_projection = frozenset(x & mask for x in witness)
        onset = None
        for deleted_bits in range(1 << len(rows)):
            survivors = span(row for i, row in enumerate(rows) if not (deleted_bits >> i) & 1)
            q2 = law(survivors, leaves)
            tv = sum(abs(a - b) for a, b in zip(q, q2)) / 2
            assert tv == sum(a for a, b in zip(q, q2) if a and not b)
            assert (tv == 0) == (frozenset(x & mask for x in survivors) == original_projection)
            if tv:
                onset = min(onset if onset is not None else len(rows), deleted_bits.bit_count())
            checks['deletion_cases'] += 1
        # Enumerate ambient linear functionals; duplicates do not affect minimum weight.
        weights = [sum(((row & mask & functional).bit_count() & 1) for row in rows)
                   for functional in range(1 << h)]
        minimum_weight = min((w for w in weights if w), default=None)
        assert onset == minimum_weight
        checks['onset_cases'] += 1

    parity_minima = {}
    for d in range(1, 5):
        candidates = range(1, 1 << d, 2)
        # Ordered products unnecessary: multisets cover every erasure behavior.
        for m in range(d, d + 3):
            robust = False
            for rows in combinations_with_replacement(candidates, m):
                if rank(rows) != d:
                    continue
                robust |= all(rank(rows[:i] + rows[i + 1:]) == d for i in range(m))
                checks['parity_spanning_multisets'] += 1
            if robust:
                parity_minima[d] = m
                break
        assert parity_minima[d] == d + (1 if d % 2 else 2)

    # Printed words in the text have their first coordinate in integer bit zero.
    leaves = [(1, 1), (0, 3), (2, 3), (4, 3), (6, 3)]
    q = law(span(range(8)), leaves)
    compression_optima = []
    for candidates in ((1, 3, 5, 7), (1, 3, 5)):
        losses = []
        for rows in combinations_with_replacement(candidates, 4):
            if rank(rows) != 3:
                continue
            losses.append(max(sum(abs(a - b) for a, b in zip(
                q, law(span(rows[:i] + rows[i + 1:]), leaves))) / 2 for i in range(4)))
        compression_optima.append(min(losses))
    assert compression_optima == [Fraction(0), Fraction(1, 4)]
    checks['compression_robustness_examples'] += 1

    leaves = [(0, 1), (1, 2), (3, 3), (7, 3)]
    q = law(span((1, 3, 4)), leaves)
    losses = [sum(abs(a - b) for a, b in zip(q, law(span((row,)), leaves))) / 2
              for row in (1, 3)]
    assert losses == [Fraction(1, 4), Fraction(3, 8)]
    assert all(rank(x & ((1 << ell) - 1) for x in span((row,))) == 1
               for row in (1, 3) for ell in (1, 2, 3))
    checks['equal_rank_unequal_tv_examples'] += 1

    report = {'seed': 13720261013, 'mismatches': 0, 'checks': dict(checks),
              'parity_minima': parity_minima,
              'method': 'Raw XOR point sets, exact Fraction masses, direct attainable-span state enumeration; no imported project checks.'}
    target = Path(__file__).with_suffix('.json')
    target.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
