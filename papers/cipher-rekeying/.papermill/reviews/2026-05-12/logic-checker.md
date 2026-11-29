# Logic Checker Report, Cipher Rekeying via Closures

**Date**: 2026-05-12
**Specialist**: logic-checker
**Scope**: Soundness of definitions, validity of proofs, assumptions stated up front vs smuggled in.

## Headline findings

| Result | Status | Severity if flawed |
|---|---|---|
| Prop 5.1 (soundness of rekeying cipher map) | Sound, with one implicit assumption | Minor |
| Prop 5.2 (cost) | Sound | None |
| Prop 7.1 (orbit expansion) | Sound but weaker than needed for Thm 7.2 | Minor |
| Thm 6.1 (naturality) | Statement is loose; proof structure is sound modulo a clarification | Major |
| Thm 7.2 (chain bound) | Sound; proof relies on a specific orbit shape not made explicit | Major |
| Prop 7.3 (randomized rekeying) | Informal; "smaller residual" is not quantified | Major |
| Prop 6.2 (composition of rekeyings) | Sound up to representation equivalence | Minor |

## Detailed analysis

### Prop 5.1, soundness of rekeying cipher map (§5.1, lines 623 to 640)

**Statement**: For c in C_{s_1}(X), dec_1(c) = dec_2(ρ(c)).

**Proof**: Let c = enc_1(x, k). Then ρ(c) = enc_2(x, k') by construction, and dec_2(enc_2(x, k')) = x = dec_1(c).

**Verdict**: Correct.

**Implicit assumption not stated**: The construction in Def 5.1 (def:rekeying-cipher-map) presumes that for every c in C_{s_1}(X), there is a unique x and a unique k such that c = enc_1(x, k). This is injectivity of enc_1 on the cipher space. The cipher map formalism does require enc_1 to be a function (so a given (x, k) maps to one c), but the construction also needs the inverse direction. For "batch" constructions (HashSet, entropy map) where K(x) >= 1 and representations are distinct, this holds; the paper should state it.

**Suggested fix**: Add to Def 5.1 the assumption "enc_1 is injective on X × {0, ..., K(x)-1} for each x," or equivalently "the cipher space C_{s_1}(X) is the disjoint union of {enc_1(x, k) : k in 0..K(x)-1} over x in X."

**Severity**: Minor.
**Confidence**: High.

### Prop 5.2, cost (§5.2, lines 651 to 667)

**Statement**: ρ has space O(|X|) entries; per-rekeying time O(1).

**Proof**: Direct count.

**Verdict**: Correct. The space is more precisely O(sum_x K_1(x)) (one entry per source representation), which is upper-bounded by O(|X| * max_x K_1(x)), but for fixed K this is O(|X|). The paper's "possibly multiplied by representation count K(x)" parenthetical (line 663) captures this.

**Severity**: None.
**Confidence**: High.

### Prop 7.1, rekeying as orbit expansion (§7.1, lines 804 to 823)

**Statement**: For F including ρ and c in C_{s_1}(X), orbit_F(c) includes c, ρ(c), and further images.

**Proof**: By definition of orbit closure.

**Verdict**: Correct but weak. The proposition does not establish a *bound* on the orbit size; it merely says ρ(c) is in the orbit. The Thm 7.2 proof then asserts "By Prop 7.1, the orbit has size at most n+1," which is *not* what Prop 7.1 says.

**Suggested fix**: Strengthen Prop 7.1 to: "If F = {ρ_1, ..., ρ_n} with ρ_i : C_{s_{i-1}} -> C_{s_i} (and no other operations), then orbit_F(c_0) = {c_0, c_1, ..., c_n} where c_i = ρ_i(c_{i-1}), so |orbit_F(c_0)| <= n+1." The current Prop 7.1 is an *expansion* statement; Thm 7.2 needs a *bound* statement.

Alternatively, this is exactly the special case "single-value start, m = 1" of Prop 5.5 (typed composition chains) in `towell2026actypes`, where the bound 1 + k = n + 1 follows directly. The paper would be cleaner if it stated the chain bound as a corollary of the actypes typed-chain proposition, as state.md's Next Action #4 anticipates.

**Severity**: Minor (the bound is true; the chain of reasoning has a small gap).
**Confidence**: High.

### Thm 6.1, naturality (§6.1, lines 700 to 745), HEADLINE THEOREM

