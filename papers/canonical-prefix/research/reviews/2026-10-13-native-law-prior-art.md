# Native Ribbon laws after logical-row deletion: primary-source comparison

Date: 2026-10-13. Worktree baseline: `c61df92b13ad2877596450f20c1646746f1bc05a`.
Pinned native source: `be92fa6f1ea982f0758851e830e3a9aee94ee357`.
Scope: indexed logical-row deletion followed by a **successful, nonempty rebuild**;
fixed prescribed representatives, fixed decoder, and one common finite key law
supported outside the original member set. No physical-cell erasure interpretation
is imported. This supplements the [native correspondence audit](2026-10-13-deletion-native-mapping.md).

**Outcome.** The inspected primary results offer useful random-matrix and parity
tools, but do not establish the actual fixed-artifact nonmember law after these
rebuilds. The most useful narrower target is a certificate for the parity tests
actually induced by successful rebuilt artifacts. Independent fair coefficients,
random programmed values, and randomized free variables are different hypotheses.
The elementary window decomposition and affine-mixture uniformity criterion are
already in [theory-notes](../theory-notes.md); neither is a new result here.
Priority for a construction-specific all-deletion certificate remains unresolved.

## Exact object of comparison

For deletion set `E`, denote the emitted native artifact by `z_E`, its retained
seed by `s_E`, and its surviving logical-value span by `W_E`. The code-backed
identity `span(z_E)=W_E` is established by the correspondence audit. With fixed
finite law `D` on keys, the actual law is the pushforward
`P_E=Law_D(lookup(z_E,key))`. It has no construction randomness once `z_E` is
fixed. The decoded law is the pushforward through the same decoder.

The exact comparison uses the *same* `D` before and after deletion. Its support
outside the original member set ensures nonmembership for all survivor sets.
Sampling anew from each survivor set's complement would change the experiment.
Representatives are chosen once for the original indexed rows; a rebuild retains
the surviving words rather than reoptimizing them. Empty survivors are excluded
because the literal builder rejects empty input.

## Inspected primary sources and claim overlap

The adjacent [source records](native-law-source-records.json) provide versions,
inspection depth, access failures, and the existing ledger IDs reused here.

