# Short-paper contribution assessment

Alexander Richard Towell. Internal primary-source review, 2026-10-14.
Scope: the existing native rebuilding result and the exact prefix-realization
backup. No experiments, manuscript edits, publication, or contact were performed.
Reading boundaries and searches are in [paper-source-records.json](paper-source-records.json).

**Recommendation: GO to prepare a compact prefix-realization application/theorem
note; CONDITIONAL for the native rebuilding note, with lower priority.** Neither
judgment predicts acceptance. The native certificate has an explicit published
Fourier reduction and no measured efficiency advantage. The prefix theorem uses
elementary tools, but no literal published equivalence was established in this
review. Simplicity is not a reason to reject that theorem as a short contribution.
No historical-first claim is warranted by either search.

## Native rebuilding: useful observation, weak standalone paper gate

The defensible result is the existing finite-family finding: keeping 192 cells
and the actual successful mapper fixed permits a decoded difference certificate
for every one of 256 single deletions, despite substantial individual-law bias.
The maximum B is `8343/131072`, and actual maximum TV is `365/16384`. This is
supported by 516 genuine artifacts across the two regimes, not 516 independent
fixture families. B is slower than exact Fourier evaluation and native counting;
it requests the same 57,781 nonzero parity masks as exact Fourier evaluation.
These facts come from the [dossier](../dossiers/fixed-geometry.md), not a new run.

