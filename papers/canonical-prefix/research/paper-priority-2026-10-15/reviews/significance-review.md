# Independent mathematical and significance review

Review date: 15 October 2026. This is an internal assistant review of the
bounded paper-priority revision, not external peer review or human author
approval. The reviewer independently reconstructed the arguments and challenged
their significance before reading the new sampling and trellis reports. The
reviewer suggested the direct canonical-image rank proof now incorporated in
the manuscript; that contribution is disclosed rather than presented as an
independent second discovery in this final check.

**Disposition: no required mathematical or attribution correction was found.
Retain the revised technical note and its reusable results. Do not prioritize
an immediate full-paper submission campaign as a quick peripheral publication.**
The distinction from ordinary sampling and supplied-code trellis optimization
is defensible, but the remaining arguments are elementary problem-specific
completion and basis-selection lemmas. Their correctness does not establish
historical novelty, sufficient standalone significance, or likely acceptance.

## Reviewed snapshot and scope

The following files were read, and these SHA-256 hashes identify the reviewed
snapshot. Later edits are outside this review until checked explicitly.

| File | SHA-256 |
| --- | --- |
| [Revised manuscript](../../papers/canonical-prefix/revision-2026-10-15-priority/paper.tex) | `609c1b7e08bce2f33ad96ef17c6fa89d194bb7e3c8bca12e24e6fb24467b252f` |
| [Bibliography](../../papers/canonical-prefix/revision-2026-10-15-priority/references.bib) | `e3d7547bf9f1d76fa6571e22793d2a0a7fcaa13aa58cc931ed7a4f1b7579f033` |
| [Sampling comparison](../sampling.md) | `236ee29bb776f7d217ef822450578cb7e943cac48da0093f1b46129197fbe300` |
| [Trellis comparison](../trellis.md) | `f1b116e071dcbda61896497c14f78041176f5c71ba9f1b3514850251d43e202d` |
| [Original hardness-source comparison](../hardness.md) | `6d9d142a64b650aea54cafbabf8a37b19d5bc373116cac42a9bc42dcedb43f30` |
| [Fresh full-suite log](../validation/full-tests.log) | `2e22adcebe61969fdf92c1baa499a841ec8ca9d4d2be13aedc51122290a9e9ae` |

Earlier context included the preceding manuscript, the prefix-prior-art
dossier, the existing independent mathematical review, and this audit's plan.
The underlying primary PDFs were not independently reread by this reviewer;
source reading-depth claims belong to the respective audit reports and their
catalogs. Catalog schema and download-hash validation are separate integration
checks, not certified by the table above. In particular, the original Knuth--Yao
chapter and the identified original code-tree/trellis access gaps remain
unresolved. The BMT original has been read by the parent investigator, as
recorded in the hardness report.

No implementation, experiment, or manuscript was edited by this reviewer.
This review owns only this file. It does not certify PDF layout, bibliography
rendering, test coverage, or public artifact availability. Those are separate
integration checks.

## Required and optional findings

**Required findings: none.** The revised scope and proofs support retention as
a local technical note. That disposition is distinct from recommending a
submission.

**Optional refinement, resolved during review:** an earlier sentence saying
generic exact samplers may "merge leaf labels" was less precise than the new
DDG comparison. Ordinary samplers can use multiple leaves carrying the same
output label without merging distinct target outcomes. The parent removed
the sentence; the final source was checked. Its precise distinct-label DDG
comparison remains intact.

**Optional refinement, deferred:** for any future submission derivative, move
internal audit language such as "their inspected statements," unresolved
publication significance in the claim table, and source-access bookkeeping
into the review dossier. A scientific related-work section can state the
positive equivalences and modest scope directly. The current wording is
honest and appropriate to the explicitly local author-review artifact, so
further editing is not required now.

The final follow-up also checked replacement of "circuit design is
unrestricted" with the more exact "matrix is freely chosen" and relocation
of the unchanged claim table. No theorem or proof changed in these edits.
The sampling report's final errata-check addition was read. The hashes above
include these follow-up changes.

## Mathematical checks

### Exact recognition and triangular completion

