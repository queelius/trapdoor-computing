# Format Validator Report, Cipher Rekeying via Closures

**Date**: 2026-05-12
**Specialist**: format-validator
**Scope**: Build cleanliness, label resolution, BibTeX integrity, notation consistency, venue-specific formatting (deferred; venue is null per state.md).

## Build status

| Check | Result |
|---|---|
| Last build (per state.md, file mtime) | 2026-04-29 |
| `pdflatex` errors | 0 |
| `pdflatex` warnings (substantive) | 0 |
| `bibtex` errors | 0 |
| `bibtex` warnings | 2 (on `ateniese2006improved`) |
| Unresolved references (`??` in PDF) | 0 (verified via `pdftotext` + grep) |
| Overfull `\hbox` warnings | 4 (cosmetic; lines 605, 827 (twice), 1098) |
| Underfull `\hbox` warnings | 0 |
| Page count | 15 |

The build is clean. No critical format issues. The remaining items are cosmetic or hygiene-level.

## Findings

### F1, BibTeX warning on `ateniese2006improved` (Major hygiene)

**From `main.blg`**:
```
Warning--empty booktitle in ateniese2006improved
Warning--can't use both volume and number fields in ateniese2006improved
```

**Cause** (from `references.bib` line 100 to 108):
```bibtex
@inproceedings{ateniese2006improved,
  title={Improved proxy re-encryption schemes with applications to secure distributed storage},
  author={Ateniese, Giuseppe and Fu, Kevin and Green, Matthew and Hohenberger, Susan},
  journal={ACM Transactions on Information and System Security (TISSEC)},
  volume={9},
  number={1},
  pages={1--30},
  year={2006}
}
```

The entry type is `@inproceedings` (which expects `booktitle`), but the fields are journal-style (`journal`, `volume`, `number`). The Ateniese et al. 2006 paper is in ACM TISSEC (a journal), not a conference proceedings. The entry type should be `@article`.

**Suggested fix**: Change `@inproceedings` to `@article`. The fields are already correct for an article entry. This resolves both warnings.

**Severity**: Minor (cosmetic; the citation renders OK in the bbl, just with a missing book title placeholder).

### F2, Overfull `\hbox` warnings (Cosmetic)

**From `main.log`**:
```
Overfull \hbox (1.92377pt too wide) in paragraph at lines 605--609
Overfull \hbox (17.32202pt too wide) in paragraph at lines 827--838
Overfull \hbox (44.36324pt too wide) in paragraph at lines 827--838
Overfull \hbox (15.78606pt too wide) in paragraph at lines 1098--1109
```

**Locations**:
- Lines 605 to 609: Def 5.1 (def:rekeying-cipher-map). Overflow likely from the inline math `\rhat\bigl(\enc_1(x, k)\bigr)`.
- Lines 827 to 838: Rem 7.2 (rem:leakage-shape), discussing `\enc_1(x, \cdot), \enc_2(x, \cdot)`.
- Lines 1098 to 1109: §10 Related Work / Proxy Re-Encryption paragraph.

**Severity**: Cosmetic. None large enough (>50pt) to indicate broken layout. Author may wish to wrap lines or rephrase to clean up before submission.

**Confidence**: High.

### F3, Notation consistency

I checked notation usage across the manuscript:

| Notation | Defined at | Used consistently? |
|---|---|---|
| `\cipher{X}` for C(X) | Preamble line 30 | Yes |
| `\cipherS{X}{s}` for C_s(X) | Preamble line 31 | Yes |
| `\rekey{s_1}{s_2}` for r_{s1->s2} | Preamble line 32 | Yes |
| `\fhat` for f-hat | Preamble line 25 | Yes |
| `\enc`, `\dec` | Preamble lines 23-24 | Yes |
| `\B` for {0,1} | Preamble line 33 | Yes |
| Cipher closure dispatch `kappa_s : O -> R` | Def 2.2 | Yes |
| `\widehat{\mathrm{succ}}` | Ex 2.3 (line 320) | Yes; matches actypes Ex 5.2 |
| `\rhat` for rekeying cipher map | Preamble line 26 | Yes |
| `K(x)` | Def 5.1 (line 614) | Inconsistent with `K_2(x)` in §7.3 (line 954). Def 5.1 uses `K(x)` without subscript; Def 7.3 uses `K_2(x)` to denote target-side representation count. The distinction should be made explicit ("`K_i(x)` is the representation count in C_{s_i}(X)") in §2 prelim or §5. |
| Capital `F` for "set of cipher maps" | Prop 7.1 (line 805) | Yes |
| `V_F` for "adversary's view" | Thm 7.2 (line 850) | Yes |

