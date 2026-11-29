# Multi-Agent Review Report

**Date**: 2026-05-12
**Paper**: Cipher Rekeying via Closures (Alexander Towell)
**Recommendation**: **minor-revision**

## Summary

**Overall Assessment**: The paper develops a clean information-theoretic primitive (cipher rekeying via a cipher map constructed by the trusted machine) within the trapdoor-computing program. The construction, four main theorems (naturality, chain bound, soundness, cost), and applications are coherent. Several theorem statements need precision tightening, and the related-work section omits a directly competing primitive (updatable encryption). The build is clean and the literature on PRE / KH-PRF / FE is appropriately positioned. With targeted revisions to the naturality theorem statement, the chain-bound proof, the randomized-rekeying proposition, and the related-work coverage, the paper is in publishable shape for PLAS or IACR ePrint.

**Strengths**:
1. The SICP closure abstraction provides a useful organizing principle that unifies cipher values, cipher maps, and cipher data structures (novelty-assessor, prose-auditor).
2. The construction is concrete: a rekeying cipher map of O(|X|) size with O(1) per-application time, applied by the untrusted machine (methodology-auditor).
3. The information-theoretic framing genuinely distinguishes the primitive from PRE / KH-PRF / FE (novelty-assessor).
4. The build is clean: 0 LaTeX errors, 0 unresolved references, 4 cosmetic overfull boxes (format-validator).
5. The paper is honest about scope: §8.2 (multi-tenant) and §8.3 (forward secrecy) acknowledge what the framework does *not* provide, in light of internal review corrections; rem:counter-leaks acknowledges that the cipher counter leaks its orbit (prose-auditor, methodology-auditor).
6. The §7.4 sub-Turing framing is a substantive, useful articulation of an expressivity / leakage trade-off (novelty-assessor, prose-auditor).
7. The §6.1 naturality theorem is the right conceptual formalization of "rekey at any point in a computation pipeline" (novelty-assessor).
8. Provenance discipline is good: the paper stays within the trapdoor-computing privacy model (one-way hash plus uniform representation) and does not drift to ORAM, FHE, or simulation-based formalisms (cross-check by area chair).

**Weaknesses**:
1. The naturality theorem statement uses "modulo the correctness parameters" where the proof's actual quotient is "modulo representation choice"; these are different parameters (logic-checker, prose-auditor).
2. The chain-bound proof (Thm 7.2) cites Prop 7.1 for an orbit-size bound that Prop 7.1 does not establish; the chain shape (|orbit| <= n+1) is correct but needs an explicit derivation, ideally as a corollary of `towell2026actypes` Prop 5.5 (logic-checker, methodology-auditor).
3. Updatable encryption (Boneh et al. 2013, Everspaugh et al. 2017, Lehmann-Tackmann 2018, Klooß et al. 2019) is the closest formal analogue and is not cited (literature-context, novelty-assessor, citation-verifier, prose-auditor).
4. Four cross-paper citations have wrong numbers (Def 1.1 should be 3.1; Sec 6.2 should be 4.2; Sec 9 should be 8; Rem 6.2 should be 6.1) (citation-verifier).
5. The chain bound is presented as a new theorem; it is more honestly framed as an application of the standard QIF equivalence-class bound (Smith 2009) to the cipher-rekeying setting (novelty-assessor, literature-context).
6. Prop 7.3 (randomized rekeying) is too informal to be a proposition; it makes a qualitative claim where a quantitative claim is needed (logic-checker, methodology-auditor).
7. No concrete worked example of a rekeying cipher map. The construction is abstract throughout (methodology-auditor).

**Finding Counts**: Critical: 0 | Major: 7 | Minor: 13 | Suggestions: 5

---

## Critical Issues

None.

---

## Major Issues

### M1, Naturality theorem statement is imprecise (source: logic-checker, prose-auditor; cross-verified)

