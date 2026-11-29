# Format Validator, Cipher Closures

**Reviewer role**: Build verification, label resolution, venue formatting.
**Date**: 2026-06-04. **Method**: clean rebuild from source
(`make cleanall && make all`), inspection of `main.log`, `main.aux`,
`main.bbl`, and the final PDF.
**Verdict**: Builds clean and reproducibly. No formatting blockers. Venue is
undecided (state file), so venue-specific formatting cannot be fully checked;
the current `article` class is a sensible neutral default for a draft.

---

## Build verification (reproducible from clean)

Ran `make cleanall && make all` (4-pass: pdflatex, bibtex, pdflatex,
pdflatex).

| Check | Result |
|---|---|
| `make` exit code | **0** |
| LaTeX `!` errors (fresh build) | **0** |
| Undefined references, final pass | **0** |
| Undefined citations, final pass | **0** |
| Overfull/underfull boxes | **0** |
| `??` in final PDF text | **0** |
| `{??}` in final `.aux` | **0** |
| Page count | **14** (matches state file) |
| Section labels defined | 10 `\label{sec:...}`, all 10 sections present |
| bibtex `Warning--` lines | **0** |
| Citations resolving | 14/14 |

The transient "Reference ... undefined on input line ..." lines that appear on
the *first* pdflatex pass are the normal `cleveref` first-pass artifacts (the
`.aux` is not yet populated); they are gone by the final pass, confirmed by 0
undefined references in the final `main.log` and 0 `??` in the PDF. **Not a
defect.**

---

## Label / cross-reference resolution

- All `\Cref`/`\ref` targets resolve in the final build (0 undefined).
- One cross-reference resolves to the *wrong intended label* (line 590,
  `\Cref{def:orbit}` where the list construction is meant). This is **not** a
  build failure (the label exists and resolves), so it is invisible to the
  compiler; it is a semantic cross-reference error owned by the
  citation-verifier and prose-auditor reports. Flagging here only for
  completeness: a clean build does not catch it.
- `hyperref` is loaded with `hypertexnames=false` (line 9) and `cleveref`
  after it (line 10), the correct load order. No hyperref destination
  warnings in the log.

---

## Bibliography production

- `plainnat` style, `natbib` with `[numbers,square]` (line 5). Consistent
  numeric citation style throughout.
- `main.bbl` generated with 13 entries rendered. `merkle1987digital` is in
  `references.bib` but **not** `\cite`d in the body, so `plainnat` correctly
  drops it from the reference list (confirmed: 0 occurrences of "merkle" in
  `main.bbl`). This is a **dangling but harmless** bib entry, not a broken
  reference. If the authenticated-data-structure distinction is added (see
  novelty m-N1), the entry becomes used; otherwise it can be deleted to keep
  the `.bib` tidy.

---

## Theorem-environment numbering

The preamble (lines 13-25) defines `definition`, `theorem`, `proposition`,
`corollary`, `lemma`, `conjecture` sharing the `theorem` counter
(section-scoped), plus `assumption`, `remark`, `example` on independent
counters. The rendered numbers are internally consistent:
- Thm 2.1 (orbit bound), Def 2.x (cipher map, orbit, cipher closure),
- Prop 6.1 (length), Prop 6.2 (per-element), Conjecture 6.3 (hiding),
- Prop 7.1 (exponential), Assumption 6.1 (random oracle), Remark 5.1 (random
  access), Examples 3.1-3.3.

No duplicate or skipped numbers in the rendered output.

---

## Venue formatting

- `venue.target` is `null` in the state file (candidates: PLAS, POPL/ICFP,
  TCC, IACR ePrint). With no target chosen, venue-specific formatting (page
  limits, anonymization, ACM/LIPIcs/LNCS class, reference style) cannot be
  validated.
- Current setup (`article`, 11pt, 1in margins, `plainnat` numeric) is a clean
  neutral default appropriate for a draft / ePrint. At 14 pages it is within
  range for most of the candidate venues' main-paper limits, but several
  (PLAS, POPL/ICFP) require their own document class and would reflow.
- **No action for a draft**; revisit class/style once `venue.target` is set.
  Flagging only so it is not forgotten: the page count and reference style will
  need a venue pass later.

---

## Self-containment / provenance (formatting-adjacent build check)

Scanned the source for the provenance constraints the brief required to hold:
- 0 references to `.hpp`/`.cpp` files, the C++ notebook, class names,
  `FUTURE-RESEARCH`, `/home/`, or `github.com`.
- 0 forbidden crypto macros (`\Adv`, `\Simulator`, `\Trace`, `\PPT`).
Confirmed clean. The manuscript is self-contained and builds without any local
filesystem or external-artifact dependency beyond `references.bib`.
