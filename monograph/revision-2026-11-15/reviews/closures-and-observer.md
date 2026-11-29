# Independent AI review: closures, observer laws, retrieval boundary

Reviewed 2026-11-15 by the composition-investigation agent acting as a separate reviewer of the closure agent's work. This reviewer did not write the closure implementation, dossier, tests, or manuscript. The review does not count its own composition work as independently reviewed. This is independent AI review, not human review or proof-assistant verification. No source or manuscript changes were made by the reviewer.

## Verdict and scope

The repeated-payload construction, fresh-pad artifact law, conditional observation-alphabet inequality, orbit counterexample, and retrieval pushforward/transfer statements are sound at the written scope. No blocking mathematical finding remains after the integrating author added the explicit auxiliary-information and observer-strategy assumptions. The construction is an ordinary finite linked list with separately padded payloads. Its claimed information-theoretic guarantee is paid for by independent secret pads linear in the payload length; the draft says so clearly.

Reviewed files: `closures/README.md`, `model.py`, `reproduce.py`, `test_model.py`, `PRIOR-ART.md`, exact results; and `edition-2026-11-15/main.tex` sections `sec:list`, `sec:observer`, `sec:retrieval`, with the general interface/observer definitions for context. This is not a review of every theorem or bibliography entry in the edition. No native Ribbon implementation or benchmark was rerun. The source hashes below identify the reviewed snapshots.

## Findings

**Resolved, mathematical scope: auxiliary information and query selection.** The initial manuscript snapshot gave a fresh-pad law without conditioning on Z, despite introducing Z in the general observer model. Independence of pads from plaintext alone is insufficient once auxiliary information may contain the pads. The integrating author amended the law to specify independent uniform labels/pads conditional on every `(X=x,Z=z,N=n)`. The theorem now uses `H(X|N,Z,A,T)=H(X|N,Z)` and explicitly permits only query policies determined by `(A,Z)` and independent observer randomness. I re-read and verified that amendment. The controls now exclude revealed pads and client queries selected using private payload knowledge. These changes agree with the more explicit closure dossier.

**Low, implementation input validation: secret-state aliases.** In the initially reviewed `model.decode`, the pad word is checked with `_bounded`, but the pad's state is not. Python identifies `True` and `1.0` with integer dictionary key `1`; consequently a secret consisting of `Pad(True,1)` or `Pad(1.0,1)` successfully decodes a one-node artifact at integer state 1. Artifact state fields do enforce exact integer types. This does not invalidate the theorem, whose states are typed integers, but weakens the blanket description of malformed-field validation. Suggested repair: reject secret states failing `_bounded(key.state, 1 << a.state_bits)` and reject zero explicitly or through exact state-set equality; add bool/float/out-of-range tests. This finding was sent to the integrating author. Status of any subsequent fix is recorded in an addendum below.

**Scope boundaries checked, no defect found.** Widths w,b are fixed public configuration; length is revealed and conditioned on. A payload-dependent choice of additional metadata would require conditioning on it or proving its law, but no such choice is made in the theorem. The public root and successor chain reveal order; numeric sorting of rows does not hide the graph. The manuscript does not claim otherwise. The code validates one entire acyclic rooted list, rejecting orphans rather than supporting a general graph or multiple roots. Exact lookup tags intentionally reveal empty, unused and occupied states. The draft expressly withholds integrity, compact-decoder, native-hash, and access-hiding claims.

## Mathematical review

Traversal correctness follows by induction on occurrence index. Distinct nonzero states avoid overwritten rows and early termination; after n rows the explicit terminal is reached. Payload equality does not identify occurrence states, so the construction handles all repeated words. Empty lists, zero-valued payloads, ciphertext collisions, and maximal capacity all fit the model. The payload-only XOR predecessor fails on `(a,a,b)` because two equal increments cancel for every hash value, not merely on a collision event. The stated n+1 control-state lower bound is valid for deterministic autonomous traversal with a state-only stop predicate; it is properly qualified against external counters or other interfaces.

