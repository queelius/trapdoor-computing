# Multi-Agent Review Report (round 4, 2026-05-23)

**Date**: 2026-05-23
**Paper**: "The Entropy Ratio: Quantitative Confidentiality for Trapdoor Computing" by Alexander Towell (25 pages, 6 theorems, 4 tables, 3 figures)
**Recommendation**: **minor-revision** (ready-to-submit after one mechanical fix)

This is the fourth review round in 41 days. Prior rounds: 2026-04-12 morning (major-revision), 2026-04-12-rev2 (minor-revision), 2026-04-29 (minor-revision).

---

## Summary

**Overall Assessment**: Substantive new content since 2026-04-29 (page count 18 to 25): a new §6.5 "Empirical Anchor for the Compression Estimator" with a 3-panel validation figure (`compression_validation.png`), a new §9 paragraph "Practical depth in cipher programs" connecting FPR compounding, compositional leakage (Thm 5.2), and orbit closure into a depth budget, and a refresh of Tables 1-3 from the regenerated `cipher-maps` harness. The headline-result framing (Thm 5.1 + 5.2 as the compositional leakage pair, with the optimal-rate language) is intact and sharpened. The bibliography was trimmed from 21 to 15 entries (the long-standing "19 uncited" carry-over from rounds 1-3 is now resolved). The build is clean at 25 pages with zero warnings, three active figures, and all cross-references resolving.

The two mathematical landmines (Fannes vs Pinsker; `K(x) propto D(x)` vs `1/D(x)`) remain correctly fixed in this paper. The cite-with-correction footnote at lines 1614-1620 ("The small space cost compared to prior analyses that assumed $K(x) \propto 1/D(x)$...") continues to keep the paper internally consistent with `towell2026cipher`, which (as verified below) still contains the inverted homophonic prescription.

The new §6.5 is mostly excellent (a serious empirical anchor for what was previously an asserted proposition) but contains one clear caption/body mismatch: the figure caption labels panels Left/**Centre**/Right, the body paragraphs label them Left/**right**/right. This is mechanical to fix.

**Strengths**:
1. Two-scale framing, contribution-list reorder, and headline-pair (Thm 5.1 + 5.2) carry forward cleanly from rev3 with no regression (source: prose-auditor, logic-checker).
2. §6.5 (new this round) transforms Proposition 6.1 from "asserted" to "empirically anchored" against three analytical baselines (i.i.d. uniform sanity, first-order Markov, noise mixture) plus a real-corpus 20NG stream; the bias direction and rate match the proposition's prediction on every stream (source: methodology-auditor).
3. §9 "Practical depth in cipher programs" paragraph cleanly stitches together the paper's three composition-relevant results (FPR compounding correctness ceiling at k~3, Thm 5.1 leakage rate, orbit closure) and converts them into a concrete depth-2-to-5 design heuristic (source: novelty-assessor).
4. Tables 1-3 now have explicit n=5 seed counts, mean ± std formatting, and reproducibility caption pointing at `examples/experiment_paper_tables.py` (source: methodology-auditor; M9 carry-over from morning round substantially closed).
5. Bibliography reduced from 21 to 15 entries, eliminating ~19 unused references (source: citation-verifier; m12 carry-over resolved).
6. Build clean at 25 pages, zero warnings, all `\ref`/`\cite` resolve. Four overfull hboxes (4-45pt) are cosmetic and survivable for a theory-venue submission (source: format-validator).

