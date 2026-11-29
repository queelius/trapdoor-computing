# Novelty Assessor Report

**Date**: 2026-05-23
**Reviewer role**: Contribution clarity, differentiation, significance.

## Summary

The paper's contribution structure is clean. Four contributions are stated in §1 and trace consistently through the paper, abstract, and conclusion. The 2026-05-04 thesis refinement (per state.md) restored the algebraic framing promised by the title, which had been muted in earlier rounds when the sum-type impossibility had been elevated to the headline.

The paper's distinctive value is in the *framing* (cipher types as an algebra with constructor-by-constructor confidentiality cost), not in any single technical surprise. Each constructor-specific result is moderately deep but not individually shocking. The headline impossibility (Theorem 4.2) is essentially the implicit-flow problem (Sabelfeld-Myers 2003) restated for cipher sum types; the paper acknowledges this. The orbit closure formulation is a reasonable application of QIF (Smith 2009) to a restricted operation set; the paper acknowledges this. The empirical AND-chain FPR divergence is the most concrete new finding.

## Findings

### Strengths

1. **Clean four-contribution structure**, all traceable through abstract, intro, body, and conclusion. The 2026-05-04 refinement that elevated the algebraic framing is a genuine improvement.

2. **The empirical Table 2 finding is a real contribution**. The structural explanation (deterministic cipher map composed with itself breaks Bernoulli independence, hence FPR overshoots p_T^k for AND chains while OR stays close) is novel within the cipher Boolean context and is independently quotable.

3. **The "cipher exponential is the cipher map abstraction" identity (Prop 4.4)** is a clean conceptual move that closes the type algebra back on the trapdoor framework. While categorical semantics of crypto has been studied (Mitchell 1996 and successors), this specific identity in the cipher-maps setting reads as genuinely new.

4. **The typed-composition discipline (Prop 5.5)** is a satisfying constructive corollary to the orbit-closure bound: the *type system* of cipher spaces controls the orbit growth at construction time, with no runtime cost.

### Concerns

#### MAJ-2 (NEW). Headline impossibility leans heavily on a known implicit-flow result.

- **Location**: §4.3, lines 459-549.
- **Problem**: The paper acknowledges in §2 (Related Work, line 158-163) that the sum-type impossibility is "closely related to the implicit flow problem in language-based information security". The current §2 framing positions the paper's contribution as "formalizes this for cipher values" and "quantifies it at the representation level". This is true but the differentiation from Sabelfeld-Myers 2003 et seq. could be tighter. As written, the sum-type impossibility risks being read as a restatement of implicit flow with new terminology. The novelty is the precise information-theoretic statement and the encoding-spectrum analysis (joint vs. component-wise), not the implicit-flow observation per se.
- **Suggestion**: In §2 and §4.3 lead-in, sharpen the differentiation. Two angles:
  (a) Implicit flow type systems prevent the leak at compile time by rejecting programs; the cipher-types impossibility quantifies the leak at the encoding level, applying to programs that the IFC system would reject and also to those it would accept.
  (b) The cipher-types result is constructive: it identifies WHICH encoding choices recover untrusted matching at WHAT cost (component-wise wins matching, loses tag), giving a designer-level trade-off curve. IFC type systems give a yes/no decision, not a continuous knob.
- **Severity**: Major-revision worthy as a framing fix, not a content fix. The result is correct and useful; the contribution language just needs to defend against "this is implicit flow rebranded".

#### MIN-1 (NEW). Cipher-exponential identity reads as definitional rather than as a theorem.

- **Location**: §4.4, Prop 4.4 (lines 598-618).
- **Problem**: The "proof" of Prop 4.4 (lines 608-618) is an unpacking of definitions: "A cipher map for f is by construction a total function on bit strings that, when restricted to valid encodings of A, produces approximate encodings of B-values; conversely, any such total function is a cipher map for what it computes." This is essentially a definitional identity, not a derived result. Labeling it as a Proposition with a Proof slightly oversells.
- **Suggestion**: Either downgrade to a Remark or a Definition-by-correspondence ("Definition 4.4: The cipher exponential C(A -> B) is the set of well-formed cipher maps for functions A -> B"). The identity is conceptually important and worth highlighting; the framing as a Theorem-style result with a proof block is the issue.
- **Severity**: Minor (presentation only).

#### MIN-2 (NEW). The "construction-independent" claim for the orbit bound could be sharpened.

- **Location**: §1 contributions, line 122-124, and Thm 5.3 lead-in.
- **Quoted text**: "an entropy-form confidentiality bound H(X | V) >= H(X) - log_2 |orbit| that is independent of the underlying cipher-map construction".
- **Problem**: The bound is parameterized by the orbit, which depends on the operation set F, which depends on the cipher-map construction (which operations are realizable, what their orbits look like). Calling the bound "construction-independent" is technically right (the inequality holds for any F) but misleading (the bound's tightness depends entirely on the construction's orbit size).
- **Suggestion**: Tighten to "a construction-independent inequality whose tightness is determined by the construction's orbit size" or similar.
- **Severity**: Minor.

## Comparative positioning

The paper sits in a triangulated position between:
- Foundational cipher maps work (towell2026cipher, self-cited)
- Quantitative information flow (Smith 2009, cited)
- Searchable encryption with leakage profiles (Curtmola, Cash, Grubbs, all cited)

It does not cite cryptographic type systems work (Vaughan-Zdancewic 2007; Fournet-Rezk 2008; Mitchell-Mitchell-Scedrov 1998) and does not cite mixed-mode secure computation compilers (ABY, Obliv-C, MOTION). For a PLAS audience these are expected neighbors. For an IACR ePrint posting this is acceptable but suboptimal.

## Recommendation

Strong publish, with minor framing tightening to differentiate from implicit-flow type systems and to soften the "construction-independent" rhetoric.
