# Prose Auditor Report, Cipher Rekeying via Closures

**Date**: 2026-05-12
**Specialist**: prose-auditor
**Scope**: Writing quality, narrative arc, notation consistency, undefined symbols, abstract-body alignment, forward references.

**Reminder from area chair**: The SICP closure framing is a deliberate stylistic choice; do not flag it as informal. The rigor lives in §5 to §7; the SICP framing in §2 to §3 is decorative-on-purpose.

## Top-level assessment

The prose is clear, well-organized, and consistent in voice. The 10-section structure follows a natural arc:

1. Intro and motivation
2. Preliminaries (cipher map recap and closure definition)
3. Cipher closures developed
4. Rekeying functor defined
5. Concrete construction
6. Naturality
7. Information-theoretic cost
8. Applications
9. Related work
10. Conclusion

This is a textbook theoretical-paper structure. The transitions are smooth. The author's voice is appropriately formal and the writing is largely free of fluff.

The principal prose weakness is in the **boundary between conceptual framing and technical claim**. Specifically:

- §6 (Naturality) bridges from category-theoretic vocabulary to information-theoretic claim. The theorem statement uses "modulo correctness," which is imprecise (see logic-checker).
- §7.4 (Sub-Turing) is a discussion paragraph embedded inside §7's theorem chain.
- The abstract overpromises slightly on the chain bound (presents it as the headline; reviewer reads §7.2 and finds it loose for small n).

## Findings

### P1, Abstract overpromise on the chain bound (Abstract)

**Abstract text** (line 65 to 67):
> "We prove that rekeying commutes with arbitrary cipher operations (naturality), characterize the leakage of an n-step rekeying chain, and show how multiple representations recover confidentiality at the cost of representation multiplicity."

This is largely accurate. But "characterize the leakage" promises more than §7.2 delivers: the leakage is *upper-bounded* by `log_2(n+1)`, which is *not a characterization* (a characterization would imply the bound is tight, or that the leakage equals some specific quantity). The bound is acknowledged as loose for small n.

**Suggested fix**: Replace "characterize the leakage" with "bound the leakage" or "give a worst-case upper bound on the leakage."

**Severity**: Minor.
**Confidence**: High.

### P2, Naturality theorem statement is imprecise (§6.1)

**Theorem 6.1 text** (line 700 to 716, paraphrased):
> "The diagram commutes (modulo the correctness parameters of the cipher maps): for all c in C_{s_1}(X), f_2(ρ^X(c)) = ρ^Y(f_1(c))."

The parenthetical "(modulo the correctness parameters of the cipher maps)" is a prose hedge that should be a precise condition. The proof reveals that the actual equivalence is "up to representation choice in C_{s_2}(Y)," not "up to correctness." These are different parameters (K(x) vs η).

This is both a prose issue and a logic issue (see logic-checker M, Thm 6.1). The fix is a one-paragraph clarification.