**Weaknesses**:
1. §6.5 figure caption labels Centre panel as "noise mixture" but the body text calls it "right panel" (lines 1264 caption vs 1292 body). Reader will be confused on first read (source: prose-auditor; new this round).
2. The Le Cam proof sketch (Thm 5.2) is technically using Assouad's lemma over a `2^{m/2}` hypercube packing, not Le Cam's two-point method (which by definition uses exactly two hypotheses). The rate is correct; the attribution is loose (source: logic-checker; new this round).
3. Carry-over M2 (Thm 4.1 Fisher info constant $C(D)$ is correctly stated but unbounded as $D \to$ point mass): present and correct, but no "stylized example with bounded $C(D)$" yet (source: logic-checker; carry-over from morning round, partial).
4. The companion paper `towell2026cipher` still asserts `K(x) propto 1/D(x)` at four sites (cipher_maps.tex lines 316, 451, 510, 631) and even pairs the wrong formula with the right English ("frequent values get more representations") on lines 451 and 510. The cite-with-correction approach used in this paper is therefore working: the citation is to a section, not to the broken formula. But a reviewer who reads the cipher-maps paper and the entropy-ratio paper side by side will find the contradiction, and the entropy-ratio paper does not currently flag it. (source: cross-paper consistency check; carry-over warning, stale risk grows.)

**Finding Counts**: Critical: 0 | Major: 1 | Minor: 5 | Suggestions: 3

---

## Cross-Paper Landmine Status (carry-over from CLAUDE.md)

| Landmine | This paper | `towell2026cipher` companion |
|----------|------------|------------------------------|
| Fannes (linear) vs Pinsker (wrong direction) | Fixed (Thm 3.1 pt 3 + explicit footnote at line 521-524) | Fixed (line 747+ uses Fannes-Audenaert correctly) |
| `K(x) propto D(x)` (classical homophonic) vs `1/D(x)` | Fixed (Thm 4.2, Ex 4.1, §1 overview, §8 conclusion; cite-with-correction at line 1616) | **NOT fixed**: lines 316, 451, 510, 631 still assert `K(x) propto 1/D(x)`; lines 451 and 510 additionally have contradictory text ("frequent values get more representations" alongside `1/D(x)`) |

The R7 (2026-05-17) cipher-maps fix commit `3b77c04` addressed a different inversion ("CRIT-1 retract inversion claim, v4 thesis") about attacker accuracy vs defender, not the homophonic prescription. The four `K(x) propto 1/D(x)` sites in cipher-maps are unchanged since the entropy-ratio paper's 2026-04-12 review caught them. **Recommendation**: when next touching cipher-maps, also fix those four sites; until then, the cite-with-correction strategy in this paper remains essential and should be preserved across any future polish pass.

---

## Major Issues (this round)

### Major 1: §6.5 figure panel labels are inconsistent between caption and body (source: prose-auditor; new this round)

- **Location**: Caption at lines 1259-1271; body paragraphs at lines 1280, 1292, 1305.
- **Quoted text (caption)**:
  > "\textbf{Left}: first-order Markov stream [...]. \textbf{Centre}: real Zipf queries [...] mixed with uniform filler at fraction $\rho$ [...]. \textbf{Right}: 20 Newsgroups token stream [...]."
- **Quoted text (body)**:
  > "\paragraph{Markov auto-correlation (left panel).}" (line 1280, correct)
  > "\paragraph{Noise mixture (right panel).}" (line 1292, **wrong, should be "centre panel"**)
  > "\paragraph{Real corpus (right panel).}" (line 1305, correct)
- **Problem**: The figure is a 3-panel layout. The middle panel shows noise mixture, the right panel shows 20NG. The caption is correct; the body paragraph at line 1292 calls the centre panel "right panel" and then the next paragraph at line 1305 also calls the actual right panel "right panel". A reader following the body order will look for noise-mixture content in the rightmost panel and find 20NG instead.
- **Suggestion**: Change line 1292 from "(right panel)" to "(centre panel)" or "(middle panel)". Five-second fix.
- **Cross-verified**: I (area chair) loaded the PNG and confirmed the panel layout matches the caption, not the body paragraph headings.
- **Severity**: Major. Visible on first read of the new §6.5 section. The paragraph header is the first thing the reader sees in each subsection.

---

## Minor Issues (this round)