Projection from one prefix space to the preceding one has a kernel of
dimension zero or one. Equal fibers give either a fair split everywhere or
a deterministic linear continuation everywhere. Extending the latter
functional to the ambient prefix space supplies the manuscript's equations
on active parents, including the forced homogeneous constraint at the zero
prefix. Mixed branching and nonlinear deterministic tables are correctly
rejected.

For sufficiency, the relevant invariant is the unconditional probability of
each still-present decoder node. Its prescribed split is imposed exactly at
the next level. Any reachable prefix on which the functional is unspecified
already extends a stopped leaf; prefix-freeness prevents it from becoming a
later internal node. Consequently arbitrary consistent extensions cannot
invalidate a future equation. This is the smallest necessary bridge beyond
ordinary forward linear-code projection structure.

The new parity-check formulation is exact. Each deterministic row has its
rightmost nonzero coordinate at its own level. The submatrix on deterministic
columns is unit lower triangular, so the checks are independent. Later rows
always assign a later coordinate and never forbid an earlier prefix that
satisfies the previous checks. The nullspace dimension is the number of fair
levels. The argument does not confuse rightmost pivots with ordinary leftmost
row-echelon pivots.

The explicit-tree and ordinary-rational input restrictions remain adequate
for polynomial cost. There are at most `n-1` internal-node equations, each
of width at most the explicit depth. The manuscript charges padded output
and does not claim succinct-input polynomiality or a tight implementation
runtime. No new asymptotic issue arose from the added equivalence.

### Canonical realization and the simplified rank proof

The selected vectors are actual members of the depth-filtered sets, not
arbitrary vectors in their spans. At every depth, they form a basis of the
corresponding span. Expanding an input vector in that basis preserves every
coordinate through its stopping depth when each selected vector is replaced
by its canonical word. Equal image fibers then transfer the uniform law.
The finite affine-fiber candidate set supplies the same span at every depth
threshold and justifies the polynomial witness algorithm.

A separate conceptual check uses ordinary weighted basis exchange. Choose a
basis maximizing the sum of decoded lengths. If the expansion of a vector
`u` used a basis element `b` with `ell(b) < ell(u)`, replacing `b` by `u`
would be a valid basis exchange with larger weight. Thus every contributor
has length at least `ell(u)`, and canonicalization preserves the whole
reached prefix. This demonstrates how directly the theorem follows from a
generic basis-selection principle. It supports correctness while limiting
the claim of a new algebraic technique.

The shortened corollary is valid without a preliminary projection. Let
`V=T(U)` and let `m` be the deepest supported leaf. Every canonical image
generator has zero coordinates after `m`, so

`dim pi_m(V) = dim V`.

A supported leaf of depth `m` therefore has mass `2^(-dim V)`. Every
shallower supported leaf has at least this mass. It follows that

`dim V = -log2(min positive leaf mass) = k`.

The denominator bound applies to every other uniform linear realization,
so `V` is already minimum-rank. Extracting independent image generators
gives exactly `k` nonzero canonical words. The root-only tree gives `m=0`,
the zero image, and `k=0`, so no exceptional positive-rank assumption is
hidden. Removing the preliminary projection and second construction from
the manuscript is a proof and algorithm-description simplification; the
frozen implementation's redundant projection remains compatible with the
claims and need not be changed for this audit.

### DDG contraction and the three costs

The new contraction statement is correct. After unreachable branches are
pruned, every deterministic vertex is unary and every fair vertex has two
positive children. Two distinct positive leaves diverge at a fair vertex,
which survives contraction. Thus contraction preserves one distinct leaf
per positive outcome and yields a full finite binary tree.

The retained path length for leaf `v` is `-log2 q(v)`. Its maximum is `k`
and its expectation is `H(q)`. Drawing the entire minimum seed costs `k`
bits per sample; drawing only the fair bits needed before stopping costs
`H(q)` in expectation; executing the original decoder reads
`sum_v q(v) ell_v` physical coordinates in expectation. The manuscript now
distinguishes these quantities and does not imply a general sampling
improvement.