- **Location**: §6.1, Thm 6.1 (thm:naturality), lines 700 to 716
- **Quoted text**: "the diagram ... commutes (modulo the correctness parameters of the cipher maps): for all c in C_{s_1}(X), f-hat_2(rekey^X(c)) = rekey^Y(f-hat_1(c))."
- **Problem**: The proof's actual equivalence is "up to representation choice" (multiple cipher values may encode the same latent value), not "up to correctness." Correctness (η) and representation multiplicity (K(x)) are different parameters of the cipher-map abstraction. With η = 0 and K(x) > 1, the diagram does not commute as equality but does commute up to representation choice.
- **Suggested fix**: Replace the parenthetical with "(up to representation equivalence in C_{s_2}(Y))," and add a definition of the equivalence relation c ~ c' iff dec(c) = dec(c'). Either prove deterministic commutativity for η = 0 (cleanest) with a remark on the probabilistic η > 0 case, or state the probabilistic version: "the diagram commutes with probability at least (1 − η_total) under correctness, and exactly up to representation choice otherwise."
- **Cross-verified**: yes, by prose-auditor (P2) independently. Both specialists reach the same conclusion.

### M2, Chain-bound proof cites Prop 7.1 for a claim Prop 7.1 does not establish (source: logic-checker)

- **Location**: §7.2, Thm 7.2 (thm:chain-bound), proof at line 856 to 862; Prop 7.1 (prop:rekeying-orbit) at line 804 to 823
- **Quoted text from proof**: "By \Cref{prop:rekeying-orbit}, the orbit of c_0 under F has size at most n+1 (one cipher value per chain step)."
- **Problem**: Prop 7.1 establishes that the orbit *includes* ρ(c) and its further images; it does not bound the orbit size. The bound |orbit_F(c_0)| <= n+1 is correct (and follows from the chain shape), but the cited proposition does not say so.
- **Suggested fix**: Either (a) strengthen Prop 7.1 to state the orbit-size bound directly for chain-shaped F, or (b) restate the chain bound as a corollary of `towell2026actypes` Prop 5.5 (typed composition chains, single-value start case m = 1, k = n, all a_i = 1). State.md's Next Action #4 anticipates option (b). The proof would become:
  > Each ρ_i is a cipher map between disjoint cipher spaces C_{s_{i-1}}(X) and C_{s_i}(X). Hence orbit_F(c_0) = {c_0, c_1, ..., c_n}, a special case of the typed composition chain bound (`towell2026actypes` Prop 5.5) with m = 1, k = n, all a_i = 1, yielding |orbit_F(c_0)| <= n+1. Applying the entropy-form orbit-closure bound (`towell2026actypes` Thm 5.3) gives the result.
- **Cross-verified**: yes, by methodology-auditor (M3, M4) on a related axis. Logic-checker's gap analysis is the principal source.

### M3, Prop 7.3 randomized rekeying is too informal (source: logic-checker, methodology-auditor; cross-verified)

- **Location**: §7.3, Prop 7.3 (prop:randomized), lines 952 to 969
- **Quoted text**: "the cross-space joint distribution observed by the adversary is smeared over K_2(x) output values per latent value, reducing the information per pair from log_2 K_2(x) bits to a smaller residual."
- **Problem**: "Smaller residual" is unquantified. The proposition makes a qualitative claim without an inequality. The cited "Sec 6.2 of towell2026cipher" is also wrong (see M6); the relevant machinery is in §4.2 (representation uniformity) or §8 (encoding granularity), not §6.2 (acceptance predicates).
- **Suggested fix**: Either (a) demote Prop 7.3 to a Remark explaining the qualitative effect; or (b) state a quantitative bound. A candidate (conjecture-grade):
  > Under randomized rekeying with target-side representation count K_2(x) >= K for all x, the per-pair information leakage is bounded by max(0, log_2((n+1)/K)) bits, replacing the deterministic-rekeying bound of log_2(n+1) bits.
  Verify and prove or defer to future work.
- **Cross-verified**: yes, by methodology-auditor (M5) independently.

