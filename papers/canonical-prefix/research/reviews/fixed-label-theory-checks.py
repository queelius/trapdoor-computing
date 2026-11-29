"""Independent finite checks for fixed-label selection and deletion theorems.

This intentionally does not import the codec experiment implementation. All
probabilities are exact fractions; sets of vectors are finite counting oracles.
The first displayed prefix bit is integer bit zero.
"""
import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import random


def rank(vectors):
    pivots = {}
    for original in vectors:
        value = original
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)


def span(vectors):
    points = {0}
    for value in vectors:
        points |= {point ^ value for point in points}
    return frozenset(points)


@lru_cache(None)
def subspaces(width):
    found = {frozenset({0})}
    pending = list(found)
    while pending:
        current = pending.pop()
        for value in range(1 << width):
            enlarged = current | frozenset(point ^ value for point in current)
            if enlarged not in found:
                found.add(enlarged)
                pending.append(enlarged)
    return tuple(sorted(found, key=lambda points: (len(points), sorted(points))))


@lru_cache(None)
def trees(width):
    if width == 0:
        return (((0, 0),),)
    result = [((0, 0),)]
    for left, right in product(trees(width - 1), repeat=2):
        result.append(tuple((prefix << 1, depth + 1) for prefix, depth in left)
                      + tuple(((prefix << 1) | 1, depth + 1) for prefix, depth in right))
    return tuple(result)


def decode(codec, value):
    matches = [index for index, (prefix, depth) in enumerate(codec)
               if value & ((1 << depth) - 1) == prefix]
    assert len(matches) == 1
    return matches[0]


def law(codec, space):
    counts = Counter(decode(codec, point) for point in space)
    return tuple(Fraction(counts[index], len(space)) for index in range(len(codec)))


def tv(first, second):
    return sum(abs(left - right) for left, right in zip(first, second)) / 2


def selection_bound(sets):
    count = len(sets)
    return min(count - mask.bit_count() + rank(
        value for index, allowed in enumerate(sets) if mask >> index & 1
        for value in allowed) for mask in range(1 << count))


def direct_maximum_rank(sets):
    if any(not allowed for allowed in sets):
        return None
    return max(rank(rows) for rows in product(*sets))


def arbitrary_set_checks():
    # All subsets, including empty sets, in F_2^2; each target U is explicit.
    allowed_sets = tuple(frozenset(value for value in range(4) if mask >> value & 1)
                         for mask in range(16))
    checked = 0
    empty_set_failures = 0
    for count in range(4):
        for sets in product(allowed_sets, repeat=count):
            actual = direct_maximum_rank(sets)
            predicted = selection_bound(sets)
            if actual is None:
                empty_set_failures += 1
            else:
                assert actual == predicted, (sets, actual, predicted)
            for target in subspaces(2):
                fibers = tuple(allowed & target for allowed in sets)
                feasible = any(span(rows) == target for rows in product(*fibers))
                criterion = (all(fibers) and selection_bound(fibers) >= rank(target))
                assert feasible == criterion, (sets, target)
                checked += 1
    # The rank inequality alone passes, but an obligatory empty row is illegal.
    assert selection_bound((frozenset(),)) == 0
    assert direct_maximum_rank((frozenset(),)) is None
    rng = random.Random(20261013)
    randomized = 0
    for _ in range(2000):
        count = rng.randrange(5)
        sets = tuple(frozenset(value for value in range(8) if rng.randrange(2))
                     for _ in range(count))
        actual = direct_maximum_rank(sets)
        if actual is not None:
            assert actual == selection_bound(sets)
        randomized += 1
    return {'target_checks': checked, 'families_with_empty_set': empty_set_failures,
            'randomized_width_three_families': randomized}


def capacity_checks():
    allowed_sets = tuple(frozenset(value for value in range(4) if mask >> value & 1)
                         for mask in range(16))
    checked = 0
    for first, second in product(allowed_sets, repeat=2):
        for capacities in product(range(3), repeat=2):
            groups = tuple((allowed, capacity) for allowed, capacity in
                           zip((first, second), capacities) if capacity)
            sets = tuple(allowed for allowed, capacity in groups for _ in range(capacity))
            direct = direct_maximum_rank(sets)
            if direct is not None:
                capacity_bound = min(
                    sum(capacity for index, (_, capacity) in enumerate(groups)
                        if not (mask >> index & 1)) + rank(
                            value for index, (allowed, _) in enumerate(groups)
                            if mask >> index & 1 for value in allowed)
                    for mask in range(1 << len(groups)))
                assert capacity_bound == direct
                assert capacity_bound == selection_bound(sets)
            checked += 1
    return {'two_group_capacity_cases': checked}


