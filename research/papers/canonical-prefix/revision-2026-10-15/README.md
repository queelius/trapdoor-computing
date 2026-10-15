# Realizing Prefix-Decoded Laws by Binary Linear Sources

Six-page **local research revision**, 15 October 2026, Alexander Richard Towell.
Read [paper.pdf](paper.pdf); edit [paper.tex](paper.tex). The older six-page draft
and four-page submission-format package remain frozen. This revision has not
been submitted or approved by the human author.

## Scientific change

The previous paper transformed a supplied witnessing subspace but left inverse
synthesis open. The revision characterizes all feasible exact rational laws for
an explicit complete tree with distinct leaves and constructs a minimum-rank
source by synchronized branching and Gaussian elimination. Combining this with
the canonical theorem gives minimum-size canonical generators without subset
search. A biased-trie reduction proves NP-completeness for a stated graph-rank
approximation constraint; unrestricted approximation is not classified.

The paper retains free-label, uniform-source and observer assumptions, fixed-label
and greedy counterexamples, negative native cost comparisons, and a claim/evidence
table. The preserved 2024 entropy-map source is cited for its actual precursor
ideas, separately from new derivations. Classical trellis, linear-algebra and
decoding ingredients are credited. Historical priority remains unresolved.

## Evidence and build

- [Cycle dossier](../../../exploration/README.md),
  [primary comparisons](../../../exploration/prefix-prior-art.md), and
  [version provenance](../../../exploration/provenance.md).
- Independent [mathematical](../../../exploration/reviews/mathematical-review.md),
  [code](../../../exploration/reviews/code-review.md), and
  [manuscript](../../../exploration/reviews/manuscript-review.md) reviews.
- [Reproduction commands and validation](../../../exploration/validation.md),
  [exact study](../../../experiments/inverse-prefix/README.md), and
  [claim records](claims.json).

From the repository root:

```sh
make -C research/papers/canonical-prefix/revision-2026-10-15 paper
framework/.venv/bin/python -m pytest research/experiments/inverse-prefix/test_inverse.py -q
framework/.venv/bin/python research/experiments/inverse-prefix/run_study.py --output /tmp/inverse-study.json
```

The Makefile uses the unchanged OUP template archive already stored in
`../submission/vendor/`. This is a repository-based reproducibility package,
not an independently archived release. No new publication/license assertions
are made. Final rendering was visually checked on all six pages; bibliography
and reference checks passed. Internal reviews found no open correctness blocker.

## Decisions still belonging to the author

Scientific responsibility, final AI disclosure, funding, competing interests,
complete affiliation/contact facts, prior dissemination and simultaneous
submission declarations remain unconfirmed. The older venue audit is retained,
but these new scientific changes have not undergone external peer review or a
fresh venue-format acceptance check. The next task is the bounded priority and
author review in [next-goals.md](../../../exploration/next-goals.md), not submission.
