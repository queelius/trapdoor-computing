# Fixed-label codec follow-up

Completed October 13, 2026, from prospectus checkpoint `198228a` in the existing
`codex/finite-trapdoor-framework` worktree. This bounded follow-up to the completed
prospectus goal is ready for review. Original checkout, AGENTS.md, archives and
manuscript sources were preserved.

## Results

- Supplied-subspace feasibility is a classical partial-transversal problem.
  For unrestricted prefix fibers, nested kernels reduce its subset conditions
  to one rank inequality per stored depth. A further criterion handles a target
  law **conditional on its realizability**; it is not an inverse-law algorithm.
- Exact decoded-law preservation reduces to preserving the projection at the
  deepest baseline-hit leaf. The first deletion causing positive loss is a
  known code-distance/cogirth quantity. These connections clarify the theory
  without establishing historical novelty.
- Positive loss severity needs more information: identical surviving prefix
  ranks can give TV losses of `1/4` and `3/8`. Compressing legal affine choices
  can preserve feasibility while worsening optimum single-deletion loss from
  zero to `1/4`.
- The [full exact study](experiments/fixed-label-codecs/README.md) enumerated
  3,293,320 codec/store pairs through ambient width four and four indexed rows.
  All 42,107,579 criterion/catalog comparisons agreed. The restricted
  one-free-tail-bit policy has a crossing robustness frontier; those stores
  share labels and law but have different spans.

All laws above assume uniform sampling from the logical row span, with distinct
prefix-leaf labels. Native Ribbon laws and costs remain separate research tasks.

## Evidence and acceptance

The [derivation](derivations/fixed-label-feasibility.md),
[primary-source review](reviews/2026-10-13-fixed-label-prior-art.md), independent
[mathematical review](reviews/2026-10-13-fixed-label-math-review.md) and
[code review](reviews/2026-10-13-fixed-label-code-review.md) are retained.
Both reviewers accepted the claims within scope. Full experiment results and
both independent mathematical probes reproduced byte for byte.

The integrated suite passed **383 tests with zero skips**, including 26 new
tests and the existing native bridge checks. New-study coverage is 349/356
statements and 121/126 branches under the suite plus a depth-three CLI; the full
depth-four reproduction was uninstrumented. See
[validation](FIXED-LABEL-VALIDATION.md) for commands, hashes, coverage gaps and
preservation checks. The audited ledger now contains 64 claims and 69 sources.

## Next bounded target

For a selected unequal-depth codec, a **required** supplied subspace, prescribed
labels, affine representative restrictions and a deletion budget, minimize the
worst positive decoded-law TV. Selected representatives must span that supplied
subspace. Allowing any span with the same law is a separate problem.

Compare exact indexed-deletion and surviving-flat oracles against matched
coding/matroid baselines. Seek one tractable family or an exact reduction, and
retain negative outcomes. Stop or reframe if the objective reduces directly to
an existing result under the same constraints. The
[updated candidate dossier](dossiers/codec-construction.md) gives the question,
closest work, falsifier and next experiment; the
[doctoral prospectus](doctoral-prospectus.md) retains the other two directions.
No production framework extension was needed for this follow-up.
