"""Independent exact checks; no imports from the implementation under review."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
import json


def artifact(word, labels, pads):
    n = len(word)
    rows = tuple(sorted((u, x ^ k, labels[i + 1] if i + 1 < n else 0)
                        for i, (u, x, k) in enumerate(zip(labels, word, pads))))
    return (1, 2, labels[0] if n else 0, rows)


def responses(a):
    rows = {u: (c, v) for u, c, v in a[3]}
    return tuple(('end',) if q == 0 else ('node', *rows[q])
                 if q in rows else ('noise',) for q in range(4))


def tv(p, q):
    return sum(abs(a - b) for a, b in zip(p, q)) / 2


def push(p, decoder):
    return tuple(sum((p[i] for i in range(3) if decoder[i] == y), F())
                 for y in range(2))


def main():
    counts = []
    for n in range(4):
        laws = []
        for word in product(range(2), repeat=n):
            law = Counter()
            for labels in permutations(range(1, 4), n):
                for pads in product(range(2), repeat=n):
                    a = artifact(word, labels, pads)
                    law[(a, responses(a))] += 1
                    rows = {u: (c, v) for u, c, v in a[3]}
                    secret, cur, decoded = dict(zip(labels, pads)), a[2], []
                    while cur:
                        c, nxt = rows[cur]
                        decoded.append(c ^ secret[cur])
                        cur = nxt
                    assert tuple(decoded) == word
            laws.append(law)
        assert all(law == laws[0] for law in laws)
        assert set(laws[0].values()) == {1}
        counts.append((n, len(laws[0]), sum(sum(law.values()) for law in laws)))
    assert counts == [(0, 1, 1), (1, 6, 12), (2, 24, 96), (3, 48, 384)]

    prior = {(0, 0): F(1, 10), (0, 1): F(2, 10),
             (1, 0): F(3, 10), (1, 1): F(4, 10)}
    post = defaultdict(Counter)
    for word, p in prior.items():
        for labels in permutations(range(1, 4), 2):
            for pads in product(range(2), repeat=2):
                a, z = artifact(word, labels, pads), word[0]
                q1 = (a[2] + z) % 4
                answer = responses(a)[q1]
                q2 = answer[-1] if answer[0] == 'node' else 0
                transcript = (q1, answer, q2, responses(a)[q2])
                post[(a, z, transcript)][word] += p / 24
    for (_, z, _), masses in post.items():
        total = sum(masses.values())
        ztotal = sum(p for word, p in prior.items() if word[0] == z)
        for word, p in prior.items():
            assert masses[word] / total == (p / ztotal if word[0] == z else 0)
    assert len(post) == 48

    bad_pad, bad_query = defaultdict(set), defaultdict(set)
    for x, k in product(range(2), repeat=2):
        bad_pad[(x ^ k, k)].add(x)
        bad_query[(x ^ k, 1 + x)].add(x)
    assert all(len(s) == 1 for s in bad_pad.values())
    assert all(len(s) == 1 for s in bad_query.values())

    observations = defaultdict(set)
    for x, k in product(range(16), repeat=2):
        tables = tuple(tuple(((c ^ k) ^ (((c ^ k) >> j) & 1)) ^ k
                             for c in range(16)) for j in (1, 2, 3))
        c = x ^ k
        observations[(c, tables)].add(x)
        assert all((tables[j - 1][c] != c) == bool((x >> j) & 1)
                   for j in (1, 2, 3))
    assert len(observations) == 128
    assert all(len(xs) == 2 for xs in observations.values())

    laws = [(F(a, 2), F(b, 2), F(2 - a - b, 2))
            for a in range(3) for b in range(3 - a)]
    cases = 0
    for p0, pe, r0, re in product(laws, repeat=4):
        for decoder in product(range(2), repeat=3):
            left = abs(tv(push(p0, decoder), push(pe, decoder))
                       - tv(push(r0, decoder), push(re, decoder)))
            assert left <= tv(p0, r0) + tv(pe, re)
            cases += 1
    assert cases == 10368
    outputs = Counter(sum(a * b for a, b in zip(v, (1, 0))) % 2
                      for v in ((0, 0), (0, 1), (1, 0)))
    assert outputs == Counter({0: 2, 1: 1})
    assert tv((F(2, 3), F(1, 3)), (F(1, 2), F(1, 2))) == F(1, 6)
    return {'artifact_counts_columns': ['length', 'observations', 'worlds'],
            'artifact_counts': counts, 'worlds': 493,
            'nonuniform_prior': [str(p) for p in prior.values()],
            'sideinfo': 'first payload bit', 'adaptive_posterior_cells': 48,
            'posterior_identity_verified': True,
            'negative_controls': {'revealed_pad_posterior_support': 1,
                                  'plaintext_query_posterior_support': 1},
            'orbit_translation_worlds': 256, 'orbit_observations': 128,
            'orbit_posterior_support': 2, 'transfer_cases': cases,
            'raw_counts': dict(outputs), 'raw_tv_to_uniform': '1/6',
            'scope': 'Exact finite checks; full-permutation orbit claim uses written proof.'}


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
