# Monograph bounded correction pass

Date: 2026-11-11. Status: substantive source correction completed; not release-ready.

The pass withdraws unsupported consequences rather than supplying a new privacy theory. Historical PDFs, build products, archives and submission packages were preserved. No commit, push, deposit, publisher contact or submission was performed by this worker. Substantial AI assistance was used; the pass is not formal verification or an external human review.

## Mathematical and editorial changes

- Added a prominent dated standalone frontmatter correction before the table of contents. It states the support-relative entropy and conditional transcript-support inequalities and records the withdrawals, assumptions, limitations and source-dossier path.
- Made singleton-support entropy normalization explicitly undefined. Gave the full support-relative continuity bound and separated marginal flatness from semantic secrecy, including the uniform `(X,R)` disclosure witness. Replaced the unconditional opening “four cannot” claims and the matching Chapter 4 consequences.
- Replaced the full-view orbit theorem with the elementary conditional transcript-support lemma while retaining its reference label. Removed the unsupported set-form consequence, supplied the four-bit/two-token labeled-operation counterexample, and repaired dependent discussion.
- Limited histogram estimation to known observable cells; withdrew the theorem asserting general latent semantic recovery and the unconditional parameter-independent secrecy conclusions. Partition identification and its cost remain unproved.
- Rewrote native linear retrieval around the exact fixed-build pushforward law. Uniform span requires equal coefficient mass on fibers; a uniform coefficient vector is sufficient but not established for native banded queries. The rank statement is now conditional on a uniform source. Arbitrary-query frequency hiding is withdrawn; repeated fixed-law observations need their own analysis.
- Added repeated-payload XOR cancellation and correlated-key qualifications to Chapter 13. Revised the frontier and proof appendix so they do not reinstate withdrawn results or certify unreviewed dependencies. Corrected the false CSF publication/submission statements and stale scaffold/workflow descriptions.

## Exact files changed

- `monograph/README.md`
- `monograph/book/CLAUDE.md`
- `monograph/book/appendices/app-c-proof-locations.tex`
- `monograph/book/book.tex`
- `monograph/book/chapters/ch01-opaque-encodings.tex`
- `monograph/book/chapters/ch02-what-it-is-not.tex`
- `monograph/book/chapters/ch04-four-properties.tex`
- `monograph/book/chapters/ch08-orbit-closure.tex`
- `monograph/book/chapters/ch09-marginal-scale.tex`
- `monograph/book/chapters/ch10-compositional-scale.tex`
- `monograph/book/chapters/ch12-gf2-retrieval.tex`
- `monograph/book/chapters/ch13-rekeying-closures-programs.tex`
- `monograph/book/chapters/ch14-open-problems.tex`
- `monograph/book/frontmatter/preface.tex`
- `monograph/book/frontmatter/correction.tex`

This report is additionally written to `research_notes/Confidentiality correctness repair/monograph-change-report.md`.

## Validation

All compilation used the isolated copy `/tmp/trapdoor-book-repair-tnj6fnle/book`; source `.tex`, `.sty` and `.bib` files were refreshed there after edits. The original checkout's historical PDF/build products were not rebuilt.

- `make -C /tmp/trapdoor-book-repair-tnj6fnle/book > /tmp/trapdoor-book-repair-build.log 2>&1`: passed, including pdflatex, Biber and final repeated pdflatex passes. Final PDF: 70 pages, 667180 bytes.
- Inspected final `book.log`: zero LaTeX warnings, zero hyperref warnings, zero occurrences of `undefined`; 4 overfull boxes and 17 underfull boxes. Biber log has no `ERROR` or `WARN`. Remaining overfull boxes are the Chapter 2 comparison, Chapter 4 parameter table, Appendix B notation table and bibliography; they remain layout work before release. The revised proof-location table's large overflow was repaired using wrapping columns.
- `pdftotext -layout .../book.pdf /tmp/trapdoor-book-repair-text.txt`: passed; inspected changed sections and their cross references.
- Rendered PDF physical pages 3–4 (correction), 46 (orbit witness), 51–52 (joint-recovery qualification), 56–57 (native retrieval), 68–69 (proof appendix/bibliography) with `pdftoppm -scale-to 1200 -png`, then visually inspected the PNGs. Revised statements, equations and tables are legible, with no clipping observed on those pages. The correction spans two pages; the second has only its final paragraph. After that inspection, a tautological phrase in the Chapter 12 provenance paragraph was shortened and compilation rerun successfully with unchanged warning counts. No claim of complete page-by-page QA is made.
- `git diff --check -- monograph`: passed.

No code feature was added and no monograph unit/integration test suite exists. The book's mathematics was checked by reading the explicit arguments; the shared finite witnesses and their test/coverage results belong to the root correction dossier, not to a claimed book-wide proof audit.

## Remaining release blockers

1. Complete the observer/key/artifact dependency audit. In particular, no general semantic-secrecy consequence follows from marginal flatness, orbit cardinality, average error, or totality.
2. Supply or delimit latent partition identification, including identifiability and sample cost. Review composition, type trade-offs, coincidence-oracle hypotheses and program-level privacy under a single stated experiment. Those proofs were not comprehensively audited here.
3. Repair and test the repeated-payload closure construction, sentinel recognition and retained-table/rekeying observations; distinguish correlated from independent key laws.
4. Pin and cite the exact corrected codec successor with the historical June source clearly separated. Reconcile successor limitations, including its assignment-moment discrepancy, rather than treating the book as validation of them.
5. Prepare an integrated reproduction/source packet, verify citations and licenses, finish layout QA (including the remaining box warnings), reconcile distribution metadata, and review the intended corrected public edition. No DOI or acceptance is established for this book by this pass.

The shared record is `research_notes/Confidentiality correctness repair/README.md`. The source assessment is `reports/Trapdoor publication assessment.md`; its three evidence notes remain preserved.
