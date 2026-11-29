# Clean tutorial: author-review handoff

15 November 2026. The bounded investigation and local preparation are complete. The deliverable is **Finite Lookup Computation: Correctness, Representation Laws, and Observable Information**, a ten-page trapdoor-computing tutorial by Alexander Richard Towell. Its value is a precise, reproducible synthesis and correction of assumptions, not a new secrecy primitive. The longer historical monograph remains research notes.

- [Final PDF](validation/final/tutorial.pdf), [source](../edition-2026-11-15/main.tex) and [publication decision](../edition-2026-11-15/publication/DECISION.md).
- [Local archival packet](archive/finite-lookup-author-review-20261115.zip), [validation receipt](validation/packet/summary.json) and [completion audit](COMPLETION-AUDIT.md).
- [Claim/dependency ledger](successor-claim-ledger.json), [historical dispositions](historical-dispositions.json), [source comparisons](editorial/source-comparison-ledger.json) and [reviews](reviews/).

The packet pins source commit `a0dca6c94c53a0eb4af03dfc6b6409e527d2c2c0`. Its SHA-256 is `ff1f4301854fb2a5f8167caa2fd0c29625f8516ab1b6748af26f7c7fb8a867dd`. Extract it to an empty directory, run `python3 reproduce.py`, then `make -C monograph/edition-2026-11-15` with LaTeX/BibTeX installed. All nine declared jobs passed: 43 tests and five recorded-result comparisons. The extracted manuscript rebuilt to ten pages with matching text and no LaTeX warnings.

Local publication tracking is `/home/spinoza/github/pubs/papers/trapdoor-computing-monograph.yaml`, updated in commit `362db05`. Status remains **in preparation**. Nothing was published, deposited, submitted, pushed or sent to a publisher.

Next: author review and an explicit release/license choice. The recommendation is one coherent archival tutorial if approved; defer a publisher proposal. Current rights remain reserved. AI mathematical/reader/code reviews, written arguments and finite computation are documented separately; there has been no human peer review, proof-assistant verification or native Ribbon validation. Archival citation would not itself meet a peer-reviewed-publication requirement. Further application research is optional and separately bounded in the decision; it is not an unfinished requirement of this goal.