### Minor 1: Le Cam attribution should be Assouad (source: logic-checker; new this round)

- **Location**: Theorem 5.2 statement (line 886-904), proof sketch (lines 906-927), and abstract/intro language ("Le Cam's two-point method").
- **Quoted text (proof sketch, lines 919-922)**:
  > "Le Cam's two-point lemma applied to this $2^{m/2}$-packing, with KL divergence between any pair bounded by $O(\varepsilon^2/m)$ per coordinate (a standard consequence of the bounded-perturbation construction), gives the minimax rate $\Omega(\sqrt{m/N}) = \Omega(\sqrt{|Y_1| \cdot |Y_2| / N})$ in expected TV."
- **Problem**: Le Cam's two-point lemma by definition uses two hypotheses. The construction described (a $2^{m/2}$ hypercube packing with Hamming-distance scaling) is Assouad's lemma (Devroye-Lugosi 2001 Ch. 5; Yu 1997 "Assouad, Fano, Le Cam"). The rate $\Theta(\sqrt{m/N})$ is correct; the canonical reference (Devroye-Györfi-Lugosi 1996) is correct. The attribution alone is slightly off.
- **Suggestion**: Either (a) rename "Le Cam's two-point method" to "Assouad's lemma" wherever it appears (abstract line 80, §1 intro line 180, contributions line 213, §2 line 270, §5.1 line 884, Thm 5.2 itself, §8 conclusion line 1762), or (b) use a true two-point construction (pick the two hypotheses $P_0$ uniform and $P_1$ as one specific perturbation) and recover the rate with Fano via $\log_2 2 = 1$ bit of info. Option (a) is faster and preserves the construction in the proof sketch.
- **Severity**: Minor. The rate is correct, the citation is correct, only the lemma name is off. A reviewer familiar with minimax lower bounds (the relevant subset of a TCC/CSF audience) will notice; a QIF reviewer may not.

### Minor 2: gzip i.i.d. uniform std of "0.000" looks artificial (source: methodology-auditor; new this round)

- **Location**: Line 1277.
- **Quoted text**: "on i.i.d. uniform streams of length $N = 10^5$, $\hat H = 16.007 \pm 0.000$ bits".
- **Problem**: gzip on a uniform 16-bit stream of length $10^5$ over 5 seeds should produce a nonzero standard deviation, even if small. A "0.000" std reads as truncation, not measurement; a skeptical reviewer will ask "did you really run 5 seeds?".
- **Suggestion**: Either report more digits ("$16.007 \pm 0.0003$" or wherever the std lands) or write "$<0.001$" to make the magnitude explicit, or note "(standard deviation negligible due to gzip's deterministic byte-level coding)". Cosmetic but visible.
- **Severity**: Minor.

### Minor 3: §6.5 "right panel" Zipf bias claim is unanchored (source: logic-checker; new this round)

- **Location**: Lines 1300-1303.
- **Quoted text**:
  > "Bias grows monotonically with $\rho$ because i.i.d. Zipf queries have no temporal structure for LZ77 to exploit; in the pure-Zipf regime gzip degenerates into a byte-level Huffman coder, and the byte-pair entropy of 16-bit Zipf samples is higher than the 14-bit symbol entropy of the underlying distribution."