The closest retrieval sources do not promise uniform nonmember output for this
construction. ESA 2019 §1.2 leaves nonmember answers unrestricted. JACM Ribbon
§4 explicitly describes zero free cells in Standard Ribbon; §5.1 and Lemma 5.4
analyze a different homogeneous-filter construction with randomized solutions.
Its probability averages construction randomness. The pinned deterministic
codec words and fixed finite traffic law therefore do not refute that theorem.
[ESA 2019](https://drops.dagstuhl.de/storage/00lipics/lipics-vol144-esa2019/LIPIcs.ESA.2019.39/LIPIcs.ESA.2019.39.pdf),
[Ribbon 2026](https://publikationen.bibliothek.kit.edu/1000191446/177619178).

RB-OKVS provides a closer *stated* nonmember objective, but its Definitions 3–4
sample programmed values uniformly, and Algorithm 1 randomizes free variables.
These assumptions do not describe a frozen zero-free solution with fixed prefix
representatives.
[RB-OKVS 2023, §2.1 and §3.1](https://www.usenix.org/system/files/usenixsecurity23-bienstock.pdf).
Ordinary AMQ conversion tests a random fingerprint; its usefulness does not
require the raw returned word to follow our span law.
[Ribbon 2026, §1.5](https://publikationen.bibliothek.kit.edu/1000191446/177619178).

**An explicit published reduction for B.** Steinke–Vadhan–Wan §2.4, Lemma 2.1
states Fourier inversion and the expectation identity for general matrix-valued
functions; §2.6, Lemma 2.3 uses Fourier mass and bias to bound expectation error.
Specialize the general identity to a scalar function

`F_(s,T)(c) = 1{dec(Y_E(s,c)) in T} - 1{dec(Y_0(s,c)) in T}`.

Its Fourier coefficients are exactly the already-subtracted `d_(s,T,h)`.
Taking expectations under each start's coefficient law, retaining the constant
term, and bounding the remaining terms individually gives

`|G_T + sum_(s,h!=0) d_(s,T,h) J_s(h)|`
`<= |G_T| + sum_(s,h!=0) |d_(s,T,h)| |J_s(h)|`.

Maximizing over decoder events is the finite-space characterization of TV.
This is the existing subset B, with mask-dependent rather than common bias
envelopes. This reduction is our inference from the cited general identity,
not a claim that its authors studied Ribbon. Their branching-program Fourier
growth results are unnecessary. Thus subtraction before bounding is an
application of an existing method, not a new general certificate theorem.
[Published paper, Lemmas 2.1 and 2.3](https://theoryofcomputing.org/articles/v013a012/v013a012.pdf).

Naor–Naor §2, Theorem 2.1 already supplies the parity-energy/L1 bound underlying
A; its L1 convention is twice this project's TV. Affine-prefix indicators are
products of bit-equality indicators. The zero-free difference rank bound follows
from nested pivot sets and the homogeneous solution's free coordinates. None
of these elementary steps supplies small native bias or deletion stability.
[Naor–Naor](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf).

The external question is intelligible: a client that deliberately assigns
semantics to nonmember replies may want their class frequencies to survive a
rebuild. Stable bias can serve that objective, although it does not establish
calibration. The concrete paper blocker is **scope and significance**, not an
unproved assertion that no result is novel: four deliberately selected small
fixtures, one finite two-byte traffic law, and an internally chosen `1/8`
tolerance do not establish a generally reliable rebuilding policy or a deployed
need. The synthetic nested-system TV=1 witness rules out that general theorem.
The matched cost result removes an efficiency rationale for the certificate.

Accordingly, this could support a modest case-study/diagnostic note if its audience
values fixed-artifact nonmember semantics. It is **NO-GO as a new algorithm,
general stability theorem, or correction of Ribbon's published guarantees**.
Do not spend the one remaining experiment merely trying to obtain a larger
positive count; none was consumed by this review. Existing results fit naturally
as a construction-specific section of a codec paper.

## Prefix backup: assess the exact theorem, not its easier neighbors

The [canonical derivation](../derivations/canonical-realizability.md) proves:
for a complete finite binary prefix decoder with distinct leaf identities and
`U <= F_2^L`, there is a basis `B` of U and a linear map T such that
`T(b)` is the zero-padded canonical word for `dec(b)` and
`dec(T(u))=dec(u)` for every u in U. Therefore `T(U)` is generated by canonical
leaf words and has the same decoded uniform-subspace law. For any realizable
law q, the minimum dimension and minimum number of nonzero canonical generators
are both `k = -log2(min_(q_y>0) q_y)`.

The inspected closest results have specific, different conclusions:

| Primary result | What matches | What it does not supply |
| --- | --- | --- |
| [Gluesing-Luerssen 2015, §2, equation (2.12), Theorem 2.4](https://arxiv.org/pdf/1304.1207) | The counts `|U intersect leaf|` are partition-enumerator coefficients; character duality is established. | An image subspace generated by canonical leaf words, a pointwise decoder-preserving T, or minimum realizing dimension. The theorem relates a code and its dual under compatible partitions. |
| [Barg–Purkayastha 2009, §1-A](https://arxiv.org/pdf/cs/0702033) | Uniformity of projections on initial coordinate segments; ordered orthogonal arrays and ordered-code duality. | Arbitrary unequal-depth labeled leaf partitions or their canonical realization. NRT shape is determined by nonzero positions, not a word-dependent decoder stopping leaf. |
| [Welsh 1969, §2, Rado's theorem and Perfect's corollary](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf/transversal-theory-and-matroids.pdf) | Spanning representative selection inside a supplied subspace; exact overlap with the fixed-label feasibility problem. | A map to a different, potentially smaller span, preservation of all input labels under that map, or minimization over all spans realizing one law. |

**No literal equivalence to the canonical witness theorem was established.**
It would be inaccurate to call that statement already proved by Rado–Perfect,
MacWilliams identities, or ordered-array duality. Its proof uses an adapted basis
of the flag `span{u: decoded length(u)>=j}`. The minimum-count argument separately
projects to the deepest hit leaf, then uses the smallest positive mass as a
dimension lower bound. These are elementary arguments, but their elementary
ingredients do not identify a published source for their exact combined result.
The targeted search is not a literature-completeness claim.

There is a concrete mathematical use independent of an unpublished manuscript:
**all realizable output laws of this fixed decoder can be sought among spans of
its finitely many canonical leaf words**, with k generators for a law whose
smallest positive mass is `2^-k`. This is a normal form and sharp representation
bound for linearly generated randomness consumed by a variable-length decoder.
Exhaustively trying canonical subsets is consequently a finite inverse test;
this last observation is a direct corollary, not a polynomial-time synthesis
claim. The witness-based affine-fiber algorithm is already polynomial in the
explicit basis and leaf-list input size.

**GO to draft this as the main short theorem.** No unresolved mathematical
blocker was identified in the existing proof's stated scope, and no additional
experiment is necessary to state the result. A plausible compact package is the
canonical-map theorem, sharp count, witness algorithm, and minimal fixed-label
counterexample. The [fixed-label derivation](../derivations/fixed-label-feasibility.md)
can supply a short boundary remark; its Rado–Perfect and projected-code-distance
reductions should be credited, not presented as separate novel foundations.

The substantive limitation is that changing the span may change the training
label multiset. The theorem does not optimize a fixed application's stored
outputs, allow prohibited reject labels, or establish the actual law of Ribbon
queries. Its polynomial algorithm starts from a witnessing subspace; arbitrary
target-law recognition has no polynomial bound here. These are concrete claim
boundaries. If the desired paper must solve one of those stronger problems,
the current result is insufficient. If a small normal-form theorem is acceptable,
the existing evidence is enough to prepare a self-contained manuscript without
launching another research program.

## Inspection limits

Fresh primary text was inspected only in the sections recorded in the JSON.
The native equivalence is to published general Fourier identities, not a
published experiment matching these four fixtures. Canonical-related searches
also returned unrelated machine-learning, quantum-coding, and poset-isometry
work; title similarity was not treated as theorem evidence. Existing descriptions
of independent proof checks and native measurements were read, not rerun. No
test or coverage result is claimed for this prose review.
