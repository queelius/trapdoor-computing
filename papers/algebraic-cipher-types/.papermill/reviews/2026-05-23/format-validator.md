# Format Validator Report

**Date**: 2026-05-23
**Reviewer role**: Build verification, label resolution, venue formatting.

## Build verification

- Build command: `cd paper && make` (rebuilt from clean via `rm main.aux main.bbl ... && make`).
- Build produced: `main.pdf` (21 pages, 375,641 bytes).
- Build chain: pdflatex + bibtex + pdflatex + pdflatex (standard 3-pass plus bib refresh).
- Build time: under 5 seconds.

### Warnings (from main.log)

The build is essentially clean. One pdftex warning:

```
Overfull \hbox (19.70331pt too wide) in paragraph at lines 703--713
```

That is the §4.5 "Universal granularity knob" paragraph. The overfull is visible in the typeset output. Suggested fix in prose-auditor MIN-2.

No "undefined references" warnings. No "multiply-defined labels" warnings. No font-substitution warnings.

## Label resolution

53 labels defined, all resolved. Spot-checks:

- `thm:sum-impossibility` -> §4.3, Theorem 4.2.
- `thm:confidentiality-bound` -> §5.3, Theorem 5.3.
- `prop:typed-orbit` -> §5.5, Proposition 5.5.
- `prop:exponential-identity` -> §4.4, Proposition 4.4.
- `tab:algebra-summary` -> §4.5, Table 1.
- `tab:boolean-search` -> §7.3, Table 2 (paper) but actually Table 1 in the LaTeX numbering. Wait, let me re-check.

Actually re-checking the numbering: the paper has TWO tables called "Table 1" depending on reading. `tab:algebra-summary` is in §4.5 (line 688), `tab:boolean-search` is in §7.3 (line 1417). The `\caption{...}` of the second is "Boolean encrypted search ..." and prior reviews refer to it as "Table 1 (Boolean search)". 

Per LaTeX numbering, the table counters in this paper go: Table 1 = algebra summary (§4.5), Table 2 = Boolean search (§7.3), Table 3 = FPR compounding (§7.3), Table 4 = granularity (§7.3). The state.md and prior reviews refer to these as "Table 1, 2, 3" meaning the §7.3 trio, but the actual LaTeX-rendered numbering counts the §4.5 algebra-summary as Table 1. This is a labeling-vs-discussion mismatch that has propagated through the review history without being flagged.

### FORMAT-1 (NEW). Table numbering inconsistency: prior reviews and state.md refer to "Table 1/2/3" but PDF shows the algebra summary as Table 1.

- **Location**: PDF rendering vs. state.md vs. prior review reports.
- **Problem**: The PDF numbers the four tables as:
  - Table 1: §4.5 "Confidentiality cost by type constructor" (tab:algebra-summary)
  - Table 2: §7.3 "Boolean encrypted search" (tab:boolean-search)
  - Table 3: §7.3 "FPR through Boolean chains" (tab:fpr-compounding)
  - Table 4: §7.3 "Encoding granularity" (tab:granularity)
  
  state.md and the 2026-04-30 review refer to these as Tables 1/2/3 (counting only the §7.3 trio). This is fine for internal documentation but the paper's own conclusion (line 1666 onward) does not reference tables by number, so the inconsistency does not surface in the paper itself.
- **Suggestion**: Update state.md and the 2026-05-23 review to use the PDF's actual numbering (Tables 2/3/4 for the §7.3 trio). Or, if the algebra-summary Table 1 should not be counted as a "result table", restructure §4.5 to make it a non-numbered display (which would be unusual). Recommended: keep the LaTeX numbering and align documentation.
- **Severity**: Minor (documentation only, does not affect the paper itself).

## Cross-reference integrity

- All `\Cref` and `\ref` macros resolve. Spot-checks pass.
- The hyperref / cleveref combo is configured with `hypertexnames=false` (line 8) which is appropriate.
- No stale references to removed sections (the 2026-05-02 cipher-TM removal cleaned up the labels appropriately).

## Document class and venue fit

- **Current**: `\documentclass[11pt]{article}` (line 1).
- **Margins**: `\usepackage[margin=1in]{geometry}` (line 2), standard 1-inch margins.
- **Bibliography style**: plainnat (line 1689).

### FORMAT-2 (CARRY-FORWARD). Document class is article; PLAS would want acmart.

- **Location**: Line 1.
- **Problem**: If the venue is PLAS or any ACM SIGSAC venue, the manuscript needs `\documentclass[sigconf,nonacm=true]{acmart}`, CCS concepts block, and ACM reference format. The 21-page article-class output would likely compress to about 14-16 pages under acmart sigconf, well within PLAS page limits (typically 10-12 pages plus references).
- **Suggestion**: Decide venue. If PLAS: swap to acmart, add CCS concepts (`Security and privacy -> Formal security models`, `Security and privacy -> Information-theoretic techniques`, `Theory of computation -> Type theory`). If IACR ePrint or arXiv: current article class is fine.
- **Severity**: Major (external blocker, venue-decision-gated).

## Page count and structure

- 21 pages total. 1 abstract, 9 sections, 4 tables, no figures, 1 acknowledgments, 1 bibliography page.
- Page distribution: §1 about 2pp, §2 about 2pp, §3 about 1.5pp, §4 about 5pp, §5 about 3.5pp, §6 about 2pp, §7 about 3pp, §8 about 1.5pp, §9 about 1pp.
- §4 (the type-constructor algebra) is the longest section at 5pp; this is appropriate given the new algebraic framing.

## Recommendation

Build is clean modulo one overfull hbox. Document class decision is gated on venue commitment. The table-numbering documentation gap is a minor internal cleanup.
