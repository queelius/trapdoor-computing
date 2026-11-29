# Methodology Auditor Report, Cipher Rekeying via Closures

**Date**: 2026-05-12
**Specialist**: methodology-auditor
**Scope**: Theoretical methodology. No experiments to audit (state.md confirms experiments: []). Focus: proof methodology, clarity of assumptions, reproducibility of the construction, "is the construction precise enough to be implementable?"

## Top-level assessment

This is a clean theoretical paper with a small set of well-scoped results. The methodology is appropriate to the claim: a recipe (the rekeying cipher map construction), three propositions characterizing soundness, cost, and orbit expansion, one headline theorem (naturality), and one composite quantitative bound (chain confidentiality).

The principal methodological weakness is the gap between the *abstract construction* and a *concrete worked example*. The paper presents the rekeying cipher map at the level of "for each x in X and each k in K(x), set ρ(enc_1(x,k)) = enc_2(x, k')" without ever instantiating X, picking concrete encs, or stepping through a worked rekeying. A reader who wants to implement this in (say) the Python cipher-maps library has to:

1. Decide how to pick k' (paper offers two options: deterministic in §5.1, randomized in §7.3, but does not say "in our reference implementation we picked deterministic k' = k by default; randomization is opt-in").
2. Decide how to handle noise inputs (paper says "per the totality property" but does not give an algorithm).
3. Decide how to allocate space for the rekeying map (paper says O(|X|) but does not say "you need |X| + Y_noise entries, allocated as follows").

State.md's Next Action #3 acknowledges this: "concrete construction example: walk through a small worked example to demonstrate the construction." This is the right diagnosis. A worked example would close the gap.

## Findings

### M1, Construction precision (§5.1)

**Issue**: Def 5.1 (def:rekeying-cipher-map) defines ρ on the image of enc_1 but leaves the behavior on the complement (noise inputs) underspecified. The text says "Cipher values not in C_{s_1}(X) (noise inputs) map to noise outputs in C_{s_2}(X), per the totality property." But "noise output" is not unique: for the batch (HashSet, entropy map) construction, noise inputs map to bit strings determined by the seed search; for the online (trapdoor boolean algebra) construction, noise inputs map to bit strings determined by the hash structure directly.

The paper does not say which construction strategy ρ uses. From the cost analysis (O(|X|) space), it appears to be batch (a lookup table of |X| entries). But the formalism in towell2026cipher §6 ("The Batch Construction") would need to be invoked; the current text just gestures at "the totality property."

**Suggestion**: Add a sentence to Def 5.1: "We instantiate ρ as a batch-constructed cipher map (`towell2026cipher` §6) over the domain X. Noise inputs (bit strings outside enc_1's image) produce uniformly random bit strings under the random-oracle model, by the totality property."

**Severity**: Minor.
**Confidence**: High.

### M2, Implementability of the construction (§5.1)

**Issue**: The construction recipe is "for each x in X, for each k, set ρ(enc_1(x, k)) = enc_2(x, k')." For this to be implementable:

- X must be enumerable by the trusted machine. (Implicit assumption; should be stated.)
- enc_1 and enc_2 must be evaluable by the trusted machine. (Implicit; trivially true since the trusted machine holds both secrets.)
- The cipher map ρ must be storable in O(|X|) space. (For small X, this is fine; for X = file contents in a 64-bit address space, this is infeasible. The paper does not discuss when O(|X|) is acceptable.)

**Suggestion**: Add a "Construction prerequisites" paragraph: "The construction is feasible when (a) X is enumerable by the trusted machine and (b) |X| is small enough to permit O(|X|) storage. For very large latent domains (e.g., arbitrary byte strings), the rekeying must be performed with a sub-domain (the actual encoded values in use) rather than the full type X."

**Severity**: Minor.
**Confidence**: High.

### M3, Missing worked example

**Issue**: The paper presents three regimes (trusted-machine, cipher-map-mediated, third-party), then develops Regime 2 (cipher-map-mediated) at the abstract level only. There is no worked instance.

A small worked example would clarify:
- What does a concrete C_{s_1}(X) look like? Say X = {0, 1, 2, 3} and the secrets are 4-byte seeds. Each x has K(x) = 2 representations (8 cipher values total).
- What does the rekeying cipher map ρ look like as a table?
- What does naturality look like operationally? Pick a cipher map for f(x) = x+1 mod 4. Show that rekey-then-add gives the same latent answer as add-then-rekey.
- What does the orbit look like after rekeying? Pick a chain of length 3 and exhibit the 4-element orbit.

