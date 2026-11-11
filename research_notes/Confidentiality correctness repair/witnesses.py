"""Reproduce finite witnesses; uses only Python's standard library.

All enumerated worlds have equal weight. Posterior integer counts are exact;
entropy displays use floating-point logarithms. No random seed is needed.
"""
from collections import Counter, defaultdict
from collections.abc import Hashable, Iterable, Mapping
from fractions import Fraction
from itertools import permutations
from math import log2
import json


def posterior_counts(observations: Iterable[tuple[Hashable, Hashable]]) -> dict:
    fibers = defaultdict(Counter)
    for secret, observation in observations:
        fibers[observation][secret] += 1
    return dict(fibers)


def conditional_entropy(observations: Iterable[tuple[Hashable, Hashable]]) -> float:
    fibers = posterior_counts(observations)
    total = sum(sum(counts.values()) for counts in fibers.values())
    if not total:
        raise ValueError('a probability model needs at least one world')
    return sum(count / total * log2(sum(counts.values()) / count)
               for counts in fibers.values() for count in counts.values())


def tv(p: Mapping[Hashable, Fraction], q: Mapping[Hashable, Fraction]) -> Fraction:
    return sum((abs(p.get(x, 0) - q.get(x, 0)) for x in p.keys() | q.keys()),
               Fraction(0)) / 2


def orbit_witness(bits: int, encoders: Iterable[tuple[int, ...]]) -> dict:
    size = 1 << bits
    bare, full = [], []
    max_orbit = 0
    for encoder in encoders:
        inverse = [0] * size
        for x, c in enumerate(encoder):
            inverse[c] = x
        tables = tuple(tuple(encoder[inverse[c] ^ ((inverse[c] >> j) & 1)]
                             for c in range(size)) for j in range(1, bits))
        for x, c in enumerate(encoder):
            bare.append((x, c))
            full.append((x, (c, tables)))
            reached, pending = {c}, [c]
            while pending:
                value = pending.pop()
                for table in tables:
                    nxt = table[value]
                    if nxt not in reached:
                        reached.add(nxt)
                        pending.append(nxt)
            max_orbit = max(max_orbit, len(reached))
    fibers = posterior_counts(full)
    return {
        'bits': bits, 'worlds': len(full), 'max_orbit': max_orbit,
        'bare_token_residual_bits': conditional_entropy(bare),
        'full_view_residual_bits': conditional_entropy(full),
        'posterior_support_sizes': sorted({len(v) for v in fibers.values()}),
        'uniform_posteriors': all(len(set(v.values())) == 1 for v in fibers.values()),
    }


def run_witnesses() -> dict:
    image = {0: Fraction(1, 2), 1: Fraction(1, 2)}
    ambient = {i: Fraction(1, 4) for i in range(4)}
    tag, hidden_bit, tokens = [], [], Counter()
    for t in range(2):
        for b in range(2):
            for k in range(2):
                c = (t, b ^ k)
                tag.append((t, c))
                hidden_bit.append((b, c))
                tokens[c] += 1

    # Coordinate zero is the low-order bit. A(x0,x1)=(x1,x0 XOR x1).
    def matrix_a(x: int) -> int:
        return (x >> 1) | (((x & 1) ^ (x >> 1)) << 1)

    first, second, pair = [], [], []
    translations_correct = True
    for x in range(4):
        for k in range(4):
            c0, c1 = x ^ k, matrix_a(x) ^ k
            first.append((x, c0))
            second.append((x, c1))
            pair.append((x, tuple(sorted((c0, c1)))))
            translations_correct &= matrix_a(c0) ^ matrix_a(k) ^ k == c1

    cancellations = sum(((key ^ hashed) ^ hashed) == key
                        for key in range(16) for hashed in range(16))
    image_entropy = conditional_entropy((x, None) for x in image)
    singleton_size = 1
    singleton_ratio = (conditional_entropy([(0, None)]) / log2(singleton_size)
                       if singleton_size > 1 else None)
    return {
        'model': 'exact equally weighted finite worlds; floating entropy displays',
        'support': {
            'image_tv': str(tv(image, image)),
            'ambient_tv': str(tv(image, ambient)),
            'image_entropy_bits': image_entropy,
            'ambient_normalized_entropy': image_entropy / log2(len(ambient)),
            'singleton_entropy_ratio': singleton_ratio,
        },
        'tag': {
            'token_counts': [tokens[c] for c in sorted(tokens)],
            'tag_residual_bits': conditional_entropy(tag),
            'hidden_bit_residual_bits': conditional_entropy(hidden_bit),
        },
        'orbit_translations_4bit': orbit_witness(
            4, (tuple(x ^ key for x in range(16)) for key in range(16))),
        'orbit_all_permutations_3bit': orbit_witness(3, permutations(range(8))),
        'rekey': {
            'single_token_residual_bits': [conditional_entropy(first), conditional_entropy(second)],
            'unordered_pair_residual_bits': conditional_entropy(pair),
            'translation_correct_everywhere': translations_correct,
        },
        'xor_list': {'tested_initial_key_hash_pairs': 256, 'returned_to_start': cancellations},
    }


if __name__ == '__main__':
    print(json.dumps(run_witnesses(), indent=2, sort_keys=True))
