# Citation Verifier, Cipher Closures

**Reviewer role**: Citation accuracy, cross-reference numbers, missing
references, bibliography integrity.
**Date**: 2026-06-04. **Method**: every `\cite[...]{towell2026...}`
cross-reference number was checked against the cited paper's own `.aux` /
source-of-truth labels; all 14 bib entries were checked for existence and
metadata.

**Verdict**: 13 of 14 external cross-references are correct. **One wrong
cross-reference number (line 350) is a critical-for-accuracy fix** of exactly
the class the brief warned about. One internal `\Cref` (line 590) points to
the wrong label. Bibliography is otherwise sound; a few well-known-but-uncited
neighbours are noted as suggestions.

---

## Cross-reference audit (every `\cite[...]` against ground truth)

Ground truth: `algebraic-cipher-types/paper/main.aux`,
`cipher-maps/paper/cipher_maps.aux` (both built and read for this review).

| main.tex line | Citation | Asserted referent | Actual label / number in source | Verdict |
|---|---|---|---|---|
| 128, 327, 803 | `[Prop.~4.3]{towell2026algebraic}` | cipher exponential identity | `prop:exponential-identity` = **4.3**, "Cipher exponential is the cipher map abstraction" | CORRECT |
| 206 | `[Def.~3.1]{towell2026cipher}` | cipher map tuple | `def:cipher-map` = **3.1** | CORRECT |
| 220 | `[Sec.~4]{towell2026cipher}` | four properties | §4 = "Four Properties" (totality 4.1, rep-uniformity 4.2, correctness 4.3, composability 4.4) | CORRECT |
| 247 | `[Def.~5.1]{towell2026algebraic}` | orbit closure | `def:orbit` = **5.1** | CORRECT |
| 258 | `[Thm.~5.3]{towell2026algebraic}` | orbit-closure bound | `thm:confidentiality-bound` = **5.3** ("Confidentiality bound, entropy form"). NB: §5 runs Thm 5.1, Cor 5.2, Thm 5.3, so 5.3 is right. | CORRECT |
| **350** | `[Sec.~7.1]{towell2026algebraic}` | cipher Boolean True/False/Noise partition | cipher Boolean type is **`def:cipher-bool` = Def 6.1 in §6.1** ("Cipher Boolean Type"). **§7 is "Discussion."** | **WRONG** |
| 359 | `[Ex.~5.1]{towell2026algebraic}` | `and(b,not(b))` yields cipher False, used to sort | `ex:boolean-orbit` = **5.1** ("Boolean operations") | CORRECT |
| 373 | `[Sec.~4.2]{towell2026algebraic}` | componentwise product | §4.2 = "Product Types" | CORRECT |
| 379 | `[Prop.~4.1]{towell2026algebraic}` | empirical joint of cipher pairs converges to latent joint | `prop:product-tradeoff` = **4.1**; part (2) states exactly this convergence | CORRECT |
| 383 | `[Sec.~8.1]{towell2026cipher}` | encoding-granularity tradeoff | §8.1 = "The Encoding Granularity Principle" | CORRECT |
| 408 | `[Ex.~5.2]{towell2026algebraic}` | successor leakage, known-start recovery | `ex:successor-orbit` = **5.2** ("Successor on a bounded type") | CORRECT |

### The one wrong cross-reference (MAJOR for accuracy)

**Line 350**: the paper writes
`...fixed by the secret~\cite[Sec.~7.1]{towell2026algebraic}.`
The cipher Boolean type (partition of B^n into True/False/Noise regions fixed
by a secret) is defined in `algebraic-cipher-types` as **Definition 6.1**,
inside **§6.1 "Cipher Boolean Type"**. In that paper **§7 is "Discussion"** and
has no §7.1. So `[Sec.~7.1]` is wrong.

**Fix:** change `[Sec.~7.1]` to `[Def.~6.1]` (preferred, most specific) or
`[Sec.~6.1]`.

