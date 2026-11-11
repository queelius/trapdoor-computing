"""Independent finite audit of the inverse-prefix study (standard library only).

The oracle enumerates XOR-closed subsets of the ambient cube, generates trees
by splitting string leaves, and counts strings literally. It does not use the
study's subspace enumerator, rank oracle, Gaussian elimination, or law routine.
Checks use explicit exceptions and remain active under Python -O.
"""
import argparse
from collections import Counter
from fractions import Fraction
from functools import reduce
import hashlib
from itertools import product
import json
import operator
from pathlib import Path
import platform
import random
import subprocess
import sys
import tempfile
import time


ROOT = Path(__file__).resolve().parents[3]
STUDY = ROOT / 'research' / 'experiments' / 'inverse-prefix'
sys.path.insert(0, str(STUDY))
import inverse  # noqa: E402
import approximate  # noqa: E402


def check(condition, evidence):
    if not condition:
        raise AssertionError(evidence)


def source_hashes():
    return {name: hashlib.sha256((STUDY / name).read_bytes()).hexdigest()
            for name in ('inverse.py', 'approximate.py', 'run_study.py', 'test_inverse.py', 'config.json')}


def cube_word(value, width):
    return ''.join(str(value // (2 ** position) % 2) for position in range(width))


def tree_words(width):
    trees = {('',)}
    pending = [('',)]
    for leaves in pending:
        for leaf in leaves:
            if len(leaf) < width:
                replacement = tuple(sorted((set(leaves) - {leaf}) | {leaf + '0', leaf + '1'}))
                if replacement not in trees:
                    trees.add(replacement)
                    pending.append(replacement)
    return tuple(sorted(trees))


def closed_supports(width):
    """Inspect every cube subset containing zero, retaining XOR closure."""
    universe_size = 2 ** width
    answer = []
    for mask in range(1, 2 ** universe_size, 2):
        points = tuple(x for x in range(universe_size) if mask // (2 ** x) % 2)
        if all(mask // (2 ** (x ^ y)) % 2 for x in points for y in points):
            answer.append(points)
    return tuple(answer)


def law(leaves, width, support):
    counts = Counter()
    for value in support:
        word = cube_word(value, width)
        matching = tuple(i for i, leaf in enumerate(leaves) if word.startswith(leaf))
        check(len(matching) == 1, ('partition', leaves, word, matching))
        counts[matching[0]] += 1
    return tuple(Fraction(counts[i], len(support)) for i in range(len(leaves)))


def codec(leaves, width):
    return inverse.geometry.PrefixCodec(width, tuple(
        inverse.geometry.Leaf(sum(int(bit) * 2 ** position for position, bit in enumerate(word)), len(word))
        for word in leaves))


def witness_support(basis):
    return tuple(sorted({reduce(operator.xor, (row for bit, row in zip(choice, basis) if bit), 0)
                         for choice in product((0, 1), repeat=len(basis))}))


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for tail in compositions(total - first, length - 1):
                yield (first,) + tail


def verify_obstruction(leaves, target, result):
    kind = result.kind.value
    depth = result.depth
    if kind == 'leaf_mass':
        prefix = cube_word(result.prefixes[0], depth)
        q = target[leaves.index(prefix)]
        check(q > 0 and (q.numerator != 1 or q.denominator & (q.denominator - 1)
                         or q.denominator > 2 ** depth), ('leaf mass certificate', leaves, target, result))
        return
    prefixes = {leaf[:depth - 1] for leaf, q in zip(leaves, target) if q and len(leaf) >= depth}
    branch_data = {}
    for prefix in prefixes:
        child = tuple(sum((q for leaf, q in zip(leaves, target) if leaf.startswith(prefix + bit)), Fraction())
                      for bit in ('0', '1'))
        parent = sum(child)
        if child[0] == child[1]:
            branch_data[prefix] = ('fair', None)
        elif min(child) == 0:
            branch_data[prefix] = ('deterministic', int(child[1] == parent))
        else:
            branch_data[prefix] = ('unbalanced', None)
    cited = tuple(cube_word(p, depth - 1) for p in result.prefixes)
    check(all(p in branch_data for p in cited), ('inactive cited prefix', result))
    if kind == 'unbalanced_split':
        check(any(branch_data[p][0] == 'unbalanced' for p in cited), result)
    elif kind == 'mixed_splits':
        check({branch_data[p][0] for p in cited} == {'fair', 'deterministic'}, result)
    elif kind == 'linear_conflict':
        check(bool(result.equations), ('empty conflict', result))
        for row, rhs in result.equations:
            check(branch_data[cube_word(row, depth - 1)] == ('deterministic', rhs), result)
        check(reduce(operator.xor, (p for p, b in result.equations), 0) == 0, result)
        check(reduce(operator.xor, (b for p, b in result.equations), 0) == 1, result)
    else:
        raise AssertionError(('unknown obstruction', kind))


def exact_checks():
    result = {'known_laws': [], 'target_laws': [], 'obstructions': {}, 'examples': {}}
    failures = Counter()
    for width in range(5):
        spaces = closed_supports(width)
        trees = tree_words(width)
        known_count = target_count = accepted = 0
        for leaves in trees:
            c = codec(leaves, width)
            minimum = {}
            for support in spaces:
                q = law(leaves, width, support)
                rank = len(support).bit_length() - 1
                minimum[q] = min(minimum.get(q, rank), rank)
            for support in spaces:
                q = law(leaves, width, support)
                out = inverse.synthesize(c, q)
                check(isinstance(out, inverse.Realization), (leaves, support, q, out))
                realized = witness_support(out.space.basis)
                check(law(leaves, width, realized) == q, ('wrong witness', leaves, q, out))
                check(len(realized) == 2 ** minimum[q], ('nonminimal witness', leaves, q, out))
                check(out.space.rank == minimum[q], ('reported rank', leaves, q, out))
                known_count += 1
            if width <= 3:
                denominators = (2 ** width,) if width > 2 else tuple(sorted({2 ** width, 3, 5}))
                for denominator in denominators:
                    for numerators in compositions(denominator, len(leaves)):
                        q = tuple(Fraction(n, denominator) for n in numerators)
                        out = inverse.synthesize(c, q)
                        feasible = isinstance(out, inverse.Realization)
                        check(feasible == (q in minimum), ('membership', leaves, q, out))
                        target_count += 1
                        if feasible:
                            realized = witness_support(out.space.basis)
                            check(law(leaves, width, realized) == q, ('target witness', leaves, q, out))
                            check(len(realized) == 2 ** minimum[q], ('target cost', leaves, q, out))
                            accepted += 1
                        else:
                            verify_obstruction(leaves, q, out)
                            kind = out.kind.value
                            failures[kind] += 1
                            result['examples'].setdefault(kind, {'width': width, 'leaves': leaves,
                                'masses': [[value.numerator, value.denominator] for value in q],
                                'obstruction': inverse.json_value(out)})
        result['known_laws'].append({'width': width, 'trees': len(trees), 'supports': len(spaces), 'pairs': known_count})
        if target_count:
            result['target_laws'].append({'width': width, 'cases': target_count, 'accepted': accepted,
                                         'denominators': denominators})
    result['obstructions'] = dict(sorted(failures.items()))
    return result


def approximation_case(width, contexts, target):
    problem = approximate.embed_nearest_codeword(width, contexts, target)
    leaves = tuple(cube_word(leaf.prefix, leaf.length) for leaf in problem.codec.leaves)
    check(sum(problem.masses) == 1 and min(problem.masses) >= 0, ('invalid target', problem))
    check(all(not (q.denominator & (q.denominator - 1)) for q in problem.masses), ('non-dyadic target', problem))
    check(problem.scale > 0, ('nonpositive scale', problem))
    check(len(leaves) <= 1 + len(set(contexts)) * (width + 1), ('trie size', problem))
    for coefficients in product((0, 1), repeat=width):
        def parity(point):
            return sum(coefficient * (point // (2 ** i) % 2)
                       for i, coefficient in enumerate(coefficients)) % 2
        support = tuple(point + 2 ** width * parity(point) for point in range(2 ** width))
        observed = law(leaves, width + 1, support)
        variation = sum(abs(actual - wanted) for actual, wanted in zip(observed, problem.masses)) / 2
        distance = sum(parity(point) != bit for point, bit in zip(contexts, target))
        check(variation == problem.offset + problem.scale * distance,
              ('TV identity', width, contexts, target, coefficients, variation, problem))


def approximation_checks():
    totals = []
    for width in range(4):
        instances = 0
        for length in range(1, 4):
            for contexts in product(range(2 ** width), repeat=length):
                for target in product((0, 1), repeat=length):
                    approximation_case(width, contexts, target)
                    instances += 1
        totals.append({'width': width, 'instances': instances, 'objectives': instances * 2 ** width})
    randomizer = random.Random(20261015)
    for _ in range(100):
        width = randomizer.randrange(7)
        length = randomizer.randrange(1, 25)
        contexts = tuple(randomizer.randrange(2 ** width) for _ in range(length))
        target = tuple(randomizer.randrange(2) for _ in range(length))
        approximation_case(width, contexts, target)
    return {'exhaustive': totals, 'additional_seeded_instances': 100, 'seed': 20261015,
            'additional_max_rank': 6, 'additional_max_columns': 24}


def boundary_observations():
    cases = [
        ('float_singletons', {'width': 1, 'leaves': ['0', '1'], 'masses': [[0.5], [0.5]]}),
        ('boolean_numerators', {'width': 1, 'leaves': ['0', '1'], 'masses': [[True, 2], [True, 2]]}),
        ('whitespace_leaf', {'width': 2, 'leaves': [' 0', '01', '10', '11'], 'masses': [[1, 4]] * 4}),
        ('string_leaf_container', {'width': 1, 'leaves': '01', 'masses': [[1, 2], [1, 2]]}),
        ('object_leaf_container', {'width': 1, 'leaves': {'0': True, '1': True}, 'masses': [[1, 2], [1, 2]]}),
    ]
    answers = []
    with tempfile.TemporaryDirectory(prefix='inverse-review-') as directory:
        root = Path(directory)
        for name, payload in cases:
            source, response = root / f'{name}.json', root / f'{name}-result.json'
            source.write_text(json.dumps(payload))
            completed = subprocess.run([sys.executable, str(STUDY / 'inverse.py'), '--input', str(source),
                                        '--output', str(response)], capture_output=True, text=True)
            answers.append({'name': name, 'request': payload, 'exit_code': completed.returncode,
                            'response': json.loads(response.read_text()) if response.exists() else None})
    return answers


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    before = source_hashes()
    start = time.perf_counter()
    exact = exact_checks()
    print('Independent exact-law enumeration passed', flush=True)
    approximation = approximation_checks()
    print('Independent approximation identity checks passed', flush=True)
    boundaries = boundary_observations()
    after = source_hashes()
    check(before == after, ('study files changed during review', before, after))
    payload = {'date': '2026-10-15', 'python': platform.python_version(), 'source_sha256': before,
               'scientific_checks': 'pass', 'exact': exact, 'approximation': approximation,
               'cli_boundary_observations': boundaries, 'elapsed_seconds': time.perf_counter() - start,
               'scope': 'Finite literal oracle; distinct leaves and uniform linear sources. No general hardness proof or asymptotic timing claim.'}
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps({'status': payload['scientific_checks'], 'elapsed_seconds': payload['elapsed_seconds']}, indent=2))


if __name__ == '__main__':
    main()
