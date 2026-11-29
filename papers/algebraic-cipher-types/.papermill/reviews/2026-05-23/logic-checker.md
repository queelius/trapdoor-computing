# Logic Checker Report

**Date**: 2026-05-23
**Reviewer role**: Verify proof correctness, logical chain integrity, claim support.

## Summary

The paper's proof scaffolding is mostly clean. Prior rounds verified the typed-chain recurrence (Prop 5.5) and the sum-type impossibility argument (Thm 4.2). One previously unflagged issue surfaces on close re-reading: the proof of Theorem 5.3 (the central confidentiality bound) has a soundness gap in how the random variable structure is set up. The bound is likely correct under a charitable reading, but the proof as written conflates two different things.

## Findings

### MAJ-1 (NEW). Theorem 5.3 proof conflates the orbit-as-set with the view-as-random-variable.

- **Location**: §5.3, lines 848-867.
- **Quoted text** (proof of Thm 5.3, lines 858-867):
  > The view $\mathcal{V}_F(c)$ takes at most $|\orbitF(c)|$ distinct values as $X$ ranges over its distribution, since the orbit is a finite set of bit strings computable from $c$. Therefore $I(X; \mathcal{V}_F(c)) \leq H(\mathcal{V}_F(c)) \leq \log_2 |\orbitF(c)|$, and $H(X \mid \mathcal{V}_F(c)) = H(X) - I(X; \mathcal{V}_F(c))$.
- **Problem**: The setup (lines 841-846) defines $\mathcal{V}_F(c) = \orbitF(c)$, that is, the view IS the orbit (a set of cipher values). The proof then claims "the view takes at most $|\orbitF(c)|$ distinct values as $X$ ranges". This conflates two distinct quantities:
  1. The number of *elements* in a single orbit (which is $|\orbitF(c)|$).
  2. The number of *distinct orbits* that the random variable $\mathcal{V}_F(c)$ can produce as $X$ ranges (which is bounded by the number of distinct initial cipher values $c$, not by orbit cardinality).
  
  The bound $H(\mathcal{V}_F(c)) \leq \log_2 |\orbitF(c)|$ requires that the random variable $\mathcal{V}_F(c)$ has at most $|\orbitF(c)|$ possible realizations. But its realizations are sets (or tuples) of cipher values, not single cipher values. The natural bound on the number of distinct realizations is the number of distinct starting cipher values $c$ (at most $|X| \cdot K$ if there are $K$ representations per latent value).
  
  Under a different and arguably more natural setup where the adversary's view is "one randomly-selected cipher value from the orbit", the bound $H(\mathcal{V}) \leq \log_2 |\orbitF(c)|$ would hold directly. But that is not the view defined at line 843.

- **Suggestion**: Either (a) redefine $\mathcal{V}_F(c)$ as the (canonicalized representative, hash signature, or enumeration index) of the orbit, which is a single-symbol random variable taking values in a set of cardinality at most $|\orbitF(c)|$; or (b) reframe the bound as: the orbit provides at most $|\orbitF(c)|$ candidate cipher values to distinguish, hence at most $\log_2 |\orbitF(c)|$ bits of distinguishing information about the latent value. The corollary's "each element of $S_F(c)$ is distinguished from the others by at least one observable feature of the view" gestures toward this but needs to be made precise.
  
  The set-form bound (Corollary 5.4, $|S_F(c)| \leq |\orbitF(c)|$) admits a clean proof: an adversary's ambiguity set $S_F(c)$ is bounded by how many distinct cipher values the adversary holds, which is $|\orbitF(c)|$. This is the right intuition; the entropy form should be derived as a direct consequence (since for any deterministic deduction $S_F(c) \to X$, $H(X | \mathcal{V}_F(c)) \geq H(X) - \log_2 |S_F(c)| \geq H(X) - \log_2 |\orbitF(c)|$).

- **Severity**: Major. The bound is likely correct under a careful re-derivation, but the proof as written does not establish it. Since Theorem 5.3 is one of the paper's headline results (listed as contribution 2 in §1, and the entropy form is featured in the abstract), a clean proof matters.

- **Cross-verified**: This was not flagged by any of the five prior review rounds. I read the proof multiple times and consulted Smith 2009 QIF framing; the issue is real but subtle. A second pair of eyes would help here.

### MIN-1 (CARRY-FORWARD). Conclusion's "10^4" understates Table 2's 12,160.

- **Location**: Conclusion, line 1666.
- **Quoted text**: "and by $10^4 \times$ at $k = 5$"
- **Problem**: Table 2 (line 1469) reports the ratio as 12,160. The conclusion rounds down to $10^4$ (a factor of 1.216 underestimate). The 2026-04-30 review flagged this and recommended either "$1.2 \times 10^4$" or "over 12,000-fold". The fix did not land.
- **Suggestion**: Replace "$10^4 \times$" with "over $10^4 \times$" or "$1.2 \times 10^4$" or "12,000-fold".
- **Severity**: Minor.
- **Cross-verified**: Yes, against Table 2 line 1469 (12,160) and conclusion line 1666 (10^4).

### Confirmed sound (from re-verification)

- **Theorem 4.2 (sum-type impossibility)**: Proof is correct. The three-part structure (joint achieves hiding but blocks matching; component-wise permits matching but leaks tag; no intermediate achieves both) is logically tight. The impossibility is best read as: perfect untrusted pattern matching (gamma = 0) and small tag-hiding advantage (delta' << 1/2) cannot coexist at any encoding for a balanced distribution.

- **Proposition 5.5 (typed-chain orbit bound)**: Proof is correct. The partition-by-level argument is clean. The recurrence $N_{i+1} = N_i^{a_i}$ correctly counts ordered tuples with repetition. The two special cases (m=1 gives 1+k, a_i=1 gives m(k+1)) check out.

- **Proposition 4.1 (product trade-off)**: Proof is correct. The asymptotic estimation argument for part 2 is standard.

- **Proposition 4.4 (cipher exponential identity)**: The proof is essentially a definitional unpacking ("a cipher map is a well-formed element of the cipher exponential type, and vice versa"). Reads more like a definition than a theorem; the labeling as a "Proposition" with a proof is slightly grandiose but not incorrect.

- **Proposition 4.5 (exponential trade-off)**: Proof is correct.

- **Theorem 5.2 (monotonicity)**: Trivial induction; correct.

- **Corollary 5.4 (set-form bound)**: Proof is sloppy in the same way as Thm 5.3 (line 882-883: "each element of $S_F(c)$ is distinguished from the others by at least one observable feature of the view"). This is hand-wave but the conclusion is right; the proof can be tightened by appealing to the fact that the adversary's deduction function from view to latent must be injective on $S_F(c)$, hence $|S_F(c)| \leq |\text{range}(\mathcal{V}_F(c))| \leq |\orbitF(c)|$ (the last bound itself requires the same fix as Thm 5.3).

- **Table 2 numerics**: Re-verified. Theoretical FPRs match $p_T^k$ and $1 - (1-p_T)^k$ exactly. Ratios 1.01 / 2.96 / 35.2 / 256 / 12,160 (AND) and 0.90 / 0.94 / 1.02 / 0.93 / 0.93 (OR) all reproduce from the displayed precision.

## Confidence

Medium-high. The Theorem 5.3 issue is real but subtle and admits a clean fix. I would mark this Major rather than Critical because the bound is correct under a slightly different (and more natural) reading of $\mathcal{V}_F(c)$.
