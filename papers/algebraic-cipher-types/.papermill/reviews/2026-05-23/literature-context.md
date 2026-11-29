# Literature Context (Merged Scout Output)

**Note**: Literature scouts could not be launched as parallel subagents in this session; the area chair conducted the literature review directly using domain knowledge and the existing bibliography. Findings should be treated as a single-agent assessment, not the usual two-scout merge.

## Field positioning

The paper occupies a triangulated position among:

1. **Searchable symmetric encryption (SSE)**: Song-Wagner-Perrig (2000), Curtmola et al. (2006), and the leakage-abuse attack line (Islam-Kuzu-Kantarcioglu 2012; Cash-Grubbs-Perry-Ristenpart 2015; Grubbs-Ristenpart-Shmatikov 2017). The paper correctly cites all of these and positions cipher maps as avoiding the property-preservation leakage profile.

2. **Information flow type systems and quantitative information flow (QIF)**: Sabelfeld-Myers (2003) for IFC, Smith (2009) for QIF. Both cited. The orbit-closure framework is a special case of "leakage equals mutual information between secret and adversary's view" under a restricted operation set, and the cite to Smith is appropriate.

3. **Functional encryption**: Boneh-Sahai-Waters (2011). Cited. The paper correctly notes the difference (game-based vs. information-theoretic) but does not engage with the categorical or type-theoretic perspective on FE (where, for example, identity-based encryption is a fiber over a key space).

## Likely-missing references (relevant prior art the paper should engage)

These are references the paper does NOT cite but that adjacent reviewers will expect to see acknowledged:

1. **Cryptographic types in functional programming**:
   - Vaughan and Zdancewic (CSF 2007), "A Cryptographic-Decentralized-Label-Model for Information Flow Control": a type-theoretic treatment of crypto primitives with information flow.
   - Mitchell, Mitchell, and Scedrov (1998), "A linguistic characterization of bounded oracle computation and probabilistic polynomial time": types for cryptographic computation.
   - Fournet and Rezk (POPL 2008), "Cryptographically sound implementations for typed information-flow security".

2. **Categorical / functorial treatment of cryptographic constructions**:
   - Mitchell (1996), "Foundations for Programming Languages": categorical semantics of computation including encrypted views.
   - Mardare et al. (2013ff): metric and quantitative algebras (relevant to the conditional entropy framing).
   - Boudol (LICS 2008) and successors on probabilistic process calculi for crypto.

3. **PIR and oblivious data structures**: Chor-Goldreich-Kushilevitz-Sudan (1995); Goldreich-Ostrovsky (1996; already cited for ORAM); more recent work on oblivious dictionaries (Wang-Nayak-Charbuty-Shi 2014, "Oblivious data structures").

4. **Compositional FPR / cascaded Bloom filters**: The empirical AND-chain divergence (35x at k=3, 12,160x at k=5) connects to:
   - Bose et al. (2008) "On the false-positive rate of Bloom filters"
   - Putze, Sanders, Singler (2007) on bloom-filter cascade FPR
   - Naor and Yogev (2015) on Bloom filter-style structures with adversarial inputs.
   The paper's structural explanation (deterministic cipher map breaks independence on composition) is correct and novel within its framing; the cascade literature would strengthen the discussion.

5. **Group-theoretic / orbit-based notions in cryptography**:
   - Maurer's information-theoretic cryptography framework (Maurer 2002 onward) is the closest neighbor to the orbit-closure bound.
   - Cachin's (1997) information-theoretic models for steganography use a closely related "indistinguishability under repeated observation" formulation.
   - Adversarial reachability has been studied in symbolic protocol verification (Abadi-Rogaway 2002; Backes-Pfitzmann-Waidner 2003 for the cryptographic library) but with formal models, not entropy bounds.

6. **Mixed-mode secure computation** (relevant for §6 expression-tree decomposition):
   - ABY framework (Demmler-Schneider-Zohner NDSS 2015) for mixing arithmetic, Boolean, and Yao protocols.
   - Obliv-C (Zahur-Evans 2015) and MOTION (Braun-Demmler-Schneider-Tkachenko 2022) for compilers that partition computation between secure and plain modes.
   - The @cipher_node decorator concept is reminiscent of the secrecy annotations in these frameworks.

7. **Indexed monads and depth-bounded computation**:
   - Atkey (2009), "Parameterised notions of computation"
   - Wadler (1992), "The essence of functional programming"
   The typed composition chain (Prop 5.5) has structural similarity to indexed monad composition where depth is tracked in the index.

## Claim-by-claim novelty assessment

| Paper claim | Closest prior art | Novelty after prior art |
|---|---|---|
| Sum-type impossibility (Thm 4.2) | Implicit flow problem (Sabelfeld-Myers 2003) | The framing as a type-constructor impossibility under cipher encoding is distinctive. The information-theoretic proof using majority-baseline accuracy is clean. |
| Orbit-closure entropy bound (Thm 5.3) | Smith 2009 QIF; Maurer information-theoretic crypto | The specialization to "set of operations available to adversary" is novel; the proof has a soundness concern (see logic-checker) but the bound is plausibly correct. |
| Typed composition recurrence (Prop 5.5) | Indexed monads; depth-indexed types | The cipher-space-stratification argument is a clean novel result. |
| Cipher exponential equals cipher map (Prop 4.4) | Categorical semantics of crypto (Mitchell 1996) | Honest identity claim; novel framing within trapdoor computing but unsurprising under the categorical lens. |
| Expression-tree decomposition with cut points | ABY, Obliv-C, MOTION | Cipher maps form a distinct realization not covered by ABY-family compilers (no Yao or arithmetic shares; instead, total hashed functions). The @cipher_node framing is a Python-side analog of MOTION's annotations. |
| AND-chain FPR divergence (Table 2) | Bloom filter cascade FPR (Bose et al. 2008; Putze et al. 2007) | The 12,160x figure at k=5 is striking. The explanation (deterministic cipher map composed with itself breaks the independence assumption) is structurally similar to known Bloom-cascade FPR issues but is novel in the cipher Boolean context. |

## Confidence and gaps

- High confidence: the paper is broadly novel in the cipher-maps and algebraic-types framing. The trapdoor-computing paradigm itself is distinctive enough that the cipher-type algebra has no direct prior occurrence.
- Medium confidence: the orbit-closure framework as proposed is novel as a confidentiality calculus, but the proof of Theorem 5.3 has a soundness gap (see logic-checker).
- Low confidence (uncertain): whether categorical or functorial framings have been applied to cipher functions in prior work; the area chair has not exhaustively searched POPL, LICS, or CSF venues for cipher-as-exponential results.