**Severity**: Major (the headline theorem's statement is imprecise).
**Confidence**: High.

### P3, Forward references mostly clean

I checked forward references throughout:
- §1 references §10 for "PRE comparison": OK.
- §2 forward-references §6 for "naturality argument" (line 357): OK.
- §3 forward-references §5 for "the rekeying construction": OK.
- §5 forward-references §10 for "Regimes 1 and 3" (line 591): OK.
- §6 forward-references §6.2 for "composition": OK.

No broken forward references found.

### P4, Notation drift, K(x) vs K_2(x) (§5 to §7.3)

**Issue**: Def 5.1 uses `K(x)` without subscript (line 614). Def 7.3 introduces `K_2(x)` (line 947, 954). The reader has to infer that `K_2(x)` is the same as `K(x)` for C_{s_2}(X).

**Suggested fix**: In §2 prelim or §5 prelim, add: "We write `K_i(x)` for the number of representations of x in C_{s_i}(X). When the secret is clear from context, we drop the subscript."

**Severity**: Minor.
**Confidence**: High.

### P5, Category-theoretic vocabulary, load-bearing or decorative? (§2.3)

**§2.3 text** (lines 358 to 373):
> "For each secret s, let `Cipher_s` denote the category whose objects are cipher closures over s and whose morphisms are cipher maps (cipher operations) compatible with s. A morphism f-hat : C_s(X) → C_s(Y) is a cipher map for the latent function f : X → Y. The objects come equipped with operation interfaces; the morphisms preserve those interfaces in the sense that dec_s ∘ f-hat ∘ enc_s = f up to correctness η. The cipher-rekeying problem is naturally stated as a question about functors between Cipher_{s_1} and Cipher_{s_2} for distinct secrets s_1, s_2."

This sets up the category-theoretic framing. The framing is later used in:
- Def 4.1 (rekeying functor) where "functor" is used.
- Thm 6.1 (naturality) where "natural transformation" framing is used.

State.md correctly observes that "the category-theoretic language is standard mathematical machinery applied to an information-theoretic setting; it is not load-bearing in the proofs." This is accurate: the proofs do not invoke functorial composition laws, object identity, or any deep categorical machinery. They could be re-stated without "functor" or "natural transformation" and the technical content would be identical.

**Verdict**: The categorical framing is **decorative-as-organizing-principle**. This is fine if acknowledged. The paper does not currently acknowledge it.

**Suggested fix**: Add to §2.3:
> *Remark.* The categorical language (functor, naturality) is used here as organizing vocabulary, not as a formal categorical foundation. The proofs do not invoke functorial composition laws or natural-transformation universality; the diagrams commute up to representation equivalence rather than as equalities in a strict categorical sense.

This is a *small honesty* that strengthens the paper's scholarly position.

**Severity**: Minor.
**Confidence**: High.

### P6, "Why the dispatch pattern matters" (§3.2)

**Remark 3.2 text** (line 457 to 467):
> "The dispatch pattern is the implementation route by which a cipher data structure becomes a cipher map. This is what lets the cipher-closure abstraction land back on solid ground: every cipher closure is, ultimately, a cipher map, and the existing four properties of cipher maps apply uniformly to all cipher closures. The closure abstraction is conceptual scaffolding; the cipher map is the workhorse."

This is a *good* prose passage. It makes the relationship between closures (the conceptual organizing principle) and cipher maps (the technical object) explicit. State.md's instruction "Don't flag SICP framing as informal" is well-supported here: the closure framing is acknowledged as scaffolding, not as a separate technical foundation.

**Verdict**: No issue. This is exactly the right framing.

### P7, "What this is not" sidebar (§1, line 175 to 185)

**§1 text** (paraphrased):
> "This paper does not develop a public-key proxy re-encryption scheme. The rekeying construction here requires the trusted machine to know both secrets at the moment of construction: it is not a third-party operation."

This is a *good* paragraph. It pre-empts the obvious reviewer question ("isn't this just PRE?") and stakes out the paper's territory.

**Verdict**: No issue. Keep as is.

### P8, "What this is not" missing for UE

If §1 has a "What this is not" sidebar for PRE, the paper should have a similar one (perhaps in §10 Related Work) for updatable encryption (UE). UE is the closest formal analogue; not addressing it gives an incomplete picture.

State.md does not mention UE. The author may not be aware of how directly the UE literature competes for the same conceptual space. This is a literature gap (see citation-verifier and novelty-assessor).

**Suggested fix**: Add a paragraph to §10 (Related Work) titled "Updatable encryption" between the "Proxy re-encryption" paragraph and the "Functional encryption" paragraph:

> *Updatable encryption.* The updatable-encryption (UE) line (Boneh et al. 2013, Everspaugh et al. 2017, Lehmann-Tackmann 2018, Klooß et al. 2019) treats key rotation as a primitive in its own right. UE schemes provide indistinguishability under chosen-key-update attacks (IND-UPD) and analyze multi-epoch rotation chains. Like PRE, UE is computational rather than information-theoretic, and uses algebraic key structure rather than table-based cipher maps. Cipher rekeying complements UE by providing the analogous functionality with information-theoretic guarantees and table-based composition, at the cost of O(|X|) space per rekeying.

**Severity**: Major.
**Confidence**: High.

### P9, Sub-Turing framing placement (§7.4)

The Sub-Turing discussion (§7.4, "Sub-Turing computation as a security feature") is a *prose detour* in the middle of a theorem-heavy section. Lines 873 to 934 are essentially a discussion paragraph between Thm 7.2 (the chain bound) and §7.5 (Mitigation: randomized rekeying).

This placement is awkward. The reader follows a theorem chain (Prop 7.1 → Thm 7.2), then encounters a long discussion paragraph, then resumes with Def 7.3 (randomized rekeying). The flow would improve if §7.4 were moved to:
- The end of §7 (after the randomized rekeying mitigation), as a "Reflections on §7" subsection.
- §10 (Conclusion), as a framing paragraph.
- A new §8 "Discussion" inserted between §7 and current §8 (Applications).

**Suggested fix**: Move §7.4 to the end of §7, after §7.5, as a "Sub-Turing computation as a feature" framing. Or move to the Conclusion.

**Severity**: Minor (structural / placement, not content).
**Confidence**: High.

### P10, "Cross-cipher-space correlation" (§7.1 Rem 7.2, lines 825 to 838)

**Rem 7.2 text**:
> "What rekeying specifically leaks is the cross-cipher-space correlation: an adversary observing many pairs (c_i, ρ(c_i)) can build the joint distribution over (C_{s_1}, C_{s_2}) pairs. This distribution converges, in the limit of many samples, to a mixture of the joint (enc_1(x, ·), enc_2(x, ·)) for x ~ D. The adversary does not learn x directly, but they do learn the paired structure of the two cipher spaces."

This is *clear and correct* prose. The remark articulates the leakage shape in operational terms.

The cross-reference to algebraic-cipher-types Rem 6.2 has the wrong number (should be Rem 6.1; see citation-verifier).

**Severity**: Minor (citation accuracy).
**Confidence**: High.

### P11, The acknowledgments (§* line 1206 to 1216)

**§* text**:
> "The cipher-rekeying construction originates in a comment block in a 2019 to 2022 C++ notebook by the author, now archived at trapdoor-computing/.archive/algebraic_cipher_types-legacy/, file cipher_value_older.hpp, lines 40 to 67. The notebook itself is not publishable; this paper extracts and formalizes the rekeying idea in the language of the now-mature cipher-map framework and the algebraic cipher types extension."

This is *good* provenance. The author is honest about the idea's origin (a comment block from years ago) and the paper's role (formalization rather than invention). This kind of honesty is rare and valuable.

**Verdict**: Keep as is.

### P12, Lists in the abstract

The contributions paragraph (§1, lines 127 to 173) uses a numbered enumerate, which is fine. Each item has both a section pointer (`\Cref{sec:closures}`) and a few sentences of summary. This is clear.

### P13, Title

"Cipher Rekeying via Closures" is concise and informative. The "via" foreshadows the SICP closure framing. Good title.

## Notation table for forward reference

The paper uses:

| Symbol | First defined | Meaning |
|---|---|---|
| C(X), C_s(X) | §2.1 (after Def 2.1) | Cipher space of X under secret s |
| K(x), K_2(x) | §2.1 (implicit from Def 2.1); §7.3 explicit | Representation count |
| η, ε, μ, δ | §2.1 (mentioned, not defined) | Cipher map parameters |
| κ_s | Def 2.2 | A cipher closure |
| O, R | Def 2.2 | Operation set, result type union |
| f-hat | Def 2.1 | A cipher map |
| ρ, ρ̂ | Def 4.1, Def 5.1 | Rekeying functor, rekeying cipher map |
| r̃ | Def 7.3 | Randomized rekeying functor |
| F | Prop 7.1 | Set of cipher maps available to adversary |
| V_F | Thm 7.2 | Adversary's view |
| orbit_F | §7.1 (implicit from actypes citations) | Orbit closure |

**Issue**: The four parameters (η, ε, μ, δ) are *mentioned* in §2.1 line 213 but not *defined* in the paper. The reader has to consult `towell2026cipher` §4. This is acceptable for a paper with companion references but might confuse a first-time reader.

**Suggested fix**: Add a brief note in §2.1:
> "Here η bounds the probability of a wrong decode (correctness), ε bounds the probability that a random bit string decodes to a valid value (noise), μ = H(Y) is the value-encoding cost, and δ bounds the TV distance from uniform of the cipher value distribution (representation uniformity)."

This adds 2 lines and saves the reader a trip to the companion paper.

**Severity**: Minor.
**Confidence**: High.

## Narrative arc check

The paper's arc:

1. **Hook** (§1): SICP closure pattern in plaintext + cipher-rekeying problem.
2. **Setup** (§2): cipher map recap, cipher closure definition, category sketch.
3. **Develop** (§3, §4): cipher closures detailed, rekeying functor defined.
4. **Climax** (§5, §6): concrete construction, naturality theorem.
5. **Consequence** (§7): cost analysis.
6. **Application** (§8): why this matters.
7. **Position** (§9): related work.
8. **Close** (§10): conclusion.

This is a clean arc. The reader is guided from "what's missing" (§1) to "here's the missing piece" (§5) to "and here's how to use it" (§7, §8). Good.

The §7.4 (Sub-Turing) detour breaks this arc slightly; moving it to the Conclusion would smooth the flow.

## Summary by severity

- **Critical**: None.
- **Major**: 2 (P2 naturality theorem statement imprecise; P8 missing UE coverage).
- **Minor**: 7 (P1 abstract slight overpromise; P4 K(x) notation; P5 category framing acknowledgment; P9 §7.4 placement; P10 citation accuracy; P13 parameter definitions; one citation-accuracy issue from P10).
- **Suggestions**: Consider repositioning §7.4 to Conclusion for narrative flow.

## Coordination with other specialists

- **Logic-checker**: P2 (naturality statement) matches logic-checker's Thm 6.1 finding. Both flag the "modulo correctness" hedge as imprecise.
- **Methodology-auditor**: P9 (§7.4 placement) matches methodology M7. Both suggest moving the sub-Turing framing.
- **Novelty-assessor**: P5 (categorical framing acknowledgment) and P8 (missing UE) match novelty N2 and N4. The findings reinforce each other.
- **Citation-verifier**: P10 (Rem 6.2 → 6.1 citation error) confirmed independently by citation-verifier.