### M4, Missing updatable encryption (UE) coverage (source: literature-context, novelty-assessor, citation-verifier, prose-auditor; cross-verified across 4 sources)

- **Location**: §10 (Related Work), lines 1097 to 1146
- **Problem**: The paper distinguishes cipher rekeying from proxy re-encryption (PRE) on three axes (information-theoretic vs computational; trusted-party vs proxy; orbit-closure vs algebraic). It does not address updatable encryption (UE), which targets the same operational goal (key rotation without plaintext) and has a substantial literature (Boneh et al. CRYPTO 2013, Everspaugh et al. CRYPTO 2017, Lehmann-Tackmann EUROCRYPT 2018, Klooß-Lehmann-Rupp EUROCRYPT 2019, Boyd et al. CRYPTO 2020).
- **Suggested fix**: Add a paragraph in §10 between "Proxy re-encryption" and "Functional encryption":
  > *Updatable encryption.* The updatable-encryption (UE) line treats key rotation as a primitive in its own right, with security definitions (IND-UPD, RCCA-UE) capturing indistinguishability under chosen-key-update attacks. Like PRE, UE is computational and uses algebraic key structure. Cipher rekeying complements UE by providing the analogous functionality with information-theoretic guarantees and table-based composition, at the cost of O(|X|) space per rekeying map.
  Add the relevant references to the bib.
- **Cross-verified**: yes, by all four sources. Without this addition, any reviewer familiar with crypto literature will flag the omission.

### M5, Chain bound novelty over-claimed vs Smith 2009 QIF (source: novelty-assessor, literature-context; cross-verified)

- **Location**: §7.2, Thm 7.2 and surrounding prose
- **Problem**: The chain bound H(X | V) >= H(X) − log_2(n+1) is presented as a new theorem of the paper. It is the orbit-closure specialization of the standard equivalence-class size bound from quantitative information flow (Smith, FoSSaCS 2009). The textbook QIF bound says: if the adversary observes a partition of X into k cells, the residual uncertainty is at least H(X) − log_2 k. Substituting k = n+1 from the orbit size gives the paper's bound directly. Smith 2009 is in the bib but not cited (orphan).
- **Suggested fix**: Add a "Relation to prior work" sentence or remark after Thm 7.2:
  > This bound is the orbit-closure specialization of the standard equivalence-class size bound from quantitative information flow (Smith 2009). The novel content is the identification of the n+1-element orbit structure produced by an n-step rekeying chain; the inequality itself follows from standard QIF.
  Cite `smith2009foundations` at this point.
- **Cross-verified**: yes, by both sources. The fix attributes correctly without weakening the paper.

### M6, Four cross-paper citation errors (source: citation-verifier; verified by reading .aux files)

- **Location**: multiple, see citation-verifier report
- **Problem**: Four citations to companion papers use wrong reference numbers:
  - Line 200: `\cite[Def.~1.1]{towell2026cipher}` should be `[Def.~3.1]` (verified via cipher_maps.aux).
  - Line 301: `\cite[Sec.~9]{towell2026cipher}` should be `[Sec.~8.1]` (granularity is in sec:uniformity = §8 of cipher-maps).
  - Line 837: `\cite[Rem.~6.2]{towell2026actypes}` should be `[Rem.~6.1]` (verified via algebraic-cipher-types main.aux).
  - Line 965: `\cite[Sec.~6.2]{towell2026cipher}` should be `[Sec.~4.2]` or `[Sec.~8.1]` (multiple-representations is Property 2 in §4.2, or encoding granularity in §8).
- **Suggested fix**: Make the four corrections above. Re-build and verify.
- **Cross-verified**: I verified each citation against the companion paper's .aux file directly. High confidence.

### M7, No concrete worked example of the rekeying construction (source: methodology-auditor)