For fixed length n, every canonical valid public artifact identifies one ordered label sequence and, for each fixed plaintext x, one pad vector. Thus the conditional likelihood is exactly `1/((M)_n 2^(wn))`, independent of x and z under the amended law. Bayes' rule preserves the arbitrary conditional prior `P(X|Z,N)`. Adaptive queries do not invalidate this: the entire response function is already in A, so the transcript of an allowed strategy is a function of A,Z and independent strategy randomness. Arbitrary side information correlated with X is allowed, provided it does not violate the stated conditional key/layout law. The result does not assume uniform plaintexts.

The independent-pad control does not hide length or topology. It hides payloads only under the stated source/key law. The selected fixture prints its pads and therefore has no secrecy; the manuscript now says that. Reusing one pad exposes pairwise XOR, and using previously published pad material across builds violates the fresh-key law. A structurally valid payload-token modification changes the decoded payload undetected; no authenticity follows from structure validation.

The observation-alphabet inequality uses complete possible observations conditional on A,Z and follows from `I(X;T|A,Z)<=H(T|A,Z)`. It does not charge information in A to T. The four-bit orbit example reveals bits x1,x2,x3 through the labeled equality results. Its exact one-bit residual claim under uniform permutations follows because `(X,P)->(X XOR e0,P composed with tau)` preserves all released tables and the query token while swapping x0; the commutation relation is correct. Counting two reachable tokens does not bound the number of labeled observations across worlds. The manuscript correctly distinguishes its written full-permutation proof from finite enumeration and from restricted keyed-hash families.

The retrieval output law is exactly the pushforward of the declared query law through `q->v(q)W`. Uniform coefficients on a linear subspace yield equal fiber sizes and uniform image output. A full image span alone is insufficient, as the new three-query example shows. The decoder transfer inequality is the reverse triangle inequality followed by contraction of TV under deterministic maps. Fixed decoder and matched query universe are appropriate experimental controls. Requested seeds, successful rebuild seeds, physical zeroing, logical deletion and failed builds are distinguished. No general native-query hiding theorem is claimed.

## Executed checks and independent results

Re-ran the colleague's suite with

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s monograph/revision-2026-11-15/closures -v
```

All **14 tests passed**, including the command-level report integration test. Reading the coverage report did not substitute for these runs. I did not regenerate or claim independent coverage measurements.

An independent implementation, without importing `model.py`, represented artifacts as sorted integer tuples, followed actual successor links to decode, and enumerated all widths-one/state-bits-two worlds. It independently obtained:

| Length | Full observation count per plaintext | Total plaintext/label/pad worlds |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 6 | 12 |
| 2 | 24 | 96 |
| 3 | 48 | 384 |

All conditional artifact laws were equal across plaintexts, each valid observation had multiplicity one, all decoded words matched, and the total was **493 worlds**.

A second independent check used the nonuniform two-bit plaintext prior `(1/10,2/10,3/10,4/10)`, auxiliary information `Z=first plaintext bit`, all six two-state allocations, four independent pad choices, and an adaptive two-query policy depending on A,Z and its first response. In all **48 distinct `(A,Z,T)` cells**, the exact rational posterior was the prior conditioned on Z. Negative controls with `Z=pad` or observed query `1+plaintext_bit` recovered the bit completely, validating the need for the explicit exclusions rather than contradicting the theorem.

For the orbit argument, an independent four-bit translation-key enumeration checked all **256 input/key worlds**, finding **128 distinct complete `(token,tables)` observations**, each with exactly two possible inputs. This is a sanity check for the translation subfamily, not enumeration of all 16! permutations. The written symmetry argument establishes the larger family.

For retrieval, independent arithmetic reproduced raw counts `(2,1)` and TV distance **1/6** in the new example. Exhausting six ternary distributions with denominator two, four endpoint laws, and all eight deterministic ternary-to-binary decoders checked **10,368** instances of the decoder transfer inequality. These finite checks supplement its elementary general proof.

## Reproducible independent-law check

This self-contained standard-library script reproduces the consequential independent artifact, side-information and adaptive-query checks. It deliberately does not call the implementation under review.

```python
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product


