# Manuscript attribution and mathematical exposition review

Date: 2026-10-15. Reviewer: the internal prefix-literature investigation.
This is an assistant review within the authorized research cycle, not external
peer review or submission approval. No manuscript or bibliography edits were
made by this reviewer.

Reviewed [paper.tex](../../papers/canonical-prefix/revision-2026-10-15/paper.tex)
and [references.bib](../../papers/canonical-prefix/revision-2026-10-15/references.bib)
against the [primary-source report](../prefix-prior-art.md),
[source ledger](../prefix-sources.json), the original canonical derivation,
and the new corpus provenance record. The complete pinned *Entropy Maps* Rmd
was read, including its algorithms section. The bibliography style and generated
`build/paper.bbl` were inspected for actual source visibility.

Source hashes captured near the end of the substantive review and confirmed
at the bibliography follow-up:

- `paper.tex`: SHA-256 `082271fa4cd6b882db0762f93ea8615ad449b1402792a6302721f68b6c213fb8`.
- `references.bib`: SHA-256 `0c02257760004aed483c37f78c49a1b91c6f64d4e1b9a8629d971a4029c859fb`.

The parent edited the maximum-depth statement, zero-dimensional size bounds,
reachable-prefix wording, and bibliography source during review. The hashes
above include those corrections. The generated bibliography was still stale
when the initial traceability finding was recorded; its rebuilt result is
checked explicitly below. Later edits should be treated as a follow-up, not
silently included in this review.

## Finding and verified resolution

**P2 — Resolved: the pinned author-source URL did not reach the printed bibliography.**
The original `towell2024` entry stored the exact historical source link in its `url`
field, but `comjnl-order.bst` does not declare or render `url` or `doi`.
The generated `paper.bbl` entry therefore supplies only a short Git hash and
date, with no repository or file path. A reader of the PDF cannot follow the
specific version supporting the prior-work comparison. The date caveat itself
is correct and should remain.

Put the pinned URL in a rendered field such as a `note` containing `\url{...}`,
or add explicit URL handling to the local bibliography style. Confirm the
actual `.bbl`/PDF after rebuilding. Journal DOI omissions do not create the
same immediate traceability failure because their full journal/volume/page
citations identify the works. The Xu–Hassibi entry also remains identifiable
through its printed arXiv identifier and version.

**Follow-up verification, 2026-10-15:** `howpublished` now includes the full
pinned `\href` and visible repository identity. The rebuilt `paper.bbl`
contains that exact link, and `pdfinfo -url paper.pdf` confirms its URL in a
page-six annotation of the produced PDF. The source-date caveat remains.
The rebuild log ends successfully with all targets up to date. The checked
`paper.bbl` SHA-256 is
`8e1174bef0c812fd19cc20b6ab950ea92cbe079431117745987d93e61c33484a`.
No required finding from this review remains open.

## Mathematical review

No blocking mathematical defect was identified in the inspected proofs.

- **Canonical map.** The proof correctly uses actual vectors from the sets
  `S_j`, not merely any bases of their spans `H_j`. Decreasing decoder-length
  selection gives bases of every threshold span. Coordinate preservation
  follows by expanding each `u` in the appropriate `B_j`, and equal fibers
  justify the uniform image law even when `T` is not injective. Root-only
  and zero-dimensional cases are covered.
- **Sharp count and witness algorithm.** Projecting to the deepest supported
  leaf gives rank exactly `k`; the smallest positive mass supplies the lower
  bound. Actual affine-fiber points `u_0,u_0+k_i` span each fiber and retain
  its decoder length, so testing original-point independence is justified.
  The stated conservative field-operation cost is consistent with explicit
  input/output assumptions.
- **Inverse synthesis.** Projection kernels have dimension zero or one,
  giving synchronized deterministic or fair branching. Ambient equations
  capture deterministic linear consistency. The inductive construction
  fixes each active child's probability; stopped paths impose no later
  tree constraints. Arbitrary consistent extensions therefore need no
  backtracking. The minimum-rank argument and ordinary-rational input
  qualifications agree with the derivation.
- **Constrained hardness.** The syndrome-to-generator conversion is explicit.
  Grouping repeated columns by `D_p` preserves the exact Hamming objective,
  including zero columns. The TV identity has the correct factor `1/2`, sign,
  offset, and positive coefficient. The least power of two `W>=M` has
  polynomial encoding. The revised maximum-depth-exactly-`k+1` statement
  makes the `k`-bit NP certificate size immediate. The revised
  `O(M(k+1))` trie and `O(M(k+1)^2)` leaf-string bounds cover `k=0`.

The displayed counterexamples were checked algebraically: mixed branching,
the AND obstruction, fixed labels, canonical-first greedy failure, and
minimum-support-span basis failure all have the stated laws. The new
unrestricted-escape example is also correct: duplicated zero/one contexts
with opposite desired bits produce the uniform depth-two law, at TV `1/2`
from either rank-one graph and TV zero from `F_2^2`.

Two small exposition improvements remain optional:

1. In the abstract, say the **decision problem** for approximate realization
   is NP-complete. The formal theorem already states a decision problem;
   this would avoid treating the optimization objective itself as a language.
2. In the basis-update description, explicitly append a zero to every old
   basis row before adding the new last-coordinate unit vector at a fair
   step. The displayed product-space construction already makes this clear
   mathematically, but the algorithm sentence can be read too literally.

## Attribution, priority, and provenance

The McEliece and Forney comparisons correctly credit classical projection and
adapted-basis structure. Their cited metadata match the primary records. The
minimum-span counterexample distinguishes the decoder-dependent selection
without claiming that adapted bases themselves are new. The sampling
comparison keeps expected random-bit consumption separate from a fixed
uniform seed dimension and distinct decoder leaf identities.

BMT 1978 is properly credited as the original hardness source and Xu–Hassibi
is cited alongside it. The internal ledger honestly records that the original
BMT proof was inaccessible; Xu–Hassibi's primary section IV reduction was
read. Nothing in the manuscript claims otherwise. The Xu reference explicitly
uses the inspected preprint version rather than unverified publication details.

The pinned *Entropy Maps* source contains the claimed prefix acceptance,
multiple-codeword, asymmetric-loss, and one-/two-level hash-search ideas.
It does not state the uniform-linear-source canonical map or inverse criterion.
Its Git date and conflicting frontmatter are kept separate from first public
availability. The new theorems are not backdated to that manuscript.

The paper limits novelty claims to problem-specific derivations and expressly
leaves historical priority unresolved. That remains the appropriate conclusion:
the comparison is bounded and does not establish historical firstness. The
known decoding hardness is transferred to a stated graph constraint, and the
paper correctly disclaims unrestricted approximation hardness.

The native-cost paragraph is accurately marked historical and negative. As an
optional editorial change, consider shortening its detailed timings or moving
them to the artifact notes: the certificate and fixture setup are not developed
in this paper, and those numbers do not support its central synthesis theorems.
This is a focus recommendation, not a finding that the measurements are wrong.

## Validation and decision

The saved full-test log was inspected and records **504 passed**. This review
did not rerun tests, audit implementation coverage, or perform PDF visual QA;
those are separate checks. The finite approximation counts are also
arithmetically consistent: 5,050 instances and 37,462 choices of `h` for the
stated parameter ranges. Finite evidence is correctly distinguished from
general proof.

**Continue local development; the printed source-link correction is verified.** The
mathematics and attribution support this revision as one coherent compact
paper. This recommendation makes no prediction of publication significance or
acceptance. Funding, conflicts, human verification, artifact licensing, and
final disclosure remain explicitly pending author declarations; they do not
block the authorized local research work.