This is a 1-page addition (Section 5.3 "A worked example") that would substantially strengthen the paper's claim to implementability. State.md Next Action #3 anticipates this.

**Severity**: Major. Without a worked example, the construction is hard to verify and to implement. The bound H(X|V) >= H(X) - log_2(n+1) feels abstract; an example with n = 3 and H(X) = 2 (so the bound says H(X|V) >= 0, vacuous) would help a reader calibrate when the bound is useful.

**Confidence**: High.

### M4, Reproducibility of the leakage analysis (§7)

**Issue**: §7.1 and §7.2 develop the leakage analysis abstractly. The chain bound H(X|V) >= H(X) - log_2(n+1) is stated as a worst-case bound (sound) but described as "loose for small n" (in the text after the theorem, line 864). The paper does not give:

- A criterion for tightness: under what assumptions on the cipher maps and the latent distribution does the bound saturate?
- A numerical illustration: for n = 10, |X| = 256, H(X) = 8 bits uniform, the bound says H(X|V) >= 8 - log_2(11) ≈ 4.54 bits. Is this reasonable? Is it tight? The paper does not say.

State.md Next Action #2 notes this: "Investigate when it's tight (e.g., under random-oracle assumptions on the rekeying maps)." This is a real open question. The paper should either (a) include a paragraph identifying tightness conditions, or (b) defer to future work explicitly.

**Suggestion**: Add a "Tightness" paragraph after Thm 7.2:

> *Tightness.* The bound saturates when the n-step chain produces an orbit of exactly n+1 distinct cipher values that are distinguishable to the adversary. This holds when (a) each ρ_i is a permutation on its source space (no collisions), and (b) the adversary observes all n+1 cipher values (no missing observations). For small n, the bound is loose because the adversary's view also includes (a) the cross-space correlation structure not captured by orbit size alone, (b) information about which cipher values share a latent value. A tighter bound would require either an explicit cross-correlation analysis or a random-oracle assumption on the ρ_i.

**Severity**: Major. The bound is the paper's quantitative headline. Its tightness conditions deserve a paragraph.
**Confidence**: High.

### M5, Randomized rekeying (§7.3)

**Issue**: Def 7.3 introduces randomized rekeying. Prop 7.3 claims it "reduces the information per pair from log_2 K_2(x) bits to a smaller residual." (See logic-checker for the proof issues.) The methodology question:

- The paper introduces a construction (randomized rekeying) but does not give a *quantitative comparison*: under randomized rekeying, what is H(X|V) >= H(X) - f(n, K_2(x))?
- The mitigation is operational (sample uniformly from representations of dec(c)) but the trade-off (cost in space, gain in confidentiality) is not made explicit.

**Suggestion**: Either (a) demote §7.3 to a Remark and acknowledge "a quantitative bound under randomized rekeying is left as future work," or (b) state and prove a bound. The minimal bound: under randomized rekeying with K_2(x) >= K for all x, the per-step correlation leakage drops by log_2 K compared to deterministic rekeying. The cleanest theorem would be:

> *Theorem (conjecture)*: Under a randomized rekeying chain with target-side representation counts K_2(x) >= K, the chain bound becomes H(X | V) >= H(X) - log_2((n+1)/K) for chains long enough that all representations are sampled.

This is conjecture-grade; I have not verified it. The methodology issue is that the paper makes a qualitative claim where a quantitative claim is needed.

**Severity**: Major.
**Confidence**: Medium (I am confident the issue is real; the proposed fix is conjectural).

### M6, Three-regime taxonomy (§4.2)

**Issue**: The three regimes (trusted-machine, cipher-map-mediated, third-party) are presented as a taxonomy. The methodology question: is this taxonomy *complete*? Are there other regimes?

Candidate fourth regime: *threshold rekeying*. Two trusted parties each hold a share of the secret s_2; together they construct ρ but neither knows s_2 alone. This is the threshold-cryptography analogue. The paper does not consider it.

Candidate fifth regime: *adaptive rekeying*. The trusted machine constructs ρ on demand for each cipher value (Regime 1 plus caching). This is intermediate between Regime 1 (recompute every time) and Regime 2 (build once, apply many times).

**Suggestion**: Either expand the taxonomy or add a footnote: "Hybrid regimes are possible (e.g., threshold or on-demand construction); we focus on the two extremes."

**Severity**: Minor. The taxonomy as given is internally consistent; it just is not exhaustive.
**Confidence**: High.

