"""Independent finite checks of deletion-design.md, using raw XOR point sets.

No production experiment or linear-algebra implementation is imported.
"""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path
import random


def span(rows):
    result = {0}
    for row in rows:
        result |= {point ^ row for point in tuple(result)}
    return frozenset(result)


@lru_cache(None)
def subspaces(space):
    found = {frozenset({0})}
    frontier = list(found)
    while frontier:
        current = frontier.pop()
        for point in sorted(space - current):
            larger = current | frozenset(value ^ point for value in current)
            if larger not in found:
                found.add(larger)
                frontier.append(larger)
    return tuple(sorted(found, key=lambda values: (len(values), tuple(sorted(values)))))


@lru_cache(None)
def trees(width, prefix=0, depth=0):
    leaf = ((prefix, depth),)
    if depth == width:
        return (leaf,)
    return (leaf,) + tuple(left + right
                          for left in trees(width, prefix, depth + 1)
                          for right in trees(width, prefix | (1 << depth), depth + 1))


def decode(tree, point):
    matches = [index for index, (prefix, depth) in enumerate(tree)
               if point & ((1 << depth) - 1) == prefix]
    assert len(matches) == 1
    return matches[0]


def law(tree, space):
    counts = Counter(decode(tree, point) for point in space)
    return tuple(Fraction(counts[index], len(space)) for index in range(len(tree)))


def tv(left, right):
    return sum(abs(a - b) for a, b in zip(left, right)) / 2


def deletion_profile(tree, rows):
    baseline = law(tree, span(rows))
    result = [Fraction(0)] * (len(rows) + 1)
    for amount in range(len(rows) + 1):
        for deleted in combinations(range(len(rows)), amount):
            retained = span(row for index, row in enumerate(rows) if index not in deleted)
            result[amount] = max(result[amount], tv(baseline, law(tree, retained)))
    return tuple(result)


def capped_optimum(tree, required, allowed, budget):
    points = tuple(sorted(required - {0}))
    positions = {point: index for index, point in enumerate(points)}
    states = {(0,) * len(points)}
    for fiber in allowed:
        next_states = set()
        for state in states:
            for point in fiber & required:
                values = list(state)
                if point:
                    index = positions[point]
                    values[index] = min(values[index] + 1, budget + 1)
                next_states.add(tuple(values))
        states = next_states
    baseline = law(tree, required)
    losses = [(space, tv(baseline, law(tree, space))) for space in subspaces(required)]
    scores = []
    for state in states:
        if span(point for point, count in zip(points, state) if count) != required:
            continue
        scores.append(max(loss for space, loss in losses
                          if sum(count for point, count in zip(points, state)
                                 if point not in space) <= budget))
    return min(scores, default=None)


def direct_optimum(tree, required, allowed, budget):
    return min((deletion_profile(tree, rows)[min(budget, len(rows))]
                for rows in product(*(sorted(fiber & required) for fiber in allowed))
                if span(rows) == required), default=None)


def repeated_tree(width):
    return ((1, 1),) + tuple((point, width) for point in range(0, 1 << width, 2))


def weight_hierarchy(rows, width):
    code = frozenset(sum(((word & row).bit_count() % 2) << index
                         for index, row in enumerate(rows))
                     for word in range(1 << width))
    weights = {0: 0}
    for subcode in subspaces(code):
        dimension = len(subcode).bit_length() - 1
        support = 0
        for word in subcode:
            support |= word
        weights[dimension] = min(weights.get(dimension, len(rows) + 1), support.bit_count())
    return weights


