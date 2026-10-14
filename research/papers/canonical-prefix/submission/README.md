# Local review package: The Computer Journal, Section A

**Canonical Realizations of Prefix-Decoded Linear Sources**, Alexander Richard
Towell. Prepared 2026-10-14 from research commit `3dd4ad3`. This is a venue-formatted
review copy of one paper. It has not been submitted or approved by its human
author. Historical priority and journal significance remain unresolved.

## Files and remaining decisions

- `paper.pdf` and `paper.tex`: OUP Contemporary Large layout, full proofs, scope
  limitations, exact results and claim-to-evidence table. Unknown funding and
  competing interests are visibly pending; the draft records substantive AI use.
- `cover-letter.md`: an unsent draft, including the same AI-use disclosure.
- `author-review.md`: the remaining scientific and personal declarations.
- `venue-requirements.json`: dated primary sources and known policy gaps.
- `reproduction/`: unchanged scientific code, tests, results and provenance.
- `claims.json`, `bibliography-verification.json`, `native-boundary.json`: claim
  evidence, verified references and historical negative benchmark context.
- `provenance.json` and `vendor/`: formatting lineage and the unmodified OUP
  template archive. `comjnl-order.bst` is a renamed, documented derivative that
  retains first-citation order. The upstream template's licence is preserved.
- `SHA256SUMS`: integrity manifest for the files in the portable review archive.

The original six-page draft and all scientific evidence remain in the research
repository. No new experiment, theorem, code behaviour or fixture was added.
`origin_evidence`, source paths and source hashes in JSON refer to that repository;
they document provenance and are not dependencies of the standalone checks.

## Build and run outside the repository

Extract `canonical-prefix-review.zip` into an empty directory. It contains this
directory's files directly; no original checkout or network access is needed.
Verify integrity before building with `sha256sum -c SHA256SUMS` (GNU coreutils).

Requirements: Python 3.11+, GNU Make, LaTeX with BibTeX and `latexmk`. The journal
class is bundled; its ordinary TeX Live package dependencies must be installed.
Tests additionally need pytest; coverage instrumentation is optional.

```bash
make paper
make test PYTHON=/path/to/python-with-pytest
make reproduce PYTHON=/path/to/python
# Optional, repeats the test suite under instrumentation:
make coverage PYTHON=/path/to/python-with-pytest-and-coverage
```

`make reproduce` repeats the frozen exhaustive width-0--4 study (45,805 pairs),
compares exact results byte-for-byte, and runs the separate seeded checker.
Build intermediates and new study output go into `build/` or
`reproduction/output/`; `make paper` also refreshes `paper.pdf`. Frozen results
stay unchanged. The test suite includes CLI integration, exhaustive comparisons and
a rank-64 construction regression. The independent checker prints Python
dictionary literals, one per line; `independent-results.json` stores the same
records in JSON. Compare parsed records rather than those formats byte-for-byte.

## Scope of the native evidence

The canonical study uses exact uniform sampling on a supplied binary subspace
and observes distinct decoded leaves. It permits changing generator labels.
It does not establish native Ribbon uniformity, preserve a prescribed training
relation, provide a secrecy guarantee or solve inverse synthesis from a law alone.

`native-boundary.json` is an excerpt from existing fixed-geometry measurements,
with full-source hashes and overhead conventions. It is retained to report a
negative cost comparison; it is not reproduced by the standalone canonical suite.
Native reproduction needs the original pinned C++ builder and the research
repository's `research/FIXED-GEOMETRY-VALIDATION.md`. No native benchmark was
rerun for this package. The larger source records remain at their documented
repository paths. Internal assistant reviews are not external peer review.

## Publication status and rights

The selected route is an ordinary research paper in Section A, not a verified
special short-paper category. No acceptance or review-time prediction is made.
The standard publication licence route is available; paid open access is optional
under the inspected guide. Funding mandates and optional charges are unconfirmed.
No licence has been granted to a publisher and no new research-code licence is
assigned here. Public release and research-artifact licensing remain author
decisions. The OUP files retain their separate LPPL terms.

This archive is for local author review. It includes preparation notes that
would not all be uploaded as manuscript files. Finalize the declarations and
authorize any actual submission separately. No publication, contact, push or
payment occurred during preparation.