Conversely, every reciprocal-power probability list summing to one admits
an ordinary distinct-label DDG tree. The paper's two examples therefore
identify the remaining constraints sharply: the depth-two example violates
physical-layer synchronization, and the depth-three AND example violates
homogeneous linear consistency. Repeated DDG labels are unnecessary for
either separation. A generic DDG construction does not itself supply the
pointwise canonical linear map, since pointwise prefix padding is nonlinear.

### Constrained hardness and its source

The source family remains precisely the graphs of homogeneous linear
functionals. Each selected context has target mass `2^-k`; the graph source
sends it all to one child. Its TV contribution is the target mass of the
opposite child. Grouping repeated columns by signed multiplicities gives
the stated positive affine transformation of Hamming error, including zero
columns and tied counts. The sparse context trie and ordinary binary
probabilities have polynomial size. Requiring maximum depth exactly `k+1`
bounds the certificate length by the explicit input.

The cited BMT locations now match the original-source report: Section III.A
is the syndrome decoding decision problem, and Section IV.2 supplies the
generator/parity-check formulation equivalence. The explicit linear-algebra
conversion in the manuscript is correct. No minimum-distance, average-case,
unrestricted-rank, or approximation-ratio hardness is imported. The full-space
escape example correctly blocks an unrestricted interpretation.

This is a careful hardness transfer. Its model-specific content is the
polynomial-size biased-trie packaging, not a new hard-decoding theorem.

## Significance and practical use

There is a reasonable **pursue** case for a short elementary note. The fixed
decoder problem is precise, its criterion is constructive and complete, its
canonical map preserves a nonlinear observation pointwise, and the examples
separate probability allocation from physical linear compatibility. A reader
who already needs this exact model could reuse the results. Short proofs do
not by themselves make a result unpublishable.

The stronger **reframe** case is what this revision implements. The central
objects are triangular completion under a stopping rule and greedy
interpolation on nested spanning families. Minimum rank follows immediately
from the same ordinary denominator bound used in exact sampling. The
constrained hardness theorem is a distinct supporting observation. These
results form a coherent technical note, with standard ingredients credited
and their actual bridge stated explicitly.

The **no-go for an immediate full-paper campaign** case remains decisive for
the user's stated preference for a quick peripheral peer-reviewed result:

- The literature comparison leaves historical priority unresolved, and
  absence from the inspected formulations does not establish novelty.
- Both exact bridges are short applications of established linear algebra.
  Changing the input from a supplied code to an unknown code does not itself
  create a new method; the explicit completion equivalence makes that clear.
- The rank formula, entropy equality, and generic bounded-bit optimum add no
  separate sampling advance. The hardness transfer adds a constrained
  complexity statement but does not rescue an unrestricted algorithmic claim.
- No demonstrated application currently needs the conjunction of a fixed
  physical decoder, distinct observed leaves, freely replaceable generator
  labels, and a uniform linear source. The native retrieval motivation does
  not satisfy the crucial freedoms, and the negative native study provides
  no performance benefit.

The revised practical discussion is now appropriately modest. It identifies
linear-source synthesis as the direct task, retains retrieval only as a
motivation, and explains the mismatch with programmed values and native
coefficient laws. Compressing the historical timing material improves focus
without concealing its negative result. I found no remaining substantive
claim of practical benefit unsupported by this model.

The recommendation is therefore to preserve this reviewed note and stop the
current submission-priority effort. This is an opportunity-cost judgment,
not a prediction that every venue would reject the note. More exhaustive
small-case tests would not answer the significance objection. A future
grouped-output-label investigation would be a separate bounded decision
gate if authorized; this review neither activates it nor requires it to
finish the present audit.

## Validation and completion boundary

The fresh full-suite log was inspected and records **514 passed in 75.70 s**.
This reviewer did not rerun that suite, add tests, or expand the experimental
domain. The changed arguments were checked conceptually, with particular
attention to the new contraction and direct minimum-rank proof. Existing
proofs and preserved tests provide the relevant mathematical evidence;
additional computation was not needed to check these simplifications.

Human verification, author declarations, artifact-release decisions, and
any eventual submission remain separate from this internal review. No
publication, submission, push, external contact, or spending occurred.