def run(seed):
    counts = Counter()
    for width in range(4):
        stores = [rows for size in range(5)
                  for rows in combinations_with_replacement(range(1 << width), size)]
        for tree in trees(width):
            for rows in stores:
                required = span(rows)
                baseline = law(tree, required)
                spaces = subspaces(required)
                losses = {space: tv(baseline, law(tree, space)) for space in spaces}
                outside = {space: sum(row not in space for row in rows) for space in spaces}
                for space in spaces:
                    missed = sum(mass for mass, remaining in zip(baseline, law(tree, space))
                                 if not remaining)
                    assert losses[space] == missed
                    assert all(losses[space] >= losses[larger] for larger in spaces
                               if space <= larger)
                    counts['nested_identity_and_monotonicity'] += 1
                profile = deletion_profile(tree, rows)
                for budget, direct in enumerate(profile):
                    occupancy = max(losses[space] for space in spaces if outside[space] <= budget)
                    assert direct == occupancy
                    counts['occupancy_budget_checks'] += 1
                for threshold in sorted(set(losses.values())):
                    bad = [space for space in spaces if losses[space] > threshold]
                    maximal = [space for space in bad if not any(space < other for other in bad)]
                    for budget, direct in enumerate(profile):
                        all_cuts = all(outside[space] > budget for space in bad)
                        maximal_cuts = all(outside[space] > budget for space in maximal)
                        assert (direct <= threshold) == all_cuts == maximal_cuts
                        counts['maximal_bad_cut_checks'] += 1
                counts['codec_store_pairs'] += 1

    rng = random.Random(seed)
    for _ in range(700):
        width = rng.randrange(4)
        ambient = frozenset(range(1 << width))
        required = rng.choice(subspaces(ambient))
        tree = rng.choice(trees(width))
        allowed = []
        for _slot in range(rng.randrange(6)):
            kernel = rng.choice(subspaces(ambient))
            point = rng.randrange(1 << width)
            affine = frozenset(value ^ point for value in kernel)
            label = rng.randrange(len(tree))
            allowed.append(frozenset(value for value in affine if decode(tree, value) == label))
        for budget in range(len(allowed) + 1):
            assert capped_optimum(tree, required, allowed, budget) == direct_optimum(
                tree, required, allowed, budget)
            counts['affine_slot_dp_optimum_checks'] += 1

    for width in range(1, 5):
        required = frozenset(range(1 << width))
        tree = repeated_tree(width)
        for size in range(width, 7):
            for rows in combinations_with_replacement(range(1, 1 << width, 2), size):
                if span(rows) != required:
                    continue
                weights = weight_hierarchy(rows, width)
                direct = deletion_profile(tree, rows)
                equal_tree = tuple((point, width) for point in range(1 << width))
                equal_direct = deletion_profile(equal_tree, rows)
                for budget in range(size + 1):
                    lost_rank = max(dimension for dimension, weight in weights.items()
                                    if weight <= budget)
                    assert equal_direct[budget] == 1 - Fraction(1, 1 << lost_rank)
                    expected = ((1 - Fraction(1, 1 << lost_rank)) / 2 if budget < size
                                else 1 - Fraction(1, 1 << width))
                    assert direct[budget] == expected
                    counts['generalized_weight_severity_checks'] += 1
                counts['repeated_label_stores'] += 1

    # Positive thresholds can have maximal bad spaces of codimension two.
    full = frozenset(range(4))
    equal = tuple((point, 2) for point in range(4))
    baseline = law(equal, full)
    bad = [space for space in subspaces(full)
           if tv(baseline, law(equal, space)) > Fraction(1, 2)]
    assert bad == [frozenset({0})]
    assert deletion_profile(equal, (1, 2))[2] == Fraction(3, 4)

    # Threshold constraints alone do not enforce the independently required span.
    root = ((0, 0),)
    assert all(tv(law(root, full), law(root, space)) == 0 for space in subspaces(full))
    assert capped_optimum(root, full, [frozenset({0})], 0) is None
    assert capped_optimum(root, frozenset({0}), [], 0) == 0
    assert capped_optimum(root, frozenset({0}), [frozenset()], 0) is None
    assert capped_optimum(root, frozenset({0}), [frozenset({0})], 1) == 0
    return {'status': 'passed', 'seed': seed, 'method': 'raw-XOR finite point sets; exact fractions',
            'counts': dict(sorted(counts.items())),
            'boundaries': ['codimension-two maximal bad space', 'span constraint independent',
                           'empty tuple', 'empty obligatory fiber', 'zero-only space and slots'],
            'scope': 'Logical uniform-span laws only; finite checks support proofs, not novelty.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--seed', type=int, default=20261013)
    args = parser.parse_args()
    report = json.dumps(run(args.seed), indent=2, sort_keys=True) + '\n'
    if args.output:
        args.output.write_text(report)
    else:
        print(report, end='')


if __name__ == '__main__':
    main()
