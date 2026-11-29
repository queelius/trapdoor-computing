"""Independent bounded review checks; no production enumeration utilities.

Run with Python 3 from any directory. Writes the adjacent JSON result.
The production codec constructor is used only for its input type, while
subspaces, trees, spans, decoded counts, extension choices and objectives are
computed independently below. Finite checks complement the reviewed proof.
"""
import hashlib
import importlib.util
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import random
import sys


RESEARCH = Path(__file__).resolve().parents[2]
ROOT = RESEARCH.parent


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def subspaces(width):
    """Enumerate by closing a set under adjoining one new vector."""
    found = {frozenset({0})}
    pending = list(found)
    while pending:
        old = pending.pop()
        for word in range(1 << width):
            if word not in old:
                new = old | {other ^ word for other in old}
                if new not in found:
                    found.add(new)
                    pending.append(new)
    return found


def trees(depth):
    """Every full ordered binary tree of depth at most depth, as bit tuples."""
    if depth == 0:
        return [((),)]
    shorter = trees(depth - 1)
    return [((),)] + [
        tuple((0,) + leaf for leaf in left)
        + tuple((1,) + leaf for leaf in right)
        for left in shorter for right in shorter
    ]


def leaf_law(tree, words):
    counts = [0] * len(tree)
    for word in words:
        matches = [
            i for i, leaf in enumerate(tree)
            if all((word >> j & 1) == bit for j, bit in enumerate(leaf))
        ]
        assert len(matches) == 1
        counts[matches[0]] += 1
    return tuple(Fraction(count, len(words)) for count in counts)


def span(basis):
    words = {0}
    for row in basis:
        words |= {word ^ row for word in tuple(words)}
    return words


def all_extension_witnesses(tree, target):
    """Enumerate every ambient-form choice permitted by the stated criterion."""
    maximum = max(len(leaf) for leaf, mass in zip(tree, target) if mass)
    stages = [{()}]

    def mass(prefix):
        return sum(q for leaf, q in zip(tree, target)
                   if leaf[:len(prefix)] == prefix)

    for depth in range(maximum):
        active = {leaf[:depth] for leaf, q in zip(tree, target)
                  if q and len(leaf) > depth}
        kinds, equations = [], []
        for prefix in active:
            parent, zero, one = mass(prefix), mass(prefix + (0,)), mass(prefix + (1,))
            if zero == one == parent / 2:
                kinds.append('fair')
            elif zero == parent and one == 0:
                kinds.append('linear')
                equations.append((prefix, 0))
            elif one == parent and zero == 0:
                kinds.append('linear')
                equations.append((prefix, 1))
            else:
                return []
        if len(set(kinds)) != 1:
            return []
        if kinds[0] == 'fair':
            stages = [{x + (bit,) for x in old for bit in (0, 1)} for old in stages]
        else:
            forms = [h for h in product((0, 1), repeat=depth)
                     if all(sum(u * v for u, v in zip(h, p)) % 2 == bit
                            for p, bit in equations)]
            stages = [{x + (sum(u * v for u, v in zip(h, x)) % 2,) for x in old}
                      for old in stages for h in forms]
    return [{sum(bit << j for j, bit in enumerate(x)) for x in old}
            for old in stages]


def exact_checks(inverse):
    result = {'subspace_counts': {}, 'tree_counts': {}, 'candidate_laws': 0,
              'feasible_laws': 0, 'arbitrary_extension_witnesses': 0}
    for width in range(4):
        spaces, codecs = subspaces(width), trees(width)
        result['subspace_counts'][width] = len(spaces)
        result['tree_counts'][width] = len(codecs)
        for tree in codecs:
            observed = {}
            for space in spaces:
                q = leaf_law(tree, space)
                observed[q] = min(observed.get(q, width + 1), len(space).bit_length() - 1)
            codec = inverse.geometry.PrefixCodec(width, tuple(
                inverse.geometry.Leaf(sum(bit << j for j, bit in enumerate(s)), len(s))
                for s in tree))
            domains = [(Fraction(0),) + tuple(Fraction(1, 1 << e)
                        for e in range(len(s) + 1)) for s in tree]
            for q in product(*domains):
                if sum(q) != 1:
                    continue
                result['candidate_laws'] += 1
                answer = inverse.synthesize(codec, q)
                assert isinstance(answer, inverse.Realization) == (q in observed)
                if q in observed:
                    result['feasible_laws'] += 1
                    assert answer.space.rank == observed[q]
                    assert leaf_law(tree, span(answer.space.basis)) == q
                    witnesses = all_extension_witnesses(tree, q)
                    assert witnesses
                    for words in witnesses:
                        assert leaf_law(tree, words) == q
                        assert len(words).bit_length() - 1 == observed[q]
                    result['arbitrary_extension_witnesses'] += len(witnesses)
    return result