### M7, Sub-Turing computation framing (§7.4)

**Issue**: §7.4 (subsec:sub-turing) develops a substantive framing: "the chain length n is bounded above by the number of rekeying maps the trusted machine has constructed; programs whose composition depth depends on input size cannot be expressed without trusted machine cooperation; this is a feature; framework is sub-Turing." This is a *good* framing and adds value.

But methodologically:
- The framing is non-trivial: it claims an *expressivity envelope* for the framework. This should be stated as a definition or proposition.
- The claim "the framework as developed here is not Turing-complete" is asserted but not proven. A precise statement would be: "Any program expressible as an n-step cipher-map chain has time complexity O(n); n is fixed at construction time and cannot depend on input. Therefore the framework cannot simulate Turing machines with unbounded-time tape access."
- The "Connection to cipher maps composition" paragraph at lines 919 to 934 makes a strong claim about correlation accumulation that is supported but not formally stated.

**Suggestion**: Either (a) demote §7.4 to a Discussion section (currently it sits inside §7 "Information-Theoretic Cost," which is theorem-heavy), or (b) add a formal proposition: "Prop (Expressivity envelope): The class of programs expressible as cipher-map chains with depth bound n is in time complexity O(n)·T_cipher and cannot simulate any unbounded-loop computation. Consequently, the framework's expressivity is sub-Turing."

I lean toward (a): §7.4 is a *framing* paragraph, valuable rhetorically but not part of the §7 theorem chain. Moving it to §10 (Conclusion or Discussion) would clean up §7's flow.

**Severity**: Minor (placement / structure issue, not a correctness issue).
**Confidence**: High.

### M8, "When is rekeying-induced leakage acceptable?" (§7.5)

**Issue**: §7.5 (lines 977 to 1001) gives three regimes (few rekeyings/large latent type; many rekeyings/randomized; adversarial rekeying). The first two are reasonable rules of thumb. The third (adversarial rekeying) says "this is outside the scope of the orbit-closure analysis and deserves separate treatment."

Methodologically: this is a hedge, but a necessary one. The orbit-closure framework as developed in towell2026actypes is for passive observation. Active adversaries (chosen-input attacks on the rekeying functor) require a different analysis. The paper is honest about this scope; good.

However, the paper does not state the *attack model* up front. A reader might assume the chain bound applies to all adversaries, then be surprised in §7.5 to learn it does not. The attack model (passive, observe-only) should be stated in §7's opening or in a definition.

**Suggestion**: Add an "Attack model" paragraph at the start of §7:

> *Attack model.* We analyze a passive adversary on the untrusted machine that observes a chain of rekeying applications c_0 → c_1 → ... → c_n and any additional cipher values produced by other operations in F. The adversary cannot adaptively choose which cipher values to rekey or request new rekeying maps. Active adaptive adversaries are out of scope and require a stronger analysis (see §7.5).

**Severity**: Minor.
**Confidence**: High.

## Reproducibility checklist

| Aspect | Reproducible? | Notes |
|---|---|---|
| Construction algorithm | Partial | Recipe given; missing: noise input handling, k' selection policy |
| Theorem statements | Yes | All theorems and propositions are formally stated |
| Proofs | Mostly yes | See logic-checker for proof gaps |
| Quantitative bounds | Yes | n+1 chain bound is explicit; randomized rekeying bound is qualitative |
| Numerical examples | No | No worked example with concrete X, secrets, cipher values |
| Reference implementation | Promised | State.md Next Action #5: "Implementation in the Python cipher-maps library: a `cipher_maps.rekey` module exposing `RekeyingMap` constructor and `rekey` operation." Not yet done. |

## Summary by severity

- **Critical**: None.
- **Major**: 3 (M3 missing worked example, M4 missing tightness analysis, M5 randomized rekeying quantitative gap).
- **Minor**: 5 (M1 noise input handling, M2 implementability prerequisites, M6 taxonomy completeness, M7 sub-Turing framing placement, M8 attack model not stated).
- **Suggestions**: None separable from the above.

## Coordination with other specialists

- M4 (tightness) coordinates with logic-checker's analysis of Thm 7.2.
- M5 (randomized rekeying) coordinates with logic-checker's analysis of Prop 7.3. Both specialists independently flagged this as a major issue.
- M7 (sub-Turing) is a *strength* in framing but a *placement* issue; prose-auditor should weigh in on whether §7.4 belongs where it sits.