def affine_compression_checks():
    checked = 0
    for width in range(5):
        for target in subspaces(width):
            fibers = set()
            for kernel in subspaces(width):
                if kernel <= target:
                    fibers |= {frozenset(point ^ offset for point in kernel)
                               for offset in target}
            for fiber in fibers:
                particular = min(fiber)
                kernel = frozenset(point ^ particular for point in fiber)
                basis = []
                for direction in sorted(kernel):
                    if rank((*basis, direction)) > len(basis):
                        basis.append(direction)
                points = (particular,) + tuple(particular ^ direction for direction in basis)
                assert set(points) <= fiber
                assert len(points) <= rank(target) + 1
                assert span(points) == span(fiber)
                # Equality of each span implies equality for any union; test pairs too.
                for other in (frozenset({0}), target):
                    assert rank((*points, *other)) == rank((*fiber, *other))
                checked += 1
    return {'affine_fibers_checked_through_width_four': checked}


def depth_criterion(codec, labels, target):
    dimension = rank(target)
    if len(labels) < dimension:
        return False
    if any(not any(decode(codec, point) == label for point in target) for label in labels):
        return False
    for depth in {codec[label][1] for label in labels}:
        short_count = sum(codec[label][1] < depth for label in labels)
        mask = (1 << depth) - 1
        prefixes = tuple(codec[label][0] & mask for label in labels
                         if codec[label][1] >= depth)
        projected_rank = rank(point & mask for point in target)
        if short_count + rank(prefixes) < projected_rank:
            return False
    return True


def law_criterion(codec, labels, target_law):
    positive = [mass for mass in target_law if mass]
    dimension = max(mass.denominator.bit_length() - 1 for mass in positive)
    if len(labels) < dimension or any(not target_law[label] for label in labels):
        return False
    for depth in {codec[label][1] for label in labels}:
        short_count = sum(codec[label][1] < depth for label in labels)
        mask = (1 << depth) - 1
        prefixes = tuple(codec[label][0] & mask for label in labels
                         if codec[label][1] >= depth)
        depth_masses = {target_law[label] for label in labels if codec[label][1] == depth}
        assert len(depth_masses) == 1
        projected_rank = next(iter(depth_masses)).denominator.bit_length() - 1
        if short_count + rank(prefixes) < projected_rank:
            return False
    return True


def prefix_checks():
    supplied_target_checks = 0
    inverse_law_checks = 0
    union_rank_checks = 0
    stores_enumerated = 0
    for width in range(4):
        for codec in trees(width):
            actual_by_labels = {}
            for count in range(5):
                for rows in combinations_with_replacement(range(1 << width), count):
                    labels = tuple(sorted(decode(codec, row) for row in rows))
                    actual_by_labels.setdefault(labels, set()).add(span(rows))
                    stores_enumerated += 1
            for count in range(5):
                for labels in combinations_with_replacement(range(len(codec)), count):
                    actual_spaces = actual_by_labels.get(labels, set())
                    actual_laws = {law(codec, target) for target in actual_spaces}
                    distinct_laws = {law(codec, target) for target in subspaces(width)}
                    for target in subspaces(width):
                        predicted = depth_criterion(codec, labels, target)
                        assert predicted == (target in actual_spaces), (codec, labels, target)
                        supplied_target_checks += 1
                        fibers = tuple(frozenset(point for point in target
                                                 if decode(codec, point) == label)
                                       for label in labels)
                        if all(fibers):
                            assert predicted == (selection_bound(fibers) >= rank(target))
                            for mask in range(1, 1 << count):
                                chosen = tuple(label for index, label in enumerate(labels)
                                               if mask >> index & 1)
                                depth = min(codec[label][1] for label in chosen)
                                bits = (1 << depth) - 1
                                prefix_rank = rank(codec[label][0] & bits for label in chosen)
                                projected_rank = rank(point & bits for point in target)
                                actual_rank = rank(point for index, fiber in enumerate(fibers)
                                                   if mask >> index & 1 for point in fiber)
                                assert actual_rank == rank(target) - projected_rank + prefix_rank
                                union_rank_checks += 1
                    for target_law in distinct_laws:
                        assert law_criterion(codec, labels, target_law) == (target_law in actual_laws), (
                            codec, labels, target_law)
                        inverse_law_checks += 1
    return {'supplied_subspace_checks': supplied_target_checks,
            'realizable_target_law_checks': inverse_law_checks,
            'prefix_fiber_union_rank_checks': union_rank_checks,
            'row_multisets_enumerated': stores_enumerated,
            'maximum_width': 3, 'maximum_rows': 4}


