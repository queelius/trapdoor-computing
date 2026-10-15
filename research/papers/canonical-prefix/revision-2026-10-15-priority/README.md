# Realizing Prefix-Decoded Laws by Binary Linear Sources

Six-page local technical note, 15 October 2026, Alexander Richard Towell.
Read [paper.pdf](paper.pdf); source is [paper.tex](paper.tex). This priority-review
revision preserves every earlier paper package and all first-cycle evidence.
It has not been submitted, approved by the human author, or externally reviewed.

## Scientific status

The exact inverse criterion, pointwise canonical map and graph-constrained
approximation theorem remain sound under their stated assumptions. The new
review explains more precisely how the first two arise from triangular linear
completion and greedy selection from nested spanning families. A DDG reduction
shows that every feasible law already has an entropy-optimal fair-bit sampler;
the particular constraint is the fixed physical prefix embedding.

The canonical image is already minimum-rank. Its generators vanish after the
deepest supported leaf, whose probability is therefore the reciprocal of the
image cardinality. This shortens the earlier proof and removes the paper's
unnecessary preliminary projection. The frozen `minimum_realization` helper
still uses that projection; it remains correct. The existing
`fiber_canonicalization` constructs the direct image. No code or complexity
bound was changed and no runtime advantage is asserted.

Original BMT proof access is resolved, with exact section citations. The
Knuth–Yao original and parts of the closest code-tree literature remain unread
because this bounded pass did not obtain them. The bibliography identifies
the Devroye exposition and specific arXiv versions actually inspected.
The native-cost study and greedy counterexample remain available in the
frozen artifact; their prominence in this paper is reduced.

**Recommendation:** retain as checked reusable mathematics; do not prioritize
an immediate standalone full-paper submission campaign. Correctness does not
settle historical novelty or significance, and the motivating retrieval model
does not establish a native application. This is an effort recommendation, not
a conclusion that the note cannot be published.

## Review and reproducibility

- [Priority dossier and decision](../../../paper-priority-2026-10-15/README.md).
- [Independent scientific/significance review](../../../paper-priority-2026-10-15/reviews/significance-review.md).
- [Sampling](../../../paper-priority-2026-10-15/sampling.md),
  [trellis](../../../paper-priority-2026-10-15/trellis.md), and
  [hardness](../../../paper-priority-2026-10-15/hardness.md) source comparisons.
- [Claim amendments](../../../paper-priority-2026-10-15/claim-amendments.json),
  [validation](../../../paper-priority-2026-10-15/validation.md),
  and unchanged [exact study](../../../experiments/inverse-prefix/README.md).

Run from the repository root:

```sh
make -C research/papers/canonical-prefix/revision-2026-10-15-priority paper
framework/.venv/bin/python -m pytest research/experiments/inverse-prefix/test_inverse.py -q
framework/.venv/bin/python research/experiments/inverse-prefix/run_study.py --output /tmp/inverse-study.json
```

The unchanged Makefile uses the pinned OUP template in `../submission/vendor/`.
The current PDF was rebuilt and all pages visually inspected; the fresh full
unit/integration suite passed 514 tests. The earlier 98.47% combined study
coverage report was inspected and preserved, not remeasured for this text change.

Human scientific approval, funding/interests, final AI disclosure, prior
dissemination/simultaneous-submission declarations, and artifact release and
licensing remain unconfirmed author decisions. They are not requests for action
now. No submission, publication, push, external contact or spending occurred.