This is precisely the cross-paper numbering error class the brief flagged
(cf. the historical "Def 1.1 should be Def 3.1" and "Prop 5.5 should be Prop
5.4"). All *other* cross-references in this paper are correct, so this is the
sole instance, but it is real and should be corrected before circulation.
**Confidence:** High (verified directly against the labeled definition in the
source).

---

## Internal cross-reference issue

### Line 590: `\Cref{def:orbit}` points to the wrong label.
The sentence reads "...a map of maps is three, and the recursion bottoms out at
the list of \Cref{def:orbit}." `def:orbit` is the **orbit-closure definition**
(Def 5.1, recalled from algebraic-cipher-types), not the list construction. The
intended referent is the list construction of this paper's §5
(`sec:designed-orbits`). As written, the recursion is said to bottom out at a
*definition of orbit closure*, which is not what is meant.
**Fix:** point to the list construction, e.g. `\Cref{sec:designed-orbits}` or
the displayed recurrence, not `def:orbit`.
**Confidence:** Medium-High (the prose referent is clearly the list, and
`def:orbit` is a definitional label that does not denote "the list").

---

## Bibliography integrity (14 entries)

All 14 entries resolve (build log: 0 undefined citations, confirmed). Spot
checks of metadata against known records:

- `mccarthy1960recursive`: *CACM* 3(4):184-195, 1960. Correct.
- `landin1964mechanical`: *Computer Journal* 6(4):308-320, 1964. Correct.
- `abelson1996sicp`: SICP 2nd ed., MIT Press 1996. Correct.
- `okasaki1998purely`: CUP 1998. Correct.
- `bellare1993random`: ACM CCS 1993, pp. 62-73. Correct.
- `goldreich1996software`: *JACM* 43(3):431-473, 1996. Correct.
- `stefanov2013path`: ACM CCS 2013, pp. 299-310. Correct.
- `wang2014oblivious`: ACM CCS 2014, pp. 215-226. Author list (Wang, Nayak,
  Liu, Chan, Shi, Stefanov, Huang) matches the published paper. The state file
  flagged "confirm wang2014oblivious author list and venue before submission";
  **confirmed correct**.
- `shannon1948mathematical`: *BSTJ* 27(3):379-423, 1948. Correct (the bib lists
  only the July part starting p.379; the full work spans 379-423 and 623-656,
  but citing the first part is conventional).
- `smith2009foundations`: FoSSaCS 2009, pp. 288-302, Springer. Correct.
- `merkle1987digital`: CRYPTO '87, pp. 369-378, Springer (proceedings published
  1988; the `year={1988}` in the entry is the publication year, title says
  '87). Correct and internally consistent.
- The four `towell2026*` self/sibling entries are `@misc ... Manuscript in
  preparation`. Appropriate for an in-ecosystem draft.

**No broken, duplicated, or malformed entries.** `towell2026closures` (this
paper's own key, cited by the sibling papers) correctly does NOT appear in this
paper's own bib or as a self-citation.

---

## Missing references (suggestion-level, from the literature survey)

These are not errors; they are well-known neighbours a reviewer may expect. See
the literature-context packet for full metadata.

- **G2 / m-N1 (Minor):** Authenticated data structures (Naor-Nissim, USENIX
  Security 1998; Tamassia, ESA 2003). `merkle1987digital` is in the bib but
  cited *nowhere in the body*; either use it (in the integrity-vs-confidentiality
  distinction Related Work should add) or it is a dangling bib entry.
- **G4 (Minor):** Hash-chain fractal/pebbling traversal (Jakobsson, ISIT 2002;
  Coppersmith-Jakobsson, FC 2002) for the checkpoint optimization (line 596).
- **G1 (Suggestion):** SSE/STE leakage-function literature (Curtmola CCS 2006;
  Cash NDSS 2014; Chase-Kamara ASIACRYPT 2010) as the methodological neighbour
  of the Section 6 leakage analysis.
- **G3 (Suggestion):** g-leakage citation (Alvim et al., CSF 2012 / Springer
  2020) since "g-leakage" is named at line 972 with only `smith2009foundations`
  (which is min-entropy, not g-leakage) attached.

**Note on `merkle1987digital`:** because it is in the bib but never `\cite`d in
the body, with `plainnat` it will simply not appear in the reference list
(uncited entries are dropped). So it is currently an unused entry, not a broken
reference. If the authenticated-data-structure distinction is added (m-N1), it
becomes used; otherwise it can be removed.