def deletion_checks():
    checked = 0
    for width in range(5):
        spaces = subspaces(width)
        nested = tuple((larger, smaller) for larger in spaces for smaller in spaces
                       if smaller <= larger)
        for codec in trees(width):
            laws = {space: law(codec, space) for space in spaces}
            for larger, smaller in nested:
                first, second = laws[larger], laws[smaller]
                lost = sum(mass for mass, retained in zip(first, second) if not retained)
                assert tv(first, second) == lost
                assert all(retained >= mass for mass, retained in zip(first, second) if retained)
                deepest = max(depth for (_, depth), mass in zip(codec, first) if mass)
                mask = (1 << deepest) - 1
                assert (first == second) == (rank(point & mask for point in larger)
                                             == rank(point & mask for point in smaller))
                checked += 1
    # Merging the first two affine leaves erases a leaf-level loss.
    codec = ((0, 2), (2, 2), (1, 1))
    first, second = law(codec, span((1, 2))), law(codec, span((1,)))
    leaf_loss = sum(mass for mass, retained in zip(first, second) if not retained)
    assert leaf_loss == Fraction(1, 4)
    assert tv((first[0] + first[1], first[2]),
              (second[0] + second[1], second[2])) == 0
    # A complete partition with a non-affine cell can have retained mass decrease.
    larger, smaller = span((1, 2)), span((1,))
    partition = (frozenset({0, 2, 3}), frozenset({1}))
    first = tuple(Fraction(len(larger & cell), len(larger)) for cell in partition)
    second = tuple(Fraction(len(smaller & cell), len(smaller)) for cell in partition)
    assert all(second)
    assert tv(first, second) == Fraction(1, 4)
    assert sum(mass for mass, retained in zip(first, second) if not retained) == 0
    # Identical projection ranks do not fix positive-TV severity.
    codec = ((0, 1), (1, 2), (3, 3), (7, 3))
    first = law(codec, span((1, 3, 4)))
    retain_first, retain_second = span((1,)), span((3,))
    assert all(rank(point & ((1 << depth) - 1) for point in retain_first)
               == rank(point & ((1 << depth) - 1) for point in retain_second)
               for depth in range(4))
    assert tv(first, law(codec, retain_first)) == Fraction(1, 4)
    assert tv(first, law(codec, retain_second)) == Fraction(3, 8)
    return {'nested_affine_prefix_law_checks_through_width_four': checked,
            'merged_leaf_counterexample_tv': '0',
            'merged_leaf_counterexample_leaf_loss': '1/4',
            'nonaffine_partition_counterexample_tv': '1/4',
            'same_projection_ranks_deletion_tv_counterexample': ['1/4', '3/8']}


def deletion_distance_checks():
    checked = 0
    for width in range(4):
        for codec in trees(width):
            for count in range(5):
                for rows in combinations_with_replacement(range(1 << width), count):
                    original = span(rows)
                    original_law = law(codec, original)
                    deepest = max(depth for (_, depth), mass in zip(codec, original_law) if mass)
                    mask = (1 << deepest) - 1
                    columns = tuple(row & mask for row in rows)
                    code = {tuple((functional & column).bit_count() % 2 for column in columns)
                            for functional in range(1 << deepest)}
                    positive_weights = [sum(word) for word in code if any(word)]
                    distance = min(positive_weights, default=None)
                    smallest_loss = min((deleted.bit_count() for deleted in range(1 << count)
                                         if law(codec, span(row for index, row in enumerate(rows)
                                                            if not (deleted >> index & 1)))
                                         != original_law), default=None)
                    assert smallest_loss == distance, (codec, rows, distance, smallest_loss)
                    checked += 1
    return {'row_multisets_checked_through_width_three_and_four_rows': checked,
            'zero_rank_distance_convention': None}