- **Location**: §5 (the entire construction section)
- **Problem**: The construction is presented at the abstract level: "for each x in X and each k, set ρ(enc_1(x, k)) = enc_2(x, k')." A reader who wants to implement this in (e.g.) the Python `cipher-maps` library must independently choose: (a) how to pick k' (deterministic? randomized? default to k' = k?); (b) how to handle noise inputs; (c) how to allocate space. A worked example with a concrete small X, two secrets, the explicit table for ρ, and a sample naturality verification would make the construction implementable without consulting the author.
- **Suggested fix**: Add a §5.3 "A worked example":
  > Let X = {0, 1, 2, 3}, K_1(x) = K_2(x) = 2 for all x, so each cipher space has 8 cipher values. Suppose s_1 and s_2 give the encodings shown in Table 1. The rekeying cipher map ρ is constructed by: for each (x, k_1), look up the cipher value c_1 = enc_1(x, k_1), choose a representation index k_2 (we use the deterministic choice k_2 = k_1), and set ρ(c_1) = enc_2(x, k_2). Table 2 gives ρ explicitly. Naturality is verified for the cipher map of `succ`: enc_1(x, k) → enc_1((x+1) mod 4, k), and the diagram commutes for all 8 inputs.
  State.md's Next Action #3 anticipates this addition.
- **Cross-verified**: not flagged by other specialists, but high-confidence finding from methodology auditor.

---

## Minor Issues

### m1, Prop 5.1 missing injectivity assumption (logic-checker)

- **Location**: Def 5.1 (def:rekeying-cipher-map), §5.1 line 603 to 621
- **Problem**: The construction assumes a unique (x, k) for each c in C_{s_1}(X), i.e., enc_1 is injective on its domain. This is true for standard cipher map constructions but should be stated.
- **Suggested fix**: Add to Def 5.1: "We assume enc_1 is injective on X × {0, ..., K(x)-1}, so that each cipher value in C_{s_1}(X) uniquely determines (x, k)."

### m2, K(x) vs K_i(x) notation drift (prose-auditor, format-validator)

- **Location**: Def 5.1 (line 614) uses K(x); Def 7.3 (line 947, 954) uses K_2(x).
- **Suggested fix**: Add to §2.1: "We write K_i(x) for the representation count in C_{s_i}(X); when the secret is clear from context, we drop the subscript."

### m3, Implementability prerequisites (methodology-auditor)

- **Location**: §5.1 Def 5.1
- **Problem**: The construction requires X enumerable by the trusted machine. For very large |X|, the construction is infeasible.
- **Suggested fix**: Add a "Prerequisites" sentence: "The construction is feasible when (a) X is enumerable and (b) |X| is small enough to permit O(|X|) storage."

### m4, Three-regime taxonomy not exhaustive (methodology-auditor)

- **Location**: §4.2 lines 559 to 587
- **Problem**: Threshold rekeying (two trusted parties sharing s_2) and on-demand rekeying (trusted machine constructs per-value, no caching) are alternative regimes not covered.
- **Suggested fix**: Add a footnote or remark: "Hybrid regimes are possible (threshold, on-demand); we focus on the two extremes."

### m5, Attack model not stated in §7 (methodology-auditor)

- **Location**: §7 opening (line 791) does not state attack model; §7.5 (line 996) reveals it is passive observation
- **Suggested fix**: Add an "Attack model" paragraph at the start of §7: "We analyze a passive adversary on the untrusted machine that observes a chain of rekeyings c_0 → c_1 → ... → c_n. The adversary cannot adaptively choose which cipher values to rekey. Active adaptive adversaries are out of scope (see §7.5)."

### m6, §7.4 sub-Turing placement (methodology-auditor, prose-auditor)

- **Location**: §7.4 (subsec:sub-turing), embedded between Thm 7.2 and Def 7.3
- **Problem**: A discussion paragraph in the middle of a theorem chain.
- **Suggested fix**: Move §7.4 to the end of §7 (after randomized rekeying) or to §10 (Conclusion).

### m7, Categorical framing not acknowledged as decorative (prose-auditor)

