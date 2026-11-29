# Format Validator, Round 6 (2026-06-03)

Scope: confirm the build after the 2026-06-03 edits.

## Build. VERDICT: clean compile, 25 pages, zero undefined references.
- `make` (three pdflatex passes + bibtex): exit 0.
- `Output written on main.pdf (25 pages, 740736 bytes).` `pdfinfo` confirms 25
  pages.
- Undefined references / citations: zero (`grep -ci undefined` on the log = 0;
  build prints no "There were undefined references" or "Citation undefined").
- LaTeX `\usepackage`-level warnings (the literal string "warning"): zero in the
  log.

## Overfull/underfull boxes. VERDICT: three distinct boxes, all cosmetic,
## carry-over from round 5.
Nine "Overfull \hbox" log lines = three distinct boxes x three passes:
- lines 617 to 625 (~17.2pt): the Theorem 4.1 (noise dilution) statement block.
- lines 952 to 966 (~10.8pt): the Theorem 5.2 (Assouad) proof-sketch block.
- lines 1429 to 1448 (~45.0pt): the Reproducibility paragraph with the long
  `\url{https://github.com/queelius/cipher-maps}` plus `\texttt{...}` script
  paths. This is the worst box and the same one the round-5 report flagged as
  F-1 (line numbers shifted by the 2026-06-03 edits but it is the same paragraph).

None of these break layout or page references; all are horizontal-overflow
cosmetics. They are NOT new 2026-06-03 regressions: the same three boxes were
present in round 5 (then reported at 588 to 596, 915 to 927, 1384 to 1403).

## "Zero warnings" claim. VERDICT: still inaccurate, carry-over.
`CLAUDE.md` and the Makefile header claim "zero warnings" / "clean build ...
zero warnings". The build is clean of undefined-reference and package warnings
but carries three overfull hboxes. Per round 5's F-1: either clear the 45pt box
(wrap the `\url`/`\texttt` paths, e.g. `\sloppy` around the Reproducibility
paragraph or a `\url`-breaking package) or soften the documentation to "clean
compile, three cosmetic overfull boxes." LOW, carry-over, documentation-only.

## Labels / cross-refs. VERDICT: all resolve.
All `\ref`/`\Cref`/`\cite` resolve (zero undefined). The theorem counter is
shared across definition/theorem/lemma/corollary/proposition/remark/example as
documented; the 2026-06-03 Theorem->Proposition downgrade of FPR
(`thm:fpr-compounding`) did not renumber surrounding labels (confirmed: Thm 5.1,
5.2 numbers intact in the abstract/intro/conclusion cross-references).

## Math-in-title pattern. VERDICT: intact.
The `\texorpdfstring` titles (§4 "Constructions for Reducing delta",
§4.2 "Multiple Representations (K > 1)", §5.4 "Finite-Sample Resolution of
delta") still carry ASCII fallbacks; no new math-bearing title was added on
2026-06-03 that would need the pattern. PDF bookmarks build warning-free.

## New format issues introduced 2026-06-03
None. Page count steady at 25; no new overfull box beyond the three carry-overs.