**Statement** (paraphrased): For latent f : X -> Y with cipher maps f_1 (under s_1), f_2 (under s_2), and rekeying functors ρ^X_{1→2}, ρ^Y_{1→2}, the diagram

```
            f_1
C_{s_1}(X) -----> C_{s_1}(Y)
    |                |
ρ^X |                | ρ^Y
    v                v
C_{s_2}(X) -----> C_{s_2}(Y)
            f_2
```

commutes "modulo the correctness parameters of the cipher maps."

**Proof structure**: 
1. Top-right path: f_1 sends c (with dec_1(c) = x) to f_1(c) (with dec_1(f_1(c)) = f(x), by correctness of f_1). Then ρ^Y sends f_1(c) to some c' with dec_2(c') = f(x).
2. Bottom-left path: ρ^X sends c to some c'' with dec_2(c'') = x. Then f_2 sends c'' to f_2(c''), with dec_2(f_2(c'')) = f(x).
3. "Both c' and c'' are cipher values in C_{s_2}(Y) that decode to f(x). Up to representation choice, c' = c''."

**Verdict**: The proof's mathematical content is correct *if* "the diagram commutes" is understood as "the two paths agree up to representation equivalence in C_{s_2}(Y)."

**Issues**:

1. **The statement misnames the equivalence.** The theorem says "modulo the correctness parameters of the cipher maps," but the proof's actual quotient is by representation choice (multiple cipher values may encode the same latent value). Correctness (η) and representation multiplicity (K(x)) are different parameters. With η = 0 and K(x) > 1, the diagram does not commute as *equality* but it does commute up to representation choice. The theorem statement should say "up to representation choice" or "up to the equivalence relation c ~ c' iff dec(c) = dec(c')," not "modulo correctness."

2. **The η > 0 case is not handled cleanly.** When the cipher maps have nonzero correctness parameters η_1 (for f_1), η_2 (for f_2), and η_r (for the rekeying maps), the two paths can disagree because one or more of the cipher maps may produce a wrong answer on a specific input. The diagram then "commutes with probability >= (1 - η_1)(1 - η_r) and >= (1 - η_r)(1 - η_2)," not as deterministic equality. The theorem should state this probability bound explicitly. The current "(modulo the correctness parameters)" phrase gestures at this but does not formalize it.

3. **Implicit assumption that ρ^X and ρ^Y agree on f(x).** The rekeying functors for X and Y are constructed *independently* by the trusted machine. The proof assumes ρ^Y, applied to f_1(c) which encodes f(x) under s_1, yields a cipher value encoding f(x) under s_2. This requires ρ^Y to be sound, which Prop 5.1 gives. But the proof also implicitly assumes that ρ^X(c) encodes x under s_2, and that f_2 applied to that encoding gives a cipher value encoding f(x). Both are correct by soundness. The proof is sound but the chain of "by soundness" steps could be made explicit.

**Suggested fixes**:

- Restate the theorem as: "The diagram commutes up to representation equivalence: dec_2(f_2(ρ^X(c))) = dec_2(ρ^Y(f_1(c))) = f(x) for all c in C_{s_1}(X) with η = 0, and with probability at least (1 - η_total) in the general case."
- Make the equivalence relation explicit: write c' ~ c'' iff dec_2(c') = dec_2(c'').
- Either prove deterministic commutativity for η = 0 (cleanest) and remark that η > 0 introduces a probabilistic relaxation, or state the probabilistic version directly.

**Severity**: Major. The theorem is the headline result. The proof structure is sound, but the statement is imprecise and a careful reader will object. The fix is small (one paragraph of rewording) but important.
**Confidence**: High.

### Thm 7.2, chain bound (§7.2, lines 842 to 862), HEADLINE BOUND

**Statement**: For an n-step rekeying chain c_0, c_1, ..., c_n with F = {ρ_1, ..., ρ_n} and V_F = {c_0, ..., c_n}, H(X | V_F) >= H(X) - log_2(n+1).

**Proof**: By Prop 7.1, |orbit_F(c_0)| <= n+1. Apply actypes Thm 5.3 (entropy-form orbit-closure bound): H(X | V_F) >= H(X) - log_2 |orbit_F(c_0)| >= H(X) - log_2(n+1).

**Verdict**: The bound is correct. The proof's chain of reasoning has gaps:

