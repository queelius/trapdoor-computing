"""Independent reviewer probes; raw XOR sets, no author/production imports."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import random


def span(rows):
    points = {0}
    for row in rows:
        points |= {x ^ row for x in points}
    return frozenset(points)


def spaces(d):
    found = {frozenset({0})}
    pending = list(found)
    while pending:
        current = pending.pop()
        for vector in range(1 << d):
            larger = span((*current, vector))
            if larger not in found:
                found.add(larger)
                pending.append(larger)
    return tuple(found)


def trees(depth, prefix=""):
    yield (prefix,)
    if depth:
        for left in trees(depth - 1, prefix + "0"):
            for right in trees(depth - 1, prefix + "1"):
                yield left + right


def law(points, leaves, d):
    counts = Counter()
    for point in points:
        bits = format(point, f"0{d}b") if d else ""
        matches = [leaf for leaf in leaves if bits.startswith(leaf)]
        assert len(matches) == 1
        counts[matches[0]] += 1
    return {leaf: Fraction(counts[leaf], len(points)) for leaf in leaves}


def tv(first, second):
    return sum(abs(first[a] - second[a]) for a in first) / 2


def direct(rows, leaves, d, t):
    baseline = law(span(rows), leaves, d)
    return max(
        tv(baseline, law(span(row for i, row in enumerate(rows)
                              if not (mask >> i) & 1), leaves, d))
        for mask in range(1 << len(rows)) if mask.bit_count() <= t
    )


def main():
    counts = Counter()
    randomizer = random.Random(730131)
    catalogs = {d: spaces(d) for d in range(4)}
    for d in range(4):
        for _ in range(120):
            rows = tuple(randomizer.randrange(1 << d)
                         for _ in range(randomizer.randrange(7)))
            universe = span(rows)
            leaves = randomizer.choice(tuple(trees(d)))
            nested = [w for w in catalogs[d] if w <= universe]
            baseline = law(universe, leaves, d)
            losses = {w: tv(baseline, law(w, leaves, d)) for w in nested}
            for w in nested:
                assert losses[w] == sum(baseline[a] for a in leaves
                                        if law(w, leaves, d)[a] == 0)
                for v in nested:
                    if v <= w:
                        assert losses[v] >= losses[w]
                        counts["nested_identity_monotonicity"] += 1
            for t in range(len(rows) + 2):
                score = direct(rows, leaves, d, t)
                assert score == max(losses[w] for w in nested
                                    if sum(row not in w for row in rows) <= t)
                counts["occupancy_budgets"] += 1
                for threshold in set(losses.values()):
                    bad = [w for w in nested if losses[w] > threshold]
                    maximal = [w for w in bad if not any(w < v for v in bad)]
                    assert (score <= threshold) == all(
                        sum(row not in w for row in rows) >= t + 1
                        for w in maximal)
                    counts["maximal_bad_thresholds"] += 1

    # Independently test all tuples entering the same capped state, with
    # arbitrary affine slots. Comparing actual tuples avoids reimplementing DP.
    for d in range(4):
        for _ in range(100):
            leaves = randomizer.choice(tuple(trees(d)))
            slots = []
            for _ in range(randomizer.randrange(6)):
                kernel = randomizer.choice(catalogs[d])
                offset = randomizer.randrange(1 << d)
                slots.append(tuple(x ^ offset for x in kernel))
            t = randomizer.randrange(len(slots) + 2)
            grouped = {}
            for rows in product(*slots):
                multiplicities = Counter(rows)
                state = tuple(min(multiplicities[u], t + 1)
                              for u in range(1, 1 << d))
                outcome = (span(rows), direct(rows, leaves, d, t))
                assert state not in grouped or grouped[state] == outcome
                grouped[state] = outcome
                counts["cap_equivalence_tuples"] += 1

    # Every multiset in the small full-rank box: comb reduction, support
    # orientation, equal-depth formula, and repeated-C final deletion.
    for d in range(1, 4):
        universe = frozenset(range(1 << d))
        comb = tuple("1" * i + "0" for i in range(d)) + ("1" * d,)
        equal = tuple(format(x, f"0{d}b") for x in universe)
        repeated = ("1",) + tuple(format(x, f"0{d}b")
                                  for x in range(1 << (d - 1)))
        for m in range(d, 5):
            for rows in combinations_with_replacement(universe, m):
                if span(rows) != universe:
                    continue
                code = {z: tuple((z & row).bit_count() % 2 for row in rows)
                        for z in universe}
                minimum = min(sum(word) for z, word in code.items() if z)
                supports = {}
                for annihilator in catalogs[d]:
                    support = {i for z in annihilator for i, bit in enumerate(code[z]) if bit}
                    w = frozenset(x for x in universe
                                  if all((x & z).bit_count() % 2 == 0 for z in annihilator))
                    assert support == {i for i, row in enumerate(rows) if row not in w}
                    supports[annihilator] = len(support)
                    counts["support_orientation"] += 1
                for t in range(m + 1):
                    rank_loss = max(len(a).bit_length() - 1 for a, size in supports.items()
                                    if size <= t)
                    assert (direct(rows, comb, d, t) > 0) == (minimum <= t)
                    assert direct(rows, equal, d, t) == 1 - Fraction(1, 1 << rank_loss)
                    counts["comb_and_equal_depth_budgets"] += 1
                    if all(row & (1 << (d - 1)) for row in rows):
                        expected = (1 - Fraction(1, 1 << rank_loss)) / 2 if t < m else 1 - Fraction(1, 1 << d)
                        assert direct(rows, repeated, d, t) == expected
                        counts["repeated_c_budgets"] += 1

    # Why cap t, including t=0, cannot replace cap t+1.
    for t in range(4):
        assert min(t, t) == min(t + 1, t)
        assert (t <= t) != (t + 1 <= t)
        counts["insufficient_cap_counterexamples"] += 1
    report = {"status": "passed", "seed": 730131, "counts": dict(sorted(counts.items())),
              "scope": "Independent raw-XOR finite probes; no imports from author or production helpers."}
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