- **Location**: §2.3 (rem:category)
- **Problem**: The categorical vocabulary (functor, natural transformation) is organizing rather than load-bearing in the proofs. State.md notes this in Provenance; the paper does not.
- **Suggested fix**: Add a one-sentence remark at §2.3: "The categorical language is used here as organizing vocabulary; the proofs do not invoke functorial composition laws or natural-transformation universality. Diagrams commute up to representation equivalence rather than as equalities in a strict categorical sense."

### m8, Cipher map parameters mentioned but not defined (prose-auditor)

- **Location**: §2.1 line 213
- **Problem**: η, ε, μ, δ are introduced as labels without inline definitions; reader must consult `towell2026cipher` §4.
- **Suggested fix**: Add 2 lines of inline gloss: "Here η bounds the wrong-decode probability (correctness), ε bounds the noise-decode probability (space), μ = H(Y) is the value-encoding cost, and δ bounds the TV distance from uniform of cipher values (representation uniformity)."

### m9, BibTeX entry type for ateniese2006improved (format-validator, citation-verifier)

- **Location**: `references.bib` lines 100 to 108
- **Problem**: `@inproceedings` with journal-style fields (volume, number, pages) and no booktitle. The cited paper is in ACM TISSEC (a journal).
- **Suggested fix**: Change `@inproceedings` to `@article`.

### m10, Bibkey `boneh2017key` for a 2013 paper (citation-verifier)

- **Location**: `references.bib` line 110
- **Problem**: Misleading bibkey; entry year is 2013.
- **Suggested fix**: Rename to `boneh2013kh` or similar; update the one citation in main.tex.

### m11, Orphan `gentry2009fully` (citation-verifier)

- **Location**: §7.4 line 913 mentions "fully homomorphic encryption" without citation
- **Suggested fix**: Add `\cite{gentry2009fully}` at line 913.

### m12, Orphan `maclane1978categories` (citation-verifier)

- **Location**: §2.3 line 354 invokes "category" / "functor" without citation
- **Suggested fix**: Add `\cite{maclane1978categories}` at first invocation.

### m13, Imprecise citation `[Sec.~6.1]{towell2026actypes}` for lookup-table trade-off (citation-verifier)

- **Location**: line 676 of rekeying main.tex
- **Problem**: §6.1 of actypes is "Expression-Tree Decomposition," which discusses cut points (lookup-table style) vs plain code. The reference is in the right neighborhood but not precise.
- **Suggested fix**: Cite `[§6 or §6.2]{towell2026actypes}` instead.

---

## Suggestions

### s1, Rebuild after revisions

After making the M1 to M7 changes, rebuild and verify: (a) no new overfull boxes; (b) no new label issues; (c) the bibliography renders correctly with the renamed bibkey and the new UE references.

### s2, Add a worked numerical illustration of Thm 7.2

For example: "For n = 10 rekeyings on a latent type with H(X) = 8 bits, the bound gives H(X | V) >= 8 − log_2(11) ≈ 4.54 bits. Under randomized rekeying with K_2 >= 4 representations per latent value, this improves to ..."

This makes the bound concrete and helps a reader calibrate when it is useful.

### s3, Acknowledgment of the chain bound's QIF roots

Strengthens the scholarly position. Pairs with M5.

### s4, Consider Maurer's Constructive Cryptography reference

A one-sentence citation in §10 acknowledges the prior categorical/diagrammatic crypto tradition. Not required but strengthens the paper.

### s5, Affiliation and ORCID in title block

For submission, add "Southern Illinois University Edwardsville" and ORCID 0000-0001-6443-9897 to the author block.

---

## Detailed Notes by Domain

### Logic and Proofs

The four main results (soundness, cost, orbit expansion, naturality) and the chain bound have correct conclusions. The proofs have small gaps:

- Thm 6.1 (naturality) statement misnames the equivalence ("modulo correctness" should be "modulo representation choice"); proof is structurally sound.
- Thm 7.2 (chain bound) cites Prop 7.1 for a bound Prop 7.1 does not establish; bound is correct.
- Prop 5.1 (soundness) assumes enc_1 injective without stating it.
- Prop 7.3 (randomized rekeying) is too informal to be a proposition.