**Issue identified**: `K(x)` vs `K_i(x)` inconsistency. Minor.

**Severity**: Minor.
**Confidence**: High.

### F4, Cross-reference style

The manuscript uses `\Cref` (cleveref) consistently. All cross-references appear to resolve (verified via pdftotext + grep for "??").

Naming conventions for labels:
- `def:*` for definitions: cipher-closure, rekeying, rekeying-cipher-map, randomized-rekeying, mutable-closure, cipher-map (the last is the recap; might collide with cipher-maps paper, but namespaces are within-document so no conflict).
- `prop:*` for propositions: rekeying-sound, rekeying-cost, rekeying-orbit, randomized, rekeying-compose.
- `thm:*` for theorems: naturality, chain-bound.
- `cor:*` for corollary: rekeying-anytime.
- `rem:*` for remarks: counter-leaks, dispatch, cost-comparison, mutability-orbit, category, leakage-shape.
- `ex:*` for examples: cipher-bool-closure, cipher-pair, cipher-counter.

The labels are consistent and informative.

### F5, Theorem environment usage

The preamble defines:
```latex
\theoremstyle{definition}
\newtheorem{definition}{Definition}[section]
\theoremstyle{plain}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{lemma}[theorem]{Lemma}
\theoremstyle{remark}
\newtheorem{remark}{Remark}[section]
\newtheorem{example}{Example}[section]
```

This matches the actypes paper's preamble (good cross-paper consistency).

Numbering: Theorems and propositions share a counter (`[theorem]`), so thm:naturality is "Theorem 6.1" and prop:rekeying-compose is "Proposition 6.2". Definitions reset per section. Remarks reset per section. Examples reset per section. This is standard.

### F6, Hyperref and cleveref interaction

`\hypersetup{hypertexnames=false}` is set at line 8, then `\usepackage{cleveref}` at line 9. This should work for in-document references. No issues seen in the build log.

### F7, Bibliography style

`\bibliographystyle{plainnat}` (line 1218). This is appropriate for the natbib package (loaded with `numbers,square` options). The output is `[1]`-style numbered citations.

### F8, Title and metadata

```latex
\title{Cipher Rekeying via Closures}
\author{Alexander Towell\\\texttt{lex@metafunctor.com}}
\date{\today}
```

- Title: present.
- Author: present with email.
- Date: `\today`. For a final submission, this should be a fixed date or the venue's submission date. For now, fine.
- ORCID: not in the title block. State.md lists ORCID; consider adding to the author footnote.
- Affiliation: not in the title block. State.md lists "Southern Illinois University Edwardsville." Consider adding.

**Severity**: Minor. For a draft, the current title block is sufficient. For submission, add affiliation and consider ORCID.

### F9, Abstract length and content

Abstract is ~22 lines, ~225 words. Within typical conference limits (250 words for PLAS, 300 for TCC, no limit for ePrint). Content matches the body claims.

### F10, Section numbering and headers

10 numbered sections plus acknowledgments. State.md confirms "sections: 10." Build's outline matches.

### F11, Page count

15 pages (per state.md and PDF). PLAS papers are typically 12 pages plus appendices; TCC is more flexible. 15 pp is reasonable for an unsubmitted draft.

## Build reproduction

The Makefile (per `paper/Makefile`) is presumably the standard pdflatex + bibtex + pdflatex + pdflatex sequence. State.md confirms last build 2026-04-29. I can confirm the PDF and aux files are in sync (the aux file references match the current main.tex section structure).

## Summary by severity

- **Critical**: None.
- **Major**: None (build is clean).
- **Minor**: 3 (BibTeX entry type for ateniese2006improved; K(x) vs K_i(x) consistency; missing affiliation/ORCID in title block).
- **Suggestions**: Tidy the 4 overfull `\hbox` warnings before submission.

## Build artifact summary

- `main.tex`: 1221 lines, 52KB
- `main.pdf`: 287KB, 15 pages
- `main.aux`: clean, all labels resolved
- `main.bbl`: 10 entries
- `main.blg`: 2 warnings on ateniese2006improved (see F1)
- `main.log`: 4 cosmetic overfull \hbox warnings (see F2)

The paper builds cleanly. No format-validator findings rise above "minor."
