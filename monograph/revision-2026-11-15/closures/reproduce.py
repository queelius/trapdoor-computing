"""Exact enumeration and deterministic worked example; no random seed is used."""
from collections import Counter
from dataclasses import asdict
from fractions import Fraction
from itertools import permutations, product
import json
from math import factorial
from model import build, decode, evaluate, walk


def main():
    law_rows = []
    total_worlds = 0
    for n in range(4):
        reference = None
        words = list(product(range(2), repeat=n))
        worlds = 0
        for word in words:
            counts = Counter()
            for labels in permutations(range(1, 4), n):
                for pads in product(range(2), repeat=n):
                    artifact, secret = build(word, width=1, state_bits=2,
                                             labels=labels, pads=pads)
                    assert decode(artifact, secret) == word
                    observation = (artifact, walk(artifact),
                                   tuple(evaluate(artifact, q) for q in range(4)))
                    counts[observation] += 1
                    worlds += 1
            if reference is None:
                reference = counts
            assert counts == reference
        total_worlds += worlds
        artifacts = factorial(3) // factorial(3 - n) * 2 ** n
        assert len(reference) == artifacts
        assert set(reference.values()) == {1}
        law_rows.append(dict(length=n, payload_words=len(words),
                             worlds=worlds, complete_observations=artifacts,
                             conditional_probability=str(Fraction(1, artifacts)),
                             equal_laws=True))

    controls = {}
    for mode in ('independent', 'shared'):
        laws = []
        for word in ((0, 0), (0, 1)):
            counts = Counter()
            pad_choices = product(range(2), repeat=2) if mode == 'independent' else ((k, k) for k in range(2))
            for pads in pad_choices:
                a, _ = build(word, width=1, state_bits=2, labels=(1, 2), pads=pads)
                counts[tuple(row.token for row in a.entries)] += 1
            total = sum(counts.values())
            laws.append({tokens: Fraction(count, total) for tokens, count in counts.items()})
        support = set(laws[0]) | set(laws[1])
        tv = sum(abs(laws[0].get(v, 0) - laws[1].get(v, 0)) for v in support) / 2
        controls[mode] = dict(tv=str(tv), hypotheses=[[0, 0], [0, 1]],
                             laws=[{','.join(map(str, k)): str(v) for k, v in law.items()} for law in laws])
    assert controls['independent']['tv'] == '0'
    assert controls['shared']['tv'] == '1'

    a, secret = build((1, 1, 2), width=2, state_bits=3,
                      labels=(5, 2, 7), pads=(3, 0, 1))
    events = [dict(query=e.state, response=type(e.response).__name__,
                   fields=asdict(e.response)) for e in walk(a)]
    result = dict(configuration=dict(enumeration_width=1, enumeration_state_bits=2,
                                    enumeration_lengths=[0, 1, 2, 3],
                                    seed=None, randomness='exhaustive enumeration',
                                    table_order='increasing numeric state'),
                  laws=law_rows, total_worlds=total_worlds,
                  controls=controls,
                  original_failure=dict(requested=['a', 'a', 'b'], start=5,
                                        hash_a=3, states=[5, 6, 5],
                                        third_forced_payload='a',
                                        exhaustive_starts_and_hash_values=64),
                  example=dict(payloads=[1, 1, 2], labels=[5, 2, 7],
                               pads=[3, 0, 1], artifact=asdict(a),
                               secret_for_exposition=[asdict(p) for p in secret],
                               traversal=events, decoded=decode(a, secret)))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
