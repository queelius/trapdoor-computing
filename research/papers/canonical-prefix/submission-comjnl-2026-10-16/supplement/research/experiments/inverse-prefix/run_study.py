"""Reproduce the frozen exact inverse/approximate-boundary study."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import platform
import time

import inverse
import approximate


def literal_law(codec, basis):
    """Independent support enumeration, used only as a small validation oracle."""
    words = {0}
    for row in basis:
        words |= {x ^ row for x in tuple(words)}
    counts = [0] * len(codec.leaves)
    for x in words:
        for i, leaf in enumerate(codec.leaves):
            if all((x >> j & 1) == (leaf.prefix >> j & 1) for j in range(leaf.length)):
                counts[i] += 1
                break
        else:
            raise AssertionError('incomplete tree')
    return tuple(F(count, len(words)) for count in counts)


def target_vectors(leaves, i=0, remainder=F(1), prefix=()):
    if i == len(leaves):
        if remainder == 0:
            yield prefix
        return
    for value in (F(0),) + tuple(F(1, 1 << e) for e in range(leaves[i].length + 1)):
        if value <= remainder:
            yield from target_vectors(leaves, i + 1, remainder - value, prefix + (value,))


def run(config):
    known, targets, timing = [], [], {}
    start = time.perf_counter()
    for width in range(config['known_law_max_width'] + 1):
        pairs = target_count = accepted = 0
        failures = Counter()
        for codec in inverse.geometry.complete_codecs(width):
            truth = set()
            for space in inverse.geometry.all_subspaces(width):
                q = literal_law(codec, space.basis)
                truth.add(q)
                result = inverse.synthesize(codec, q)
                assert isinstance(result, inverse.Realization)
                assert literal_law(codec, result.space.basis) == q
                assert F(1, 1 << result.space.rank) == min(p for p in q if p)
                pairs += 1
            if width <= config['target_max_width']:
                for q in target_vectors(codec.leaves):
                    target_count += 1
                    result = inverse.synthesize(codec, q)
                    assert isinstance(result, inverse.Realization) == (q in truth)
                    if isinstance(result, inverse.Realization):
                        accepted += 1
                        assert literal_law(codec, result.space.basis) == q
                    else:
                        failures[result.kind.value] += 1
                        if result.kind is inverse.FailureKind.LINEAR_CONFLICT:
                            p = b = 0
                            for row, bit in result.equations:
                                p ^= row
                                b ^= bit
                            assert (p, b) == (0, 1)
        known.append({'width': width, 'pairs': pairs})
        if target_count:
            targets.append({'width': width, 'targets': target_count, 'accepted': accepted,
                            'obstructions': dict(sorted(failures.items()))})
    timing['inverse_and_oracle_seconds'] = time.perf_counter() - start

    approximate_results = []
    start = time.perf_counter()
    for width in range(config['nearest_codeword_max_input_rank'] + 1):
        instances = objectives = 0
        for length in range(1, config['nearest_codeword_max_columns'] + 1):
            for contexts in product(range(1 << width), repeat=length):
                for target in product((0, 1), repeat=length):
                    case = approximate.embed_nearest_codeword(width, contexts, target)
                    distances, tvs = [], []
                    for h in range(1 << width):
                        basis = tuple((1 << i) | ((h >> i & 1) << width) for i in range(width))
                        q = literal_law(case.codec, basis)
                        tv = sum(abs(x - y) for x, y in zip(q, case.masses)) / 2
                        distance = sum(((h & p).bit_count() % 2) != b for p, b in zip(contexts, target))
                        assert tv == case.offset + case.scale * distance
                        distances.append(distance)
                        tvs.append(tv)
                        objectives += 1
                    assert min(tvs) == case.offset + case.scale * min(distances)
                    instances += 1
        approximate_results.append({'input_rank': width, 'instances': instances, 'objectives': objectives})
    timing['approximate_and_oracle_seconds'] = time.perf_counter() - start

    large = []
    for width in config['large_comb_widths']:
        start = time.perf_counter()
        leaves = tuple(inverse.geometry.Leaf((1 << j) - 1, j + 1) for j in range(width))
        leaves += (inverse.geometry.Leaf((1 << width) - 1, width),)
        codec = inverse.geometry.PrefixCodec(width, leaves)
        q = tuple(F(1, 1 << leaf.length) for leaf in leaves)
        setup = time.perf_counter() - start
        start = time.perf_counter()
        result = inverse.synthesize(codec, q)
        seconds = time.perf_counter() - start
        assert isinstance(result, inverse.Realization) and result.space.rank == width
        start = time.perf_counter()
        assert inverse.geometry.rank_law(codec, result.space) == q
        check = time.perf_counter() - start
        large.append({'width': width, 'leaves': len(leaves), 'rank': result.space.rank,
                      'setup_seconds': setup, 'synthesis_seconds': seconds, 'rank_check_seconds': check})
    return {'config': config, 'known_laws': known, 'target_membership': targets,
            'nearest_codeword': approximate_results, 'large_comb': large, 'timing': timing,
            'python': platform.python_version(), 'status': 'pass',
            'timing_scope': 'One process; parsing/imports excluded. Large-comb setup and rank verification separate. No optimized external baseline or speed claim.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=Path(__file__).with_name('config.json'))
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run(json.loads(args.config.read_text()))
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k in ('known_laws', 'target_membership', 'nearest_codeword', 'status', 'timing')}, indent=2))


if __name__ == '__main__':
    main()