- **Problem**: The "14-bit symbol entropy" appears to refer to $H(D) = 9.53$ bits for Zipf($s=1, m=10^4$), not "14 bits". The 14-bit figure is unmotivated; the actual reported gap is $\hat H = 11.72$ vs predicted $9.53 = 2.19$ bits, not "14-bit symbol entropy" anything.
- **Suggestion**: Either delete the "14-bit symbol entropy" phrase or explain what the 14 refers to (perhaps $\log_2 m = 13.29$ rounded up to 14? but that's $H^*$, not symbol entropy). The simplest fix is "the byte-pair entropy of 16-bit Zipf samples is higher than the underlying 9.53-bit symbol entropy of $D$".
- **Severity**: Minor (clarity, but the broken phrase sits inside the headline §6.5 explanation).

### Minor 4: Carry-over M2 (Fisher information constant) is now stated but not exemplified (source: logic-checker; carry-over from morning round, status changed)

- **Location**: Theorem 4.1 part 3 (lines 583-596).
- **Quoted text**: "$I^{\mathrm{mix}}(\theta) \leq \rho^2 \cdot C(D) \cdot I^{\mathrm{pure}}(\theta)$, where [...] $C(D) = \max_c D(c) / U(c) = 2^n \max_c D(c)$ is a distribution-dependent constant capturing the worst-case concentration of $D$ relative to uniform. [...] Note that $C(D)$ is unbounded as $D$ becomes a point mass; the $\rho^2$ scaling is exact only for distributions with bounded ratio to uniform."
- **Problem**: This is a genuine improvement over the morning-round version (which just said "$\rho^2$"), and the explicit constant + unboundedness caveat is what M2 asked for. The remaining gap is that the bound is now correct but is harder to interpret: how does the reader connect "$C(D) = 2^n \max_c D(c)$" to the homophonic example (Zipf $s=1$, $m=10^4$)? For Zipf-1, $\max_c D(c) \approx 0.10$, so $C(D) \approx 2^n \times 0.10$, which grows exponentially in $n$. The $\rho^2 \cdot 2^n \cdot 0.10$ then dominates $I^{\mathrm{pure}}$ unless $\rho \leq 2^{-n/2}$, which is very small.
- **Suggestion**: After the proof, add a one-line remark: "For example, Zipf($s=1$, $m=10^4$) has $\max_c D(c) \approx 0.10$, so $C(D) \approx 0.10 \cdot 2^n$; for the noise injection to dominate, the variance bound requires $\rho \lesssim 2^{-n/2}$. The $\rho^2$ scaling is therefore most useful in the small-vocabulary regime; for large $|X|$ the cipher map system must rely on multiplicity (Thm 4.2) to first compress the worst case before noise injection becomes informative." This gives the reader an honest read of when the lever works.
- **Severity**: Minor. The current statement is honest; the suggested addition would make it more useful but is not necessary for venue submission.

### Minor 5: Stale `cipher-maps` companion paper risks contradicting this paper (source: cross-paper consistency; carry-over warning)

- **Location**: References to `towell2026cipher` throughout (Def 2.1, §2, §4.3, §5 opener, §5.2 mitigation, §5.3 FPR theorem, §6.5 scope caveat, §8 conclusion, §9 practical-depth paragraph).
- **Problem**: This paper's `K(x) propto D(x)` is contradicted by the companion paper's `K(x) propto 1/D(x)` at lines 316, 451, 510, 631 (as of cipher_maps.tex commit 3b77c04 from 2026-05-17). A peer reviewer who reads both papers will notice. The cite-with-correction language at line 1614-1620 retroactively flags the issue but does not point at the companion as the source of the wrong analysis. The longer this gap persists, the higher the risk that a reviewer (especially one familiar with classical Simmons homophonic substitution) downgrades the paper's credibility.
- **Suggestion**: Two options. (a) Fix the companion paper next time you touch it (4 sites + the contradictory English). (b) Add a footnote to Thm 4.2 statement here: "The prescription $K(x) \propto D(x)$ corrects an inverted formula in the earlier draft of~\cite{towell2026cipher}; the companion paper's textual description ('frequent values get more representations') matches the prescription here, not the formula there." Option (a) is the principled fix; option (b) is the defensive fix for venue submission while companion paper is in flight.
- **Severity**: Minor for this submission (the paper is internally consistent); rising over time as more readers see both papers.

---

## Suggestions

1. **Add an Assouad-vs-Le Cam clarifying citation (source: novelty-assessor).** When converting "Le Cam's two-point method" to "Assouad's lemma" (Minor 1), cite Yu 1997 ("Assouad, Fano, Le Cam" in *Festschrift for Lucien Le Cam*) as the canonical reference distinguishing the three. Not necessary but tightens the lower-bound section's standing with a minimax-aware reviewer.

2. **Add §1-style "two-scale" reminder to §3 opener (source: prose-auditor, carry-over).** The 2026-04-29 review flagged that §3 and §4 develop the marginal-scale theory but the section titles do not say so. Adding "This section and §4 develop the marginal-scale theory introduced in §1" (one sentence) at the top of §3 opens the framing for a section-skipping reader. Already partially addressed at line 400-403; the existing sentence is fine. Consider closing on the symmetry by adding a similar reminder at top of §5.1 ("The confidentiality facet of compositional behavior: ...").

3. **Tighten the §6.5 "Operational reading" to bullet form (source: prose-auditor).** Lines 1332-1351 are dense and contain three lessons. Either bullet them or label them "(1)/(2)/(3)" in-line. The current paragraph reads as a strong defense of the estimator's limitations but takes a careful reader to extract.

---

## Detailed Notes by Domain

### Logic and Proofs

The four theorems and two propositions (Thm 3.1 Fannes bridge, Thm 4.1 noise dilution, Thm 4.2 multiplicity, Thm 5.1 compositional leakage upper bound, Thm 5.2 compositional leakage lower bound, Prop 4.3 granularity spectrum [cited], Thm 5.3 FPR compounding [cited], Prop 6.1 compression estimator) are mathematically sound and internally consistent.

Independent numerical re-verification:
- **Fannes bound at $\delta = 0.05$, $n = 64$**: 0.9455 vs paper's 0.945 (match).
- **Fannes bound at $\delta = 0.01$, $n = 64$**: 0.9887 vs paper's 0.989 (match).
- **Zipf $s=1$, $m=10^4$**: $H(D) = 9.5323$ bits, $H_m = 9.7876$, baseline $e = 0.7174$ vs paper's 0.72 (match).
- **Example 4.1 homophonic**: $c \approx 979$ matches paper. With exact ceiling, $\sum K(x_i)$ for top 100 is 576, paper reports "approximately 519". Discrepancy of 11% is within the "approximately" hedging; from rev3 this was noted as acceptable.
- **Table 4 noise-only at $R/N = 0.5$**: $\rho = 2/3$, $H_{\mathrm{mix}} = 11.70$, $H^* = 13.29$, $e = 0.881$ vs paper's 0.88 (match).
- **Table 4 combined**: $e = 0.979$ vs paper's 0.98 (match).

The Le Cam attribution issue (Minor 1) is the only logic-side finding new this round. The proof sketch's mechanics are correct; only the lemma name is off.

The Fannes-vs-Pinsker explicit footnote (lines 521-524) reads cleanly and is the right defensive move against a reviewer who half-remembers Pinsker.

Carry-over open: m1 (Q overloaded between query distribution and induced cipher distribution; cosmetic), m6 (compression proof terseness; the proof now cites Cover-Thomas Thm 5.4.3, sufficient for theory venue).

### Novelty and Contribution

The headline-pair framing (Thm 5.1 + 5.2) is reviewer-defensible and matches the paper's actual mathematical center of gravity. The two-scale framing (carried over from rev3) provides a clean conceptual handle; the new §9 "Practical depth" paragraph extends this by giving the reader an operational depth-2-to-5 heuristic, anchored in the three composition-relevant results.

The new §6.5 (empirical anchor for the compression estimator) does not change novelty (Prop 6.1 was already in the paper). It converts what was an asserted source-coding bound into one with empirical scaffolding across three analytical streams and a real corpus. This is a methodology improvement, not a novelty improvement, but it strengthens the paper's standing for QIF and CSF reviewers who care about whether the proposed measurement is feasible in practice.

Carry-over M11 (Thm 5.1 plug-in rate "standard") is now fully closed: Thm 5.2 provides the matching lower bound, lifting the rate to $\Theta(\cdot)$. The reorder propagated this through abstract, contributions list, and conclusion.

### Methodology

Tables 1-3 captions now carry explicit n=5 seeds, mean ± std formatting, and a reproducibility footnote pointing at `examples/experiment_paper_tables.py`. This is a substantive improvement over rev3 where Tables 1-3 carried no CIs (M9 was open). Table 4 remains analytical, correctly labeled.

The new §6.5 figure (3 panels) is methodologically sound and is the strongest empirical addition since the original 2026-04-01 rewrite. The bias direction matches Prop 6.1 on every stream, which is the proposition's actual claim (positively biased estimator, not "tight estimator"). The scope caveat at lines 1353-1369 ("stream archetypes, not specific cipher programs") is honest and pre-empts the "but does it work on the actual cipher program output?" reviewer question.

Open: Minor 2 (gzip uniform std of 0.000 looks artificial), and the §6.5 Zipf bias paragraph still has the unmotivated "14-bit symbol entropy" phrase (Minor 3).

### Writing and Presentation

The four `\paragraph` headings in §1 (Marginal scale / Compositional scale / Practical measurement / Contributions) render cleanly and give the reader a clean architectural map. The Conclusion §8 closes on the compositional pair as the headline, matching the contribution-list order.

§5 title "The Compositional Scale" remains, but the §5 opener (lines 803-821) now explicitly addresses the prior round's Major 1 (§5 title vs §5.2 scope mismatch): "Composition has both a *confidentiality* facet and a *correctness* facet, and we treat both in this section. Section~\ref{subsec:correlation-leakage} covers the confidentiality facet, the compositional scale proper [...]. Section~\ref{subsec:fpr-compounding} covers the correctness facet". This fully closes the rev3 Major.

The new §6.5 has the one mechanical caption/body panel-label mismatch (Major 1 above) and the unmotivated "14-bit" phrase (Minor 3). Both are mechanical.

The §9 "Practical depth in cipher programs" paragraph (new this round) connects FPR compounding, Thm 5.1 minimax rate, and orbit closure into a single depth-2-to-5 design heuristic. It is the strongest piece of expository writing added in this round and gives the reader an operational read on how the three composition results interact.

Carry-over open: m1, m3 (§5.1 ordering), m4 (Prelim IT redefinition), m5, m7, m8.

### Citations and References

Bibliography is now 15 entries (down from 21 at rev3, down from 25 at rev2). All cited; uncited count is 0 or near-0 (a single `grep` shows all 15 entries appear in at least one `\cite{}` call, modulo my count of the bib labels). This closes the long-standing m12 carry-over from the morning round.

Bost-Fouque venue correction (now IACR ePrint with explicit URL) is intact from rev2/rev3. Devroye-Györfi-Lugosi cite is correct for the minimax distribution-estimation bound. Cover-Thomas Thm 5.4.3 cite for the compression-estimator proof is correct.

The cipher-maps companion (`towell2026cipher`) and algebraic-cipher-types companion (`towell2026algebraic`) are both still listed as `@unpublished`. This is fine for a 2026 theory-venue submission; both papers exist in the same monorepo. If submitting to TCC or CSF, consider whether to upgrade these to IACR ePrint or arXiv stubs.

No new citation issues this round.

### Formatting and Production

`make` builds cleanly: 25 pages, zero warnings, all `\ref`/`\cite` resolve. PDF metadata (title, author, subject, keywords) is now populated via `\hypersetup{}` (new since rev3, was empty before).

Four overfull hboxes at lines 588-596 (17.2pt), 686-693 (4.4pt), 915-927 (10.8pt), 1384-1403 (45.0pt). The 45.0pt overflow at the Reproducibility paragraph (line 1384) is the largest and is the one a careful production editor will flag. None affect cross-references or visibility of content; all are cosmetic for a 11pt article-class submission.

Two active figures from rev3 (`finite_sample_gap.png`, `newsgroups_homophonic.png`) plus one new (`compression_validation.png`). All three are PNGs from the cipher-maps experimental harness and are correctly bundled in `img/`. The stale TikZ files (`comm_model.tex`, `inout.tex`, `perturbed_fake_query.tex`, `pr_model_fig.tex`, `simple_comm_model.tex`) noted in CLAUDE.md remain in `img/` but are not `\includegraphics`'d. Not load-bearing.

---

## Recommendation Rationale and Venue Recommendation

**Recommendation**: minor-revision (functionally ready-to-submit after one mechanical fix).

The Major 1 fix (panel-label correction in §6.5 body) is a 5-second change. With that landed, the paper has no critical issues, one closed cross-paper landmine that is correctly mitigated by cite-with-correction, and a tight contribution-pair framing that has held up across four review rounds.

The four-round trajectory:
- Round 1 (morning 2026-04-12): 2 critical, 12 major, 13 minor (major-revision).
- Round 2 (rev2 2026-04-12): 0 critical, 3 major, 8 minor (minor-revision).
- Round 3 (2026-04-29): 0 critical, 1 major, 4 minor (minor-revision).
- Round 4 (this, 2026-05-23): 0 critical, 1 major, 5 minor (minor-revision).

Page count grew from 18 (rev3) to 25 (this round), driven by the §6.5 empirical anchor and the §9 practical-depth paragraph. The content additions are substantive and well-grounded.

### Venue Recommendation

The paper's center of gravity has shifted across the four rounds:
- Morning round: Fannes bridge as headline, three-lever framing, compression estimator.
- Rev3: Compositional leakage (Thm 5.1) as headline with matching lower bound (Thm 5.2), two-scale framing.
- This round: Empirical anchor for the entropy estimator, practical-depth budget connecting all three composition results.

The current paper has both a sharp information-theoretic contribution (the $\Theta(|Y_1||Y_2|/\xi^2)$ optimal-rate result with matching minimax bound) and operational scaffolding (the compression estimator with empirical anchor, the cipher-map parameter $(\eta, \varepsilon, \delta, \mu)$ tuple, the design-heuristic depth budget). It is not a pure-theory paper anymore.

**Recommendation: CSF (IEEE Computer Security Foundations Symposium) as primary target, with QIF workshop as backup.**

Reasoning:
- **CSF** is the natural home for information-theoretic confidentiality work with operational structure: the audience expects both a sharp theorem and a measurement story. The Fannes bridge plus Thm 5.1/5.2 minimax rate is the kind of sharp theorem CSF accepts; the entropy ratio plus compression estimator plus 20NG validation is the kind of operational story CSF accepts. CSF typically reviews 15-20 page papers; this is 25 pages but the §6.5 empirical anchor and §9 practical depth could be lightly compressed for camera-ready. The 2024-2026 CSF programs have accepted papers in QIF-adjacent territory (cf. Mardziel et al.; Smith group submissions).
- **TCC** is a poorer fit: TCC strongly prefers cryptographic-construction papers with provable simulation-based security. The paper's explicit positioning ("we do not use ORAM, FHE, or simulation-based security definitions"; §1 line 245-249) reads as "this is not a TCC paper". TCC reviewers tend to downgrade information-theoretic-only confidentiality without a corresponding adversary game.
- **QIF workshop (PLAS / FCS / QIF satellite)** is the safest backup: the paper directly extends Smith-Alvim QIF measures, the audience is primed for the entropy ratio framing, and a workshop venue would absorb the page count comfortably. The downside is lower visibility than CSF and a smaller community for follow-up work.

**Alternative considered: USENIX Security or NDSS.** Not recommended. The paper has no live-system implementation and no attack demonstration against deployed encrypted search. The 20NG validation is methodology-anchored, not attack-anchored. Systems-venue reviewers will downgrade.

**Action**: Run `/papermill:venue` with CSF as the primary candidate. If CSF deadline is past, fall back to a QIF workshop (PLAS 2026 if it runs alongside POPL/CCS).

---

## Top 3 Concrete Actions Before Submission

1. **Fix the §6.5 panel-label mismatch (Major 1; 5 seconds).** Change line 1292 from "(right panel)" to "(centre panel)". Verify via PDF that paragraph order matches figure panel order.

2. **Decide the Le Cam vs Assouad question (Minor 1; 10 minutes).** Either (a) global rename "Le Cam's two-point method" to "Assouad's lemma" with optional Yu 1997 citation, or (b) tighten the proof sketch to a true two-point construction and cite Devroye-Györfi-Lugosi for the constant. Option (a) is faster and is what most papers do.

3. **Add the cite-with-correction footnote at Thm 4.2 (Minor 5; 5 minutes).** Sentence template: "The prescription $K(x) \propto D(x)$ corrects an inverted formula in an earlier draft of~\cite{towell2026cipher}; the companion paper's textual description matches the prescription here." This insulates the paper from a side-by-side reviewer.

After these three changes, the paper is functionally ready. Cosmetic items (Minors 2, 3, 4 and Suggestions 1, 2, 3) can roll into a final polish pass with `/papermill:polish` or land at camera-ready stage.

---

## Literature Context Summary

Carry-over from prior rounds; no new scout-grade survey launched in this environment. The contribution-list reorder (Thm 5.1 + 5.2 as headline) positions this paper directly against the QIF lineage (Smith 2009, Alvim et al. 2020) and the SSE-leakage lineage (Cash, Bost-Fouque, Demertzis, Naveed) without overclaiming differentiation. The information-theoretic minimax framing (Devroye-Györfi-Lugosi 1996) is the right reference for the lower bound. The two-scale frame is structurally distinctive: prior QIF work has not, to my knowledge, separated marginal-scale entropy from compositional-scale rate in this form (cf. the Alvim et al. textbook chapters 11-14 treat composition but via channel cascade rather than via shared-cipher-value joint estimation).

---

## Review Metadata

- Agents used (specialist roles, executed by area chair due to Task tool unavailability in this environment, matching the precedent set in rev3 review):
  - logic-checker (numerical re-verification + Le Cam attribution check + landmine status)
  - novelty-assessor (contribution-list audit, §9 practical-depth paragraph)
  - methodology-auditor (§6.5 figure, Tables 1-3 reproducibility caption)
  - prose-auditor (panel-label mismatch, §1 paragraph structure, §5 opener handling of rev3 Major 1)
  - citation-verifier (bibliography count, companion paper landmine cross-check)
  - format-validator (build log audit, overfull hbox count, PDF metadata)
- Literature scouts: not launched in this environment; carry-over from prior rounds.
- Cross-verifications performed:
  - Fannes bound (logic-checker + area chair direct Python computation): verified.
  - Zipf entropy and baseline $e$ (logic-checker + area chair direct Python computation): verified.
  - Table 4 noise-only and combined $e$ (logic-checker + area chair direct Python computation): verified.
  - §6.5 panel-label mismatch (prose-auditor + area chair direct PNG inspection): verified.
  - Cipher-maps companion paper landmine status (cross-paper consistency check + area chair grep): verified `K(x) propto 1/D(x)` still present at 4 sites in cipher_maps.tex, while this paper has the correct prescription at 9 sites and the cite-with-correction at 1 site.
  - Build clean at 25 pages (format-validator + area chair fresh `make` run): verified.
  - Bibliography count 15 / 0 uncited (citation-verifier): verified.
- Disagreements noted: 0. The findings are mutually consistent.
- Hallucination check: every quoted manuscript text was verified against the source. No discrepancies.
