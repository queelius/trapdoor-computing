# Multi-Agent Review Report (Round 6, 2026-06-03, VERIFICATION-FOCUSED)

**Date**: 2026-06-03
**Paper**: "The Entropy Ratio: Quantitative Confidentiality for Trapdoor
Computing" by Alexander Towell (25 pages, 6 theorems, 4 tables, 3 figures)
**Recommendation**: **minor-revision** (clean; the carry-over items are cosmetic
and two are spine-side, not paper-side)

This is the sixth round and the second cross-paper round. Its sole job was to
verify a batch of substantial same-day edits (2026-06-03, Changes A to D) is
correct and regression-free, and to catch anything those edits introduced.
Settled findings from rounds 1 to 5 are not re-litigated.

**Bottom line:** Every 2026-06-03 change verifies as correct. The headline check,
Change B (the Thm 4.2 multiplicity constant), is a genuine correctness fix: the
old `|X|/(2N)` bound was numerically violated for `|X| >= 3`, the new `(|X|-1)/N`
is correct and tight, it is now properly attributed to cipher-maps Prop 4.1, and
the flawed aggregation is fully purged with no downstream contamination. Change A
(the attribution reframe) is honest, internally consistent across abstract /
intro / contributions / conclusion, and faithful to cipher-maps Rem 5.1. Changes
C and D are intact. No new defect was introduced at CRITICAL/HIGH/MEDIUM in this
paper. Two MEDIUM-ish family inconsistencies surfaced, but both are in the
canonical spine, which now trails this paper; the paper is the correct artifact.

---

## Summary

**Overall Assessment**: The 2026-06-03 edit batch is correct and lands cleanly.
The paper is now more internally consistent and more faithful to the hub than
before the edits. There are no critical or major issues in the paper. The only
open items are (i) three cosmetic overfull boxes plus an inaccurate "zero
warnings" doc claim (carry-over, LOW), and (ii) two stale numbers in the spine
that this paper now contradicts correctly (out of scope to fix here, but logged).

**Strengths**:
1. Change B is a real correctness fix with hand-verified evidence: the retired
   `|X|/(2N)` bound is violated by realizable Simmons allocations (logic-checker,
   numerically confirmed for |X| = 3, 5, 10), and the new `(|X|-1)/N` matches
   cipher-maps Prop 4.1's proven, tight bound (logic-checker, citation-verifier).
2. The fix has zero downstream blast radius: every reported e-value (Example 4.1,
   Table 4 case study) is entropy-based, not TV-constant-based; recomputed
   independently and matches (methodology-auditor, logic-checker).
3. The attribution reframe (Change A) is the honest, safe direction: it credits
   the framework for the three constructions and claims only the cost analysis
   plus the one new mechanism result (Fisher dilution), exactly what cipher-maps
   Rem 5.1 deferred (novelty-assessor, logic-checker).
4. All six round-5 citation fixes still resolve to the correct companion labels,
   with zero stale pre-fix cites remaining (citation-verifier, against `.aux`).
5. The Assouad rename and factor-2 TV correction (Change C) are intact and the
   pairwise-TV `(2eps/m)d_H` is numerically exact (logic-checker).
6. Build is clean: 25 pages, zero undefined references, zero package warnings
   (format-validator).

**Weaknesses**:
1. Three cosmetic overfull hboxes persist (worst 45pt, the Reproducibility
   `\url`/`\texttt` paragraph), and the "zero warnings" claim in CLAUDE.md/Makefile
   is inaccurate (format-validator; LOW, carry-over from round 5 F-1).
2. The spine (`cipher-map-formalism.md`) is now stale on two shared facts this
   paper gets right: the homophonic constant (spine still `|X|/(2 sum K)`) and
   the coincidence-oracle theorem number (spine says Thm 8.1; source `.aux` says
   8.2). Both are spine-side, not paper-side (logic-checker L-1, citation-verifier,
   literature-context; MEDIUM for the family, zero action on this paper).