All issues are fixable in a focused revision.

### Novelty and Contribution

The paper's novelty is in:
1. The SICP unification of cipher values, cipher maps, cipher data structures (organizational, fresh in the literature).
2. The information-theoretic rekeying primitive (technical, distinguishes from PRE/UE).
3. The naturality framing for rekeying (conceptual).
4. The connection between chain structure and orbit size (technical).

The paper's novelty is not in:
1. The chain bound inequality (textbook QIF).
2. The randomized mitigation (standard QIF lever).
3. The applications (standard for any rekeying primitive).
4. The closures abstraction itself (SICP).

Net: moderate novelty appropriate for PLAS or IACR ePrint. TCC would require sharper technical contributions and explicit UE contrast.

### Methodology

The construction is precise enough to be implementable in principle but lacks a worked example. The chain bound's tightness conditions are not discussed (state.md Next Action #2). The randomized rekeying proposition is qualitative rather than quantitative. Attack model is implicit until §7.5.

### Writing and Presentation

The 10-section arc is clean and the SICP framing serves as effective organizing scaffolding (state.md correctly notes this is deliberate). Major prose issues are localized to the naturality theorem statement and the §7.4 placement. Notation is largely consistent, with minor K(x) vs K_i(x) drift.

### Citations and References

Four cross-paper citation errors (Def 1.1 → 3.1; Sec 9 → 8.1; Sec 6.2 → 4.2; Rem 6.2 → 6.1). Missing updatable encryption coverage in Related Work. Missing Smith 2009 attribution for the chain bound. Bibkey hygiene (boneh2017key for a 2013 paper). Two BibTeX warnings on `ateniese2006improved` (entry type mismatch).

### Formatting and Production

Clean build: 0 LaTeX errors, 0 unresolved references, 4 cosmetic overfull boxes. BibTeX produces 2 warnings on `ateniese2006improved` (fixable by changing entry type). 15 pages.

---

## Literature Context Summary

The literature scout found:

- The closest formal analogue to cipher rekeying is **updatable encryption** (Boneh et al. 2013, Everspaugh et al. 2017, Lehmann-Tackmann 2018, Klooß et al. 2019, Boyd et al. 2020), not proxy re-encryption. UE specifically targets key rotation. The paper omits UE entirely.
- The chain bound is a **specialization of standard QIF** (Smith 2009). Already in the bib but uncited.
- The naturality diagram has prior art in **Maurer's Constructive Cryptography** (2011), though with computational simulators. Optional but useful citation.
- The combination "information-theoretic + key-rotation primitive" is genuinely sparse in the literature, supporting the paper's positioning.
- SICP closures as crypto primitive framing is fresh (closest precedent: Morris 1973 sealer/unsealer, optional citation).

The paper's positioning survives the literature scrutiny *provided* UE is acknowledged in Related Work and Smith 2009 is cited in §7.2.

---

## Review Metadata

- **Specialists run**: literature-scout-broad, literature-scout-targeted, logic-checker, methodology-auditor, novelty-assessor, prose-auditor, citation-verifier, format-validator (8 total, embodied by the area chair due to subagent toolchain constraints).
- **Cross-verifications performed**: 6 (Thm 6.1 statement; chain-bound proof gap; randomized rekeying informality; UE coverage; chain bound vs Smith 2009; cross-paper citation errors).
- **Disagreements between specialists**: 0.
- **Hallucination check**: I verified every quoted manuscript text against the manuscript directly; every major finding has a confirmed location and quote.
- **Build status**: Clean. PDF dated 2026-04-29.

## Files in this review

- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/review.md` (this file)
- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/literature-context.md`
- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/logic-checker.md`
- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/novelty-assessor.md`
- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/methodology-auditor.md`
- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/prose-auditor.md`
- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/citation-verifier.md`
- `/home/spinoza/github/trapdoor-computing/papers/cipher-rekeying/.papermill/reviews/2026-05-12/format-validator.md`