- **`ribbon2026`:** [Ribbon, JACM 73(1), Article 7](https://publikationen.bibliothek.kit.edu/1000191446/177619178).
  Inspected §2's random start/coefficient functions, §4 Algorithms 2–3, §5.1,
  and §5.4 Lemma 5.4/proof. Standard retrieval zero-initializes its solution;
  homogeneous filtering instead randomizes free variables. Its false-positive
  identity uses query membership in the span of **training coefficient rows**,
  together with random-solution averaging. This is not the physical **word**
  span of a fixed programmed map. Notable practical caveat: footnote 19 replaces
  theoretical random free assignments by deterministic arithmetic assignments.
  Neither the theorem nor this implementation caveat proves the pinned native law.

- **`random-band2019`:** [Dietzfelbinger–Walzer, ESA 2019, Article 39](https://drops.dagstuhl.de/storage/00lipics/lipics-vol144-esa2019/LIPIcs.ESA.2019.39/LIPIcs.ESA.2019.39.pdf).
  Inspected abstract, §§1.1–1.2 and their independent-row/random-block model.
  The source gives full-row-rank and solution-time guarantees for random band
  matrices, while its retrieval contract leaves nonmember outputs unrestricted.
  A successful full-row-rank build constrains member correctness; it does not
  by itself determine output frequencies on a declared nonmember key law.
  The 2026 Ribbon paper identifies the earlier work as part of its lineage.

- **`rb-okvs2023`:** [Bienstock et al., USENIX Security 2023](https://www.usenix.org/system/files/usenixsecurity23-bienstock.pdf).
  Inspected §2.1 Definitions 3–4, §3.1 Algorithm 1 and Theorem 1, Appendix A.2.
  Random decodings assume uniformly random programmed values, random oracles,
  and an encoding produced by the randomized procedure. Doubly oblivious
  encoding uses random free variables. The proof yields a uniform non-input
  decoding except for an all-zero random coefficient band. Fixed repeated codec
  words, zero free cells, and deterministic shared hashing do not satisfy those
  premises. Conditioning on one emitted encoding changes the law being asserted.

- **`bloomier2008`:** [Charles–Chellapilla, arXiv:0807.0928v1](https://arxiv.org/pdf/0807.0928).
  Inspected §2.1, Algorithms 1–2 and Proposition 1. A separately chosen third
  query hash supplies an independent additive mask for nonmembers. This can
  flatten raw outputs in that random-hash experiment without relying on local
  word-span mixing. The pinned Ribbon lookup has no corresponding additive
  query mask. The mechanism is established prior art, not a theorem transferable
  to the current backend.

- **`small-bias1993`:** [Naor–Naor, author-hosted manuscript](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf).
  Inspected §2 Definitions 2.1–2.3 and Theorem 2.1/proof, plus §4 Lemma 4.1/proof.
  Nonempty parity biases control distance from uniform by Fourier expansion and
  Cauchy–Schwarz. The source's variation convention is **L1**, twice our TV.
  A uniform bound `epsilon` on all nontrivial output parities yields
  `TV <= (1/2) sqrt(2^r-1) epsilon`. Linear tests pull back through linear
  output maps. Applying these standard tools requires evidence for the actual
  query law; small bias is not supplied by naming a hash or observing full rank.

- **`okvs2021`:** [Garimella et al., ePrint 2021/883](https://eprint.iacr.org/2021/883).
  Rechecked primary abstract and metadata, including revision 2021-11-30.
  The PDF request returned an internal error. Detailed random-decoding claims
  above are therefore grounded in the accessible RB-OKVS primary text instead.
  This record is not a full-paper inspection.

## A literal shared-hash obstruction to transferring fair conditional tails

The following is a local code deduction, not a claim found in those papers.
The pinned `row_spec_for` uses one 64-bit value

```text
h = membership_fingerprint(key) XOR seed
B = (h >> 32) mod K,       K = num_rows - 63
q = h * 0xbf58476d1ce4e5b9 mod 2^64
q = q XOR (q >> 31)
C = q OR 1
T = q >> 1                 (the 63 free coefficient bits)
```

For positive `K`, the exceptional `num_rows=64` case also gives `B=0`.
The odd multiplication and XOR-right-shift are bijections on 64-bit words.
Consequently, **under the added idealization that `h` is uniformly distributed
on all 64-bit words**, `T` is marginally uniform on 63 bits. But it need not be
uniform conditional on `B`.

Write `k_b = |{t in {0,...,2^32-1}: t mod K=b}|`. At a positive-weight start,
`p_b=k_b/2^32` and there are exactly `N_b=2^32 k_b` admissible `h` values.
Therefore the conditional support of `T` has at most `N_b` points and

```text
TV(Law(T | B=b), Uniform(F2^63))
  >= max(0, 1 - N_b/2^63)
  >= max(0, 1 - 2 ceil(2^32/K)/2^32).
```

This follows by testing the support event. The entropy version is equally
simple: joint entropy of `(B,T)` is at most 64, whereas independence with
uniform `T` would require `63+H(B)` bits. For `H(B)>1`, independence is
impossible. Thus even an ideal uniform fingerprint cannot justify independent
start and fair conditional tails for this exact 64-bit mapper when there are
more than two nearly equally weighted starts.

**This is not a lower bound on raw-output TV.** The stored words map those
63 coefficients into at most 32 output bits, and a projection can discard the
dependence completely. Full conditional coefficient-TV can be large while all
realized output parity tests are small. A certificate should therefore inspect
the relevant parity masks rather than demand closeness of the full 63-bit tail
law. The actual finite `D` need not even induce uniform `h`; the idealization
above isolates an obstruction already present before fingerprint quality is
considered.

Code locations inspected: `artifact/include/lapidary/retrieval/ribbon_retrieval.hpp`
lines 77–108 and 201–285; `artifact/include/lapidary/detail/fingerprint_hash.hpp`.
The latter is fixed FNV-1a followed by SplitMix64-style finalization, not a
sampled random function. Rebuild seeds come from `mt19937_64` initialized by
the configured builder seed, with retries selected by verified success. These
literal choices differ from fresh independent start/coefficient functions.

## Useful sufficient hypotheses and their boundaries

1. **Fix the actual artifact and measure its realized parity tests.** For each
   nonzero functional `ell` on `W_E`, its tail test in window `b` has mask
   `(ell(z_{E,b+j}))_{j=1..63}`. Bound signed expectations under the *actual*
   conditional query law and combine with the leading sign `(-1)^ell(z_{E,b})`.
   Standard Fourier bounds then apply to the output law. Only realized masks
   are needed; a claim for all deletions must quantify over every admitted
   successful rebuild. This is a useful restricted hypothesis, not proof that
   this particular hash/query family satisfies it.

2. **State the random experiment before using a random-construction theorem.**
   Under genuinely independent random functions, a key disjoint from all training
   keys can retain its fresh random row after success conditioning that depends
   only on training entries. That elementary independence argument has no
   automatic analogue for a pinned deterministic finite-key pushforward. Also,
   fair fresh query coefficients still leave the already-known affine-window
   mixture to analyze; they do not make global output uniform by themselves.

3. **Separate one survivor set from worst-case deletion.** A high-probability or
   mean bound for one preselected training set does not bound the maximum over
   adversarially selected deletions. A proof needs simultaneous control, a valid
   union bound with the size of the family, or an explicit restriction on how
   deletion sets are chosen. Conditioning on success alone supplies none of
   these. Fixed representatives also preclude importing random-value averaging.

4. **Keep decoder guarantees at their correct resolution.** Raw-output TV to
   `Uniform(W_E)` transfers through a fixed decoder by contraction. Conversely,
   decoded uniformity does not establish raw uniformity. A decoder quotient can
   require fewer parity tests than all raw output coordinates, but that is a
   different, explicitly decoder-dependent certificate.

For an unrestricted finite `D`, a point mass on a nonmember key yields a point
mass output and distance `1-2^(-dim W_E)` from `Uniform(W_E)`. A useful universal
small-error claim therefore needs a restriction or certificate for `D`; rank,
successful rebuilding, and nonmembership alone cannot provide it.

## Search and verification limits

Searches included Ribbon nonmember uniformity, random-band/small-bias retrieval,
fixed OKVS random decodings, and free-variable nonmember laws. Results included
irrelevant spectral random-band-matrix papers and protocol papers restating
OKVS definitions. These were not used as evidence. The search was targeted,
not exhaustive; lack of a directly matching hit is **not** evidence of novelty.
No construction-specific bound for the pinned deterministic hash under all
logical-row deletions was established by this review.

Ribbon and small-bias PDFs were also downloaded and locally extracted with
`pdftotext -layout`. A direct USENIX download returned HTTP 403, but the web
reader exposed the definitions, algorithm, theorem and complete A.2 proof.
The initial extraction ran while a download was incomplete and failed; after
completion, both available local PDFs extracted successfully. Screenshot
requests were not used to claim visual inspection.

An inline exhaustive arithmetic check covered 130 synthetic cases (word widths
3–12 and 1–13 starts), checking permutation mixing, exactly two preimages per
tail, and conditional support upper bounds. All passed. These are reduced-width
sanity checks, not native C++ tests or evidence of 64-bit output uniformity.
No implementation or manuscript changed; no unit/integration suite was run for
this documentation-only review. The parent task owns native validation.