**Finding Counts (this paper)**: Critical: 0 | Major (HIGH): 0 |
Minor (MEDIUM): 0 | Suggestions (LOW): 3.
**Family-side (spine) findings**: 2 (both out of this paper's edit scope).

---

## SECTION 1: VERDICTS ON THE 2026-06-03 CHANGES (primary deliverable)

### Change B (Thm 4.2 multiplicity correctness fix). VERDICT: CORRECT. PURGED.

This was the round's most important question, and it resolves cleanly in favor of
the fix.

(a) **cipher-maps Prop 4.1 states what we now cite.** `prop:homophonic`
(cipher_maps.aux:81 -> Proposition 4.1) proves the exact identity
`TV(Q, Uniform(im(enc))) = TV(D, K/N)` and, for the Simmons allocation
`K(x)=ceil(c D(x))`, the bound `< (|X|-1)/N` with `|X|-1` claimed tight. The
proof (cipher_maps.tex 554 to 587) is rigorous.

(b) **The old `|X|/(2N)` was genuinely violated.** Independent numerical
recompute of the worst-case Simmons allocation on a concentrated `D`:

| |X| | realized worst TV | old `|X|/(2N)` | new `(|X|-1)/N` | old violated? | new holds? |
|----|------|------|------|------|------|------|
| 3  | 0.390 | 0.300 | 0.400 | YES | yes |
| 5  | 0.434 | 0.278 | 0.444 | YES | yes |
| 10 | 0.464 | 0.263 | 0.474 | YES | yes |

The old bound under-stated the worst case by conflating per-element rounding
error (`< 1`) with TV deviation. The new bound holds and is approached (tight).

(c) **Our Thm 4.2 now states `(|X|-1)/N`, cites Prop 4.1, drops the flawed
aggregation.** Statement at main.tex 691 to 700; proof at 703 to 718 cites
`[Prop.~4.1]{towell2026cipher}`, claims only the "cost reading" (space/delta
trade-off) as this paper's addition, and contains no `|X|/(2N)` step. A
whole-file grep for `|X|/2`, `/(2N)`, `2 sum`, `{2N}` returns zero hits.

(d) **Nothing downstream depends on the old constant.** Example 4.1 (Zipf) and
Table 4 (case study) compute e from entropy, not TV; recomputed (baseline
e=0.717->0.72, combined 0.98) and matches. §6.4 and §6.5 use empirical TV and
the Glivenko-Cantelli law, not the analytical constant. Confirmed unaffected.

Detail: logic-checker.md (Change B), methodology-auditor.md.

### Change A (attribution reframe). VERDICT: HONEST AND CONSISTENT.

cipher-maps Rem 5.1 (`rem:delta-role`, cipher_maps.aux:123 -> Remark 5.1) does
name the three delta-reduction mechanisms and does defer their cost analysis to
"the companion work." The reframe is faithful to it. The four surfaces are
mutually consistent:
- Abstract (70 to 73): "the framework's three delta-reduction mechanisms ...
  contributing a Fisher-information dilution result for noise injection."
- §1 (148 to 177): "the constructions are the framework's, and our contribution
  ... is their analysis as cost-attached levers (the Fisher-information dilution
  of the first is the one new mechanism-level result)." Cites Rem 5.1 and Prop 4.1.
- Contribution item 3 (237 to 247): retitled "Cost analysis of the framework's
  delta-reduction levers"; singles out Fisher dilution as "new here," multiplicity
  as "building on the framework's homophonic identity," granularity "used as
  inherited."
- Conclusion (1829 to 1836): "The constructions are the framework's; the cost
  analysis, and the Fisher-information dilution ..., are ours."

No contradiction with "three" (the case study legitimately demonstrates "two of
the levers"; §9 says "the framework's three levers"). No over-claim of
multiplicity as novel. No genuine contribution weakened: the Fannes bridge and
the compositional pair, this paper's real novelty, are untouched and still front
and center. The reframe matches the spine Paper Map (§8). Detail:
logic-checker.md (Change A), novelty-assessor.md.

### Change C (Assouad rename + factor-2). VERDICT: INTACT.

Only "Assouad's lemma" describes Thm 5.2; the single "two-point method (Le Cam)"
at line 938 is the deliberate dual-role footnote contrast (correct per spine
§4A.3). Pairwise TV `(2eps/m)d_H` is numerically exact; KL-per-coordinate
`O(eps^2/m)` holds; the `2^{m/2}` hypercube packing is genuinely Assouad, giving
the stated `Theta(|Y1||Y2|/xi^2)` rate. Detail: logic-checker.md (Change C).

### Change D (six cites + orbit denominator). VERDICT: INTACT.

All six cites resolve against the companion `.aux` (table in citation-verifier.md);
zero stale pre-fix cites. The orbit set form uses `|X|` at both sites (818, 1121),
matching spine §4A.2. FPR is a Proposition citing both cipher-maps §7.4 and
algebraic Table 3. Detail: citation-verifier.md, logic-checker.md (Change D).

---

## SECTION 2: NEW INCONSISTENCIES SURFACED (none paper-side; two spine-side)

No new intra-paper or paper-into-companion inconsistency was introduced by the
2026-06-03 edits. Two family inconsistencies surfaced, both in the spine, both
because this paper is now MORE current than the spine:

- **Spine homophonic constant (MEDIUM, family; zero action on this paper).**
  `cipher-map-formalism.md` line 99 still carries the OLD `|X|/(2 sum_x K(x))`
  that Change B proves wrong. cipher-maps Prop 4.1 and this paper now agree on
  `(|X|-1)/N`. The spine is the lone holdout. Fix belongs in the spine.
- **Spine coincidence-oracle number (MEDIUM, family; zero action on this paper).**
  Spine §4A.2/§4A.4 say "Theorem 8.1 of the Cipher Maps paper"; the source `.aux`
  resolves `thm:coincidence-oracle` to **8.2**, which is exactly what this paper
  cites at line 1751. The paper is right; the spine is stale. Fix belongs in the
  spine.

Both are logged for the next cross-paper round. Per the task's scope exclusion
("companion papers' own internal issues"), neither requires a change to this
paper. They are recorded because the spine is declared authoritative on shared
definitions, so the divergence should not be left silent.

---

## SECTION 3: CARRY-OVER ITEMS (rounds 1 to 5), status this round

| ID | Item | Status |
|---|---|---|
| Round-5 six citation fixes | section/theorem cites | RESOLVED, verified intact |
| Round-5 orbit denominator `2^n -> |X|` | logic A3 | RESOLVED, both sites `|X|` |
| Round-5 Assouad rename + C-4 footnote | logic B2 / prose P-2 | RESOLVED |
| Round-5 Thm 5.2 pairwise-TV factor-2 | logic M-MED-2 | RESOLVED, `(2eps/m)` |
| Round-5 FPR Thm->Prop + double-cite | logic A1 | RESOLVED |
| Round-5 §6.5 panel label (centre) | methodology/prose M-MED-1 | RESOLVED |
| Round-5 §9 add C2 cross-reference | novelty N-2 | RESOLVED (1748 to 1755) |
| rev2 Example 4.1 numerics (519, 9.55) | methodology m-numerics | SETTLED (accepted rev2) |
| Round-5 overfull hboxes + "zero warnings" | format F-1 | OPEN (LOW, cosmetic) |
| Round-5 xi undefined at abstract | prose P-5 | OPEN (LOW, optional) |
| Round-5 "complete framework" softening | novelty N-3 | OPEN (LOW; better supported now) |

The substantive round-5 items are all resolved. Only LOW cosmetics remain.

---

## SECTION 4: Detailed Notes by Domain

### Logic and Proofs
Change B verified three ways (Prop 4.1 statement, old-bound violation, purge +
no downstream). Change A's four surfaces cross-checked and consistent with Rem
5.1. Change C Assouad math (factor-2, KL scaling) re-derived. Change D orbit
denominator and cites confirmed. One LOW: the spine still carries the old
constant (spine-side, not this paper). No new logic defect. Detail:
logic-checker.md.

### Novelty and Contribution
The reframe is a net honesty improvement with no novelty lost: the headline (C3
pair) and the Fannes bridge remain this paper's; item 3 is correctly demoted from
a construction-claim to a cost-analysis-claim, which is exactly what the hub
deferred. Contribution count steady at four; none rendered empty. N-2 (C2 cross-
reference) now resolved. Detail: novelty-assessor.md.

### Methodology
Zero empirical blast radius from Change B (the fixed constant is never plotted or
tabulated; Table 4 is entropy-based). Reproducibility block, Tables 1 to 3, and
the §6.5 panels are intact; the AND noise-floor reframing is preserved (not
"fixed"). The §6.5 panel mislabel from round 5 is fixed. Detail:
methodology-auditor.md.

### Writing and Presentation
The reframe reads cleanly across all four surfaces; no leftover "two constructions
of ours" sentence. The dual-role Le Cam/Assouad footnote is well-written. One LOW
optional: a one-clause note at the head of §4 reconciling the section title
("Constructions for Reducing delta") with the inherited-construction framing. No
notation drift introduced. Detail: prose-auditor.md.

### Citations and References
All six round-5 fixes hold; the two new 2026-06-03 cites (Prop 4.1, Rem 5.1) are
accurate; the coincidence-oracle `[Thm.~8.2]` is correct in this paper (the spine
is the stale one). Bibliography unchanged; zero undefined. Detail:
citation-verifier.md.

### Formatting and Production
Clean compile, 25 pages, zero undefined references, zero package warnings; three
cosmetic overfull boxes (carry-over). The "zero warnings" doc claim remains
inaccurate. Detail: format-validator.md.

---

## Literature Context Summary
No external scouts this round (verification-focused; the relevant context is the
family plus spine). External positioning (QIF, SSE, PPE, Simmons homophonic) is
unchanged from rounds 1 to 5 and untouched by the edits. The spine ownership
backbone (§4A: M1, M2, C1, C2, C3) is intact; this paper correctly owns M1
(shared) and C3, cites C1 (`|X|` denominator) and C2 (Thm 8.2), and does not
claim M2. The only family residue is two stale numbers in the spine itself.
Detail: literature-context.md.

---

## Recommendation and Prioritized Fix Order

**Recommendation: minor-revision.** The 2026-06-03 edit batch is correct and
regression-free. No critical or major issues in the paper. The paper is
submission-ready on the science; the open items are cosmetic or spine-side.

**Fix order (highest impact first):**

1. (LOW, paper, ~5 min) Clear the 45pt overfull box at the Reproducibility
   paragraph (wrap the `\url`/`\texttt` paths, e.g. local `\sloppy` or a
   url-breaking setup), or update the "zero warnings" claim in CLAUDE.md and the
   Makefile header to "clean compile, three cosmetic overfull boxes."
2. (LOW, paper, optional) One-clause note at the head of §4 reconciling the title
   "Constructions for Reducing delta" with the inherited-construction framing.
3. (LOW, paper, optional) Define xi at first abstract use (line 80), or accept as
   standard.
4. (LOW, paper, optional) Soften "complete framework" in the conclusion (1858),
   now better supported by the C2 cross-reference.
5. (MEDIUM, SPINE, not this paper) Update `cipher-map-formalism.md` line 99 to the
   homophonic constant `(|X|-1)/N` (cipher-maps Prop 4.1 form), retiring the old
   `|X|/(2 sum K)`.
6. (MEDIUM, SPINE, not this paper) Update `cipher-map-formalism.md` §4A.2/§4A.4 to
   call the coincidence oracle "Theorem 8.2 of the Cipher Maps paper" (source
   `.aux` confirms 8.2; this paper already cites 8.2 correctly).

Items 1 to 4 are minutes of optional polish on the paper; items 5 to 6 are
spine maintenance the author should schedule for the next cross-paper pass but
that do not block this paper. With or without them, the 2026-06-03 changes are
verified correct and the paper's interface to the hub is consistent.

---

## Review Metadata
- Specialist roles executed by the area chair directly (Task tool unavailable in
  this environment, as in the 2026-04-29 and 2026-06-02 rounds). Per-role reports:
  logic-checker.md, novelty-assessor.md, methodology-auditor.md, prose-auditor.md,
  citation-verifier.md, format-validator.md, plus literature-context.md.
- Cross-verifications performed:
  - Change B core: (i) cipher-maps Prop 4.1 statement+proof read in full and the
    `(|X|-1)/N` tight-constant claim confirmed; (ii) old `|X|/(2N)` recomputed by
    hand/numerically and found violated for |X|>=3; (iii) our Thm 4.2
    statement/proof read and the old constant confirmed purged whole-file; (iv)
    Example 4.1 and Table 4 e-values recomputed independently and confirmed
    entropy-based, hence unaffected. All verified.
  - Change A: cipher-maps Rem 5.1 read in full (it does defer all three
    mechanisms' costs); the four paper surfaces grepped and cross-read for
    consistency and over/under-claim. Verified.
  - Change C: Assouad pairwise-TV factor-2 and KL-per-coordinate recomputed
    numerically; "Le Cam" occurrences grepped (only the deliberate footnote
    contrast survives). Verified.
  - Change D: all six cites resolved against `cipher_maps.aux` / algebraic
    `main.aux` `\newlabel` entries; orbit denominator confirmed `|X|` at both
    sites. Verified.
  - Coincidence oracle: `thm:coincidence-oracle` resolved to 8.2 in
    `cipher_maps.aux`; the spine's "8.1" identified as the stale side. Verified.
  - Build: fresh `make`, exit 0, 25 pages, zero undefined refs, zero package
    warnings, three carry-over overfull boxes. Verified.
- Hallucination check: every quoted manuscript line and every cited companion
  label re-read against source (main.tex, cipher_maps.tex/.aux,
  algebraic/main.tex/.aux, cipher-map-formalism.md). No discrepancies.
- Disagreements among roles: none.
- Relationship to round 5 (2026-06-02): that round flagged the six citation
  drifts, the orbit denominator, the FPR over-attribution, the Assouad misnomer,
  the factor-2, and the §6.5 panel label. All are RESOLVED in the 2026-06-03
  batch and verified here. This round additionally (a) verifies the Thm 4.2
  constant fix end-to-end, (b) confirms the attribution reframe, and (c) surfaces
  the two spine-staleness numbers (homophonic constant, coincidence-oracle number)
  that the paper now correctly contradicts.