def artifact(word, labels, pads):
    n = len(word)
    rows = tuple(sorted((u, x ^ k, labels[i + 1] if i + 1 < n else 0)
                        for i, (u, x, k) in enumerate(zip(labels, word, pads))))
    return (1, 2, labels[0] if n else 0, rows)


def responses(a):
    rows = {u: (c, v) for u, c, v in a[3]}
    return tuple(('end',) if q == 0 else ('node', *rows[q])
                 if q in rows else ('noise',) for q in range(4))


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
print('493 worlds; 48 side-information/adaptive posterior cells: passed')
```

## Review limitations and disposition

This review supports the named elementary claims and finite implementation. It does not establish novelty, practical storage advantage, confidentiality of a compact hash backend, cryptographic security under key reuse, robustness under attacker mutation, or a theorem for all native retrieval queries. It supplies no human approval or publication authorization. The low-severity type-validation finding does not affect mathematical readiness for the stated typed model; either repair it or narrow implementation validation wording before describing hostile-input robustness. Public release still requires the integrating author's broader manuscript, bibliography and rendering checks.

## Reviewed snapshot SHA-256 hashes

- `monograph/revision-2026-11-15/closures/README.md`: `7c23289b6fb992f869c5df6d1fc905995e2ba5437686e0b84a6532ad9d23625c`
- `monograph/revision-2026-11-15/closures/model.py`: `29e23f9735ebfcf5a690735fb0c61c22b18467dd1c1eda6c25fbf780b80ae5d1`
- `monograph/revision-2026-11-15/closures/reproduce.py`: `4d2d5b3e22c2565243217fa7e23ce913ebad8c00363e003f4903981a2ab13c00`
- `monograph/revision-2026-11-15/closures/test_model.py`: `28f93f0d3124c7a70461424801f51b853df38688dd65c976e4969f7ca77d1253`
- `monograph/edition-2026-11-15/main.tex`: `6b15f40c0ff841c50b2994aac7451cc3ea81be44d3324e7f0a68320904aacd48`

## Fix verification addendum

The integrating author added `_bounded(key.state, 1 << a.state_bits)` to `decode` and a regression test for numeric aliases and out-of-domain states. I independently reran the full suite: **15 tests passed**. A separate direct check rejected `True`, `1.0`, `-1`, `0`, `2`, and `'1'` as secret states for a one-node state-width-one artifact at state 1, while the genuine integer-state secret still decoded correctly. The low-severity finding is **resolved**. No outstanding blocking finding remains within the review scope.

The complete independent check program is now `check_closures_observer.py` in this review directory, with exact output in `closures-observer-results.json`. Run `python3 monograph/revision-2026-11-15/reviews/check_closures_observer.py` from the repository root. It covers all independent finite checks described above and imports no implementation under review. This is review evidence, not another implementation of a production list API. It ran successfully after the fix. No extra package or seed is required.

Verified updated snapshots:

- `monograph/revision-2026-11-15/closures/model.py`: `29e23f9735ebfcf5a690735fb0c61c22b18467dd1c1eda6c25fbf780b80ae5d1`
- `monograph/revision-2026-11-15/closures/test_model.py`: `28f93f0d3124c7a70461424801f51b853df38688dd65c976e4969f7ca77d1253`
- `monograph/revision-2026-11-15/reviews/check_closures_observer.py`: `d245fece08b3020a81111ef0a0d4102714dd4f2d95ae9e50e27d0e8d289146bc`
- `monograph/edition-2026-11-15/main.tex`: `d0193c6be0fb788ed866fec0a5abc3eed6341740cae0539c2083609679918502`