def robust_family_checks():
    results = []
    stores_checked = 0
    for dimension in range(1, 5):
        # C=1 and full-length distinct leaves in the zero branch.
        codec = ((1, 1),) + tuple((point, dimension) for point in range(1 << dimension)
                                  if not point & 1)
        target = frozenset(range(1 << dimension))
        target_law = law(codec, target)
        allowed = tuple(point for point in target if point & 1)
        best_by_budget = {}
        minimum_robust_budget = None
        for count in range(dimension + 3):
            best = None
            for rows in combinations_with_replacement(allowed, count):
                stores_checked += 1
                original = span(rows)
                if original != target:
                    continue
                worst_loss = Fraction(0)
                for deleted in range(count):
                    remaining = span(rows[:deleted] + rows[deleted + 1:])
                    remaining_law = law(codec, remaining)
                    assert (remaining_law == target_law) == (remaining == target)
                    worst_loss = max(worst_loss, tv(target_law, remaining_law))
                if best is None or worst_loss < best:
                    best = worst_loss
            best_by_budget[count] = best
            if best == 0 and minimum_robust_budget is None:
                minimum_robust_budget = count
        expected = dimension + 1 if dimension % 2 else dimension + 2
        assert minimum_robust_budget == expected
        assert all(best_by_budget[count] is None for count in range(dimension))
        assert best_by_budget[dimension] == (Fraction(1, 2) if dimension == 1 else Fraction(1, 4))
        if dimension % 2 == 0:
            assert best_by_budget[dimension + 1] == Fraction(1, 4)
        results.append({'dimension': dimension, 'minimum_single_deletion_robust_rows': expected,
                        'optimal_worst_single_deletion_tv_by_budget': {
                            str(count): None if best is None else str(best)
                            for count, best in best_by_budget.items()}})
    # A rank-preserving affine-fiber compression can destroy optimum robustness.
    codec = ((1, 1), (0, 3), (2, 3), (4, 3), (6, 3))
    target = span((1, 2, 4))
    original_law = law(codec, target)
    full_fiber, compressed = (1, 3, 5, 7), (1, 3, 5)
    assert span(full_fiber) == span(compressed) == target
    optimum = {}
    for name, allowed in (('full_fiber', full_fiber), ('compressed_fiber', compressed)):
        losses = []
        for rows in combinations_with_replacement(allowed, 4):
            if span(rows) == target:
                losses.append(max(tv(original_law, law(codec, span(rows[:deleted] + rows[deleted + 1:])))
                                  for deleted in range(4)))
        optimum[name] = min(losses)
    assert optimum == {'full_fiber': Fraction(0), 'compressed_fiber': Fraction(1, 4)}
    return {'row_multisets_enumerated': stores_checked, 'dimensions': results,
            'compression_robustness_counterexample': {
                'dimension': 3, 'rows': 4,
                'optimal_worst_tv_full_fiber': str(optimum['full_fiber']),
                'optimal_worst_tv_compressed_fiber': str(optimum['compressed_fiber'])}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    arguments = parser.parse_args()
    report = {'schema_version': 1, 'seed': 20261013,
              'arbitrary_allowed_sets': arbitrary_set_checks(),
              'repeated_label_capacities': capacity_checks(),
              'affine_fiber_compression': affine_compression_checks(),
              'prefix_depth_specialization': prefix_checks(),
              'whole_law_deletion': deletion_checks(),
              'deletion_onset_code_distance': deletion_distance_checks(),
              'repeated_short_leaf_family': robust_family_checks()}
    encoded = json.dumps(report, indent=2, sort_keys=True) + '\n'
    if arguments.output is None:
        print(encoded, end='')
    else:
        arguments.output.write_text(encoded)


if __name__ == '__main__':
    main()