def linear_checks(inverse):
    count = 0
    for width in range(4):
        for partial in product((None, 0, 1), repeat=1 << width):
            equations = tuple((row, b) for row, b in enumerate(partial) if b is not None)
            valid = [h for h in range(1 << width)
                     if all((row & h).bit_count() % 2 == b for row, b in equations)]
            answer, certificate = inverse._linear_solution(equations)
            assert (answer is not None) == bool(valid)
            if answer is not None:
                assert answer in valid and not certificate
            else:
                row = rhs = 0
                for left, right in certificate:
                    row ^= left
                    rhs ^= right
                assert (row, rhs) == (0, 1)
            count += 1
    return {'partial_truth_table_systems': count}


def approximate_checks(approximate):
    seed = 20261015
    rng = random.Random(seed)
    result = {'seed': seed, 'instances': 0, 'graph_objectives': 0,
              'threshold_comparisons': 0}
    for width in range(6):
        for _ in range(40):
            columns = rng.randrange(1, 13)
            contexts = tuple(rng.randrange(1 << width) for _ in range(columns))
            target = tuple(rng.randrange(2) for _ in range(columns))
            instance = approximate.embed_nearest_codeword(width, contexts, target)
            assert sum(instance.masses) == 1 and all(q >= 0 for q in instance.masses)
            tree = tuple(tuple(leaf.prefix >> j & 1 for j in range(leaf.length))
                         for leaf in instance.codec.leaves)
            distances, variations = [], []
            for h in range(1 << width):
                words = {x | (((x & h).bit_count() % 2) << width)
                         for x in range(1 << width)}
                law = leaf_law(tree, words)
                tv = sum(abs(q - v) for q, v in zip(instance.masses, law)) / 2
                distance = sum((p & h).bit_count() % 2 != b for p, b in zip(contexts, target))
                assert tv == instance.offset + instance.scale * distance
                distances.append(distance)
                variations.append(tv)
                result['graph_objectives'] += 1
            for bound in range(columns + 1):
                threshold = instance.offset + instance.scale * bound
                assert (min(variations) <= threshold) == (min(distances) <= bound)
                assert (min(variations) < threshold) == (min(distances) < bound)
                result['threshold_comparisons'] += 2
            result['instances'] += 1
    return result


def main():
    study = RESEARCH / 'experiments/inverse-prefix'
    inverse = load_module('research_inverse_prefix', study / 'inverse.py')
    approximate = load_module('research_approximate_prefix', study / 'approximate.py')
    reviewed = [study / 'inverse.py', study / 'approximate.py',
                RESEARCH / 'exploration/prefix-prior-art.md',
                RESEARCH / 'papers/canonical-prefix/revision-2026-10-15/paper.tex',
                Path(__file__).resolve()]
    hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in reviewed}
    result = {'review_date': '2026-10-15', 'python': sys.version.split()[0],
              'sha256': hashes, 'exact_inverse': exact_checks(inverse),
              'linear_systems': linear_checks(inverse),
              'approximation': approximate_checks(approximate), 'status': 'pass',
              'independence': 'No geometry enumerator, rank-law, decode, or counting utility was used as an oracle.',
              'scope': 'Bounded checks, not a proof, benchmark, coverage metric, or historical-priority claim.'}
    destination = Path(__file__).with_suffix('.json')
    destination.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