1. **The orbit-size bound is not in Prop 7.1.** Prop 7.1 only says the orbit includes ρ(c); it does not bound the orbit. As noted above, the |orbit| <= n+1 bound is a special case of actypes Prop 5.5 (typed chain bound) with m = 1, k = n, a_i = 1.

2. **The "chain shape" assumption is implicit.** Thm 7.2 implicitly assumes that ρ_i is *only* applicable to c_{i-1}, not to c_j for j != i-1. This is because each ρ_i is a cipher map from C_{s_{i-1}}(X) to C_{s_i}(X), and the cipher spaces are disjoint (or assumed to be). The proof does not state this, but it is essential: if the adversary could apply ρ_i to arbitrary c_j, the orbit could be much larger.

3. **The "adversary's view = orbit" identification needs justification.** V_F is defined as {c_0, ..., c_n}, but actypes Thm 5.3 uses V_F(c) = orbit_F(c). The identification is only exact when the orbit is *contained in* the chain. The paper's chain construction makes this true, but should be stated.

4. **Looseness for small n is acknowledged.** State.md notes this and the paper itself says "loose for small n" at line 864. The proof structure is sound regardless of looseness.

**Suggested fix**: Restructure the proof as follows:

> *Proof.* Each ρ_i : C_{s_{i-1}}(X) → C_{s_i}(X) is a cipher map between disjoint cipher spaces. Starting from c_0 in C_{s_0}(X), the only sequence of operations from F that produces new cipher values is ρ_1, then ρ_2 ∘ ρ_1, etc. Hence orbit_F(c_0) = {c_0, ρ_1(c_0), ρ_2(ρ_1(c_0)), ..., ρ_n(...(ρ_1(c_0)))} = {c_0, c_1, ..., c_n}. This is a special case of the typed composition chain bound (`towell2026actypes` Prop 5.5) with single-value start (m = 1, k = n, all a_i = 1), giving |orbit_F(c_0)| <= n+1. Applying the entropy-form orbit-closure bound (`towell2026actypes` Thm 5.3) yields the result.

This explicitly connects to the typed-chain framework (closing state.md's Next Action #4) and removes the gap in Prop 7.1.

**Severity**: Major. The bound is correct, but the proof's chain of reasoning is incomplete. A careful reader will follow the citation to Prop 7.1 and find it does not say what the proof claims.
**Confidence**: High.

### Prop 7.3, randomized rekeying reduces correlation (§7.3, lines 952 to 969)

**Statement**: A randomized rekeying smears the joint distribution over K_2(x) outputs per latent value, "reducing the information per pair from log_2 K_2(x) bits to a smaller residual."

**Proof**: "Direct from the multiple-representations machinery of `towell2026cipher` Sec 6.2. Sampling uniformly over K_2(x) outputs per input makes the conditional distribution of ρ(c) given c uniform on the representations of dec(c), which is the maximum-entropy choice."

**Verdict**: The intuition is correct (randomization smears the joint distribution and reduces per-pair leakage), but the proposition is *qualitative*, not a theorem with a clean inequality:

1. "Smaller residual" is not quantified. What is the residual? Is it `log_2(K_2(x)) - log_2(K_2(x))` = 0 in the limit? Is it the entropy of the uniform distribution over K_2(x) values? The proposition does not say.

2. The cited section `Sec 6.2` of `towell2026cipher` is "Acceptance Predicates," not multiple representations. Multiple representations is in §4.2 (Property 2 in cipher-maps) or §7 / §8 in cipher-maps (Representation Uniformity and Encoding Granularity). The citation is wrong (see citation-verifier).

3. The framing "K_2(x) bits to a smaller residual" is dimensionally suspicious: log_2(K_2(x)) is not what's per-pair leaked under deterministic rekeying. Under deterministic rekeying, what leaks per pair is the *identity* of the latent value (via the orbit-closure bound), at most log_2 |orbit| per pair, which scales with chain depth, not with K_2(x). The relationship between K_2(x) and per-pair leakage is more subtle than the proposition states.

**Suggested fix**: Either (a) demote Prop 7.3 to a Remark explaining the qualitative effect and pointing forward to a future quantitative result, or (b) state and prove a clean inequality. A candidate:

> *Proposition (revised)*: Let ρ̃ be a randomized rekeying functor with target-side representation count K_2(x). Conditioned on a chain length n, the expected orbit-closure entropy under ρ̃ is at least H(X) - log_2(n+1) + log_2(min_x K_2(x)).

This is conjecture-grade. The proof would need to establish that randomization fragments the orbit into K_2(x) sub-orbits.

**Severity**: Major. The proposition as stated is too informal to be a proposition, and the citation is wrong.
**Confidence**: High for the looseness; medium for the corrected statement (I have not verified the conjecture).

### Prop 6.2, composition of rekeyings (§6.2, lines 768 to 787)

**Statement**: ρ_{s_1→s_3} = ρ_{s_2→s_3} ∘ ρ_{s_1→s_2} "in the sense that decoding under s_3 agrees."

**Proof**: By soundness applied repeatedly.

**Verdict**: Sound, but the statement is slightly muddled. "ρ_{s_1→s_3} = ρ_{s_2→s_3} ∘ ρ_{s_1→s_2}" is *not* true as equality of cipher maps, only as equality up to representation choice. The proof correctly notes "they agree up to representation choice." The same equivalence-vs-equality issue as Thm 6.1.

**Suggested fix**: Same as Thm 6.1: replace "=" with "~" (or "agree up to representation choice") in the statement, and define the equivalence relation explicitly.

**Severity**: Minor.
**Confidence**: High.

### Def 5.1 (rekeying cipher map, lines 603 to 621)

The definition has a free choice "for some choice of representation index k' in C_{s_2}(X)." The choice is left to the constructor. This is fine, but two issues are not discussed:

1. **The choice of k' affects the joint distribution observed by the adversary.** If k' is deterministic in x (e.g., always k' = 0), the cross-cipher-space correlation is maximally tight: each x in X corresponds to exactly one (c_1, c_2) pair. If k' is random (per Def 7.3), the correlation is smeared. The paper introduces randomization in §7.3 but does not connect it back to Def 5.1's free choice. A forward reference would help.

2. **Cipher values not in C_{s_1}(X) (noise inputs) map to noise outputs in C_{s_2}(X), per the totality property.** This is correct, but "noise" needs care. The noise input cipher value c_n is in the n-bit string space but not in the image of enc_1. The construction must say *how* ρ maps c_n. Under the cipher-map abstraction's totality property, ρ(c_n) is well-defined (the construction extends to all bit strings via the hash structure), but the value of ρ(c_n) is determined by the cipher-map's construction strategy (batch vs online), not by Def 5.1. The current text says "noise inputs map to noise outputs," which is correct but underspecified. This is a minor presentation issue, not a logic flaw.

**Severity**: Minor.
**Confidence**: High.

## Smuggled assumptions

| Assumption | Where smuggled | Should be stated where |
|---|---|---|
| enc_1 injective on (x, k) | Used in Prop 5.1 proof | Def 5.1 |
| Cipher spaces C_{s_i}(X) disjoint (i ≠ j) | Used in Thm 7.2 proof | §4 or Def 7.2 |
| ρ_i only applicable to its source space | Used in Thm 7.2 proof | §4 or Def 5.1 |
| Diagram commutes "modulo representation choice" not "modulo correctness" | Stated as "modulo correctness," meant as "modulo representation choice" | Thm 6.1 statement |

## Cross-paper consistency

The paper relies heavily on `towell2026actypes`'s orbit-closure bound (Thm 5.3) and typed-chain proposition (Prop 5.5). I verified those exist in the actypes manuscript and that their statements support the rekeying paper's usage. Two concerns:

1. **Chain bound is more directly a corollary of actypes Prop 5.5 than of Thm 5.3.** State.md's Next Action #4 anticipates this connection but it is not yet explicit in the paper. Making it explicit would shorten the proof and strengthen the cross-paper coherence.

2. **The naturality theorem has no analogue in actypes.** This is genuinely new to this paper. Good.

## Summary by severity

- **Critical**: None.
- **Major**: 3 (Thm 6.1 statement loose, Thm 7.2 proof has gap in Prop 7.1, Prop 7.3 too informal).
- **Minor**: 4 (Prop 5.1 missing injectivity, Prop 7.1 weak, Prop 6.2 equivalence vs equality, Def 5.1 noise input).
- **Suggestions**: 1 (state chain bound as corollary of actypes Prop 5.5).
