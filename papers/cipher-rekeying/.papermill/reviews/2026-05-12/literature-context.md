# Literature Context, Cipher Rekeying via Closures

**Date**: 2026-05-12
**Compiled by**: area chair (combined broad and targeted survey)

This document combines a broad field survey and a targeted competitor analysis. It is the literature context used by the specialist reviewers.

---

## A. Direct competitors and adjacent primitives

### A.1 Proxy Re-Encryption (PRE) since Ateniese 2006

The paper already cites Blaze-Bleumer-Strauss 1998 (the seminal PRE paper) and Ateniese-Fu-Green-Hohenberger 2006 ("Improved PRE schemes"). The PRE literature has since branched into many directions. The most relevant to cite:

| Reference | Year | One-line relevance |
|---|---|---|
| Green and Ateniese, "Identity-based proxy re-encryption", ACNS 2007 | 2007 | First IB-PRE; broadens the trust model. Tangential to cipher rekeying. |
| Canetti and Hohenberger, "Chosen-ciphertext secure proxy re-encryption", CCS 2007 | 2007 | CCA security for PRE, a strong computational security notion. Useful contrast with the paper's information-theoretic stance. |
| Aono et al., "Key-private proxy re-encryption under LWE", PKC 2013 | 2013 | Lattice-based PRE with key-privacy guarantees. Worth mentioning as a different security target. |
| Polyakov, Rohloff, Sahu, Vaikuntanathan, "Fast proxy re-encryption for publish/subscribe systems", TOPS 2017 | 2017 | Practical lattice PRE, performance focus. Tangential. |

**Verdict**: PRE has matured into a vast subfield. The paper's coverage of PRE is thin (one inline mention of Ateniese 2006 in §10 and a paragraph in Related Work), but defensible because cipher rekeying is not in the PRE security model. The paper would benefit from citing Canetti-Hohenberger 2007 as the canonical CCA-secure PRE construction (to show awareness of the strongest computational security notion in PRE), and Green-Ateniese 2007 as the natural identity-based extension.

### A.2 Updatable Encryption, the closest formal analogue (not currently cited)

Updatable encryption (UE) is the closest direct competitor to cipher rekeying, more so than PRE because it specifically addresses key rotation rather than third-party re-encryption. The literature is essentially absent from the paper.

| Reference | Year | One-line relevance |
|---|---|---|
| **Boneh-Lewi-Montgomery-Raghunathan, "Key homomorphic PRFs and their applications", CRYPTO 2013** | 2013 | This IS the `boneh2017key` entry in the bib (mis-keyed). Introduces UE as an application of KH-PRFs. Already cited but framing should emphasize this is the UE precursor. |
| **Everspaugh-Paterson-Ristenpart-Scott, "Key rotation for authenticated encryption", CRYPTO 2017** | 2017 | First systematic UE study with AEAD; introduces re-encryption indistinguishability (RCCA-style). Should be cited. |
| **Lehmann-Tackmann, "Updatable encryption with post-compromise security", EUROCRYPT 2018** | 2018 | Defines post-compromise security for UE. Standard reference. Worth citing. |
| **Klooß-Lehmann-Rupp, "(R)CCA secure updatable encryption with integrity protection", EUROCRYPT 2019** | 2019 | RCCA-secure UE with integrity. The strongest current UE security definition. |
| **Boyd-Davies-Gjøsteen-Jiang, "Fast and secure updatable encryption", CRYPTO 2020** | 2020 | Direction-agnostic UE; bridges symmetric and asymmetric. Important recent reference. |
| Jiang 2020, "The direction of updatable encryption does not matter much" | 2020 | Resolves a long-standing question about UE directionality. |

**Verdict**: This is a gap. The paper claims its primitive is novel relative to the trapdoor-computing ecosystem, but the broader cryptographic literature has a directly analogous primitive (UE) that:

- Targets exactly the same operational goal (key rotation without plaintext)
- Has formal security definitions (IND-UPD, RCCA-UE, etc.)
- Has chain analysis (multi-rotation epochs)
- Is computational, not information-theoretic, so does NOT supersede cipher rekeying, but it IS the natural comparison point

The paper should add a sentence or paragraph in Related Work distinguishing cipher rekeying from UE on the same axes already used for PRE (information-theoretic vs computational; trusted-party construction vs third-party update). This is the most important literature gap.

### A.3 Key-Homomorphic PRFs and successors

The paper cites `boneh2017key` (CRYPTO 2013), which is correctly the main KH-PRF reference. Successors:

| Reference | Year | One-line relevance |
|---|---|---|
| Naor-Pinkas-Reingold, "Distributed pseudo-random functions and KDCs", EUROCRYPT 1999 | 1999 | KH-PRF predecessor. Optional. |
| Banerjee-Peikert-Rosen, "Pseudorandom functions and lattices", EUROCRYPT 2012 | 2012 | LWE-based KH-PRFs. Already implicit in the Boneh et al. 2013 citation. |
| Boneh-Kim-Wu, "Constrained PRFs for unbounded inputs", CT-RSA 2017 | 2017 | Related but distant. Probably not needed. |

**Verdict**: Adequate coverage. The bibkey misnaming (`boneh2017key` for a 2013 paper) is a hygiene issue.

### A.4 Functional Encryption

The paper cites Boneh-Sahai-Waters 2011. Successors:

| Reference | Year | One-line relevance |
|---|---|---|
| Garg-Gentry-Halevi-Raykova-Sahai-Waters, "Candidate iO and FE for all circuits", FOCS 2013 | 2013 | iO-based FE, most general FE construction. Distant from rekeying. |
| Goldwasser-Kalai-Popa-Vaikuntanathan-Zeldovich, "Reusable garbled circuits and succinct FE", STOC 2013 | 2013 | Succinct FE, performance focus. Distant. |

**Verdict**: The Boneh-Sahai-Waters 2011 citation is sufficient. FE is a conceptual cousin, not a direct competitor.

---

## B. Information-theoretic key-rotation primitives, a near-empty cell

Searching for *information-theoretic* (not computational) key rotation:

| Reference | Year | One-line relevance |
|---|---|---|
| Wegman-Carter, "New hash functions and their use in authentication and set equality", JCSS 1981 | 1981 | Information-theoretic MAC. Re-keying is implicit (each message uses a fresh key) but not formalized as a primitive. |
| Maurer, "Conditionally-perfect secrecy and a provably-secure randomized cipher", J. Crypt 1992 | 1992 | Information-theoretic key extension via public randomness. Tangentially related; conceptually distant from rekeying as a primitive. |
| Renner-König, "Universally composable privacy amplification against quantum adversaries", TCC 2005 | 2005 | Information-theoretic key extraction from a noisy resource. Not rekeying. |

**Verdict**: The combination "information-theoretic plus key rotation as first-class primitive" appears genuinely sparse in the literature. The paper's positioning ("information-theoretic guarantees instead of computational ones") is defensible. The orbit-closure bound is a tighter framing than anything in the QIF-meets-key-rotation cell.

---

## C. Closures-as-data in cryptographic literature

The SICP closure abstraction is *not* commonly used as a cryptographic primitive framing. The closest cousins:

| Reference | Year | One-line relevance |
|---|---|---|
| Morris, "Protection in programming languages", CACM 1973 | 1973 | "Sealer/unsealer" idiom, pairs of capabilities that close over a secret. The closure parameterized by a secret is anticipated here. Worth a footnote. |
| Miller, "Robust composition: Towards a unified approach to access control and concurrency control", thesis 2006 | 2006 | Object-capability security as closures; the "E" language. Cipher closures share the conceptual stance "behavior is the only handle." Worth a sentence. |
| Schneider, "Enforceable security policies", TISSEC 2000 | 2000 | Reference monitors via inlined automata. Distant. |

**Verdict**: The SICP framing is genuinely fresh in the cipher context. The Morris sealer/unsealer reference would strengthen the framing without changing the content. Not a gap that must be filled.

---

## D. Natural-transformation framings of crypto

| Reference | Year | One-line relevance |
|---|---|---|
| Maurer, "Constructive cryptography, A new paradigm for security definitions", in *Tutorials on the Foundations of Cryptography*, 2011 | 2011 | The closest categorical and compositional crypto framework. Uses simulators and commuting diagrams, but the simulators are computational. Worth citing as the dominant "categorical crypto" reference. |
| Patrignani-Garg, "Robustly safe compilation, an efficient form of secure compilation", TOPLAS 2019 | 2019 | Uses categorical machinery for full abstraction. Distant. |
| Jacobs, "Introduction to coalgebra: Towards mathematical modelling of state-based systems", Cambridge 2017 | 2017 | Coalgebraic foundations, used occasionally in crypto. Distant. |

**Verdict**: Maurer's Constructive Cryptography is the obvious omitted reference for the *naturality* framing. The paper's diagram-commuting approach is not new in spirit (Maurer commutes simulators and ideal systems), but the *information-theoretic* and *cipher-map-mediated* instantiation is. A one-sentence mention of Constructive Cryptography in Related Work would strengthen the paper without weakening the claim.

---

## E. Orbit-closure and equivariance in information-flow security

| Reference | Year | One-line relevance |
|---|---|---|
| Bertino-Sandhu, "Database security, concepts, approaches, and challenges", IEEE TDSC 2005 | 2005 | Inference channels; equivalence-class analysis. Tangential. |
| Naveed-Kamara-Wright, "Inference attacks on property-preserving encrypted databases", CCS 2015 | 2015 | The reigning paper on PPE inference attacks. Equivalence-class structure analysis. **Already in bib but uncited**; would strengthen the §7 leakage discussion. |
| Cash-Grubbs-Perry-Ristenpart, "Leakage-abuse attacks against searchable encryption", CCS 2015 | 2015 | Similar register. **Already in bib but uncited**. |
| Smith, "On the foundations of quantitative information flow", FoSSaCS 2009 | 2009 | Min-entropy framing of leakage; the canonical QIF reference. **Already in bib but uncited**, flagged in state.md. |
| Köpf-Basin, "An information-theoretic model for adaptive side-channel attacks", CCS 2007 | 2007 | Adaptive QIF, relevant to §7.3 "When is rekeying-induced leakage acceptable?" |
| Espinoza-Smith, "Min-entropy as a resource", Information and Computation 2013 | 2013 | Multi-run QIF, relevant to chain analysis. |

**Verdict**: The QIF connection is under-cited. The paper's chain bound H(X|V) >= H(X) − log_2(n+1) is essentially the *standard equivalence-class size bound* from Smith's min-entropy framework, rephrased in Shannon entropy and orbit closure. Citing Smith 2009 (or Smith 2015 follow-ups) and Köpf-Basin 2007 would honestly situate the result.

The paper's chain bound is **not** a deep new theorem from QIF's perspective: log_2 of the equivalence-class size is the textbook upper bound on leakage given an observation that partitions into k cells. What the paper *does* contribute is the *specific instantiation* (orbit-closure-via-rekeying generates n+1-element equivalence classes) and the SICP-closure conceptual framing. The mathematical content is well-known; the application is new.

---

## F. Position summary

The paper occupies a defensible niche:

1. **Vs PRE**: Different security model (information-theoretic vs computational), different trust assumption (trusted party with both secrets vs third-party proxy). Defensible.
2. **Vs UE**: Same operational goal but different security model. **Should be cited explicitly**, this is the closest formal analogue.
3. **Vs KH-PRFs**: Adequately addressed.
4. **Vs FE**: Adequately addressed.
5. **Vs QIF**: The chain bound is a textbook QIF result repackaged. **Should cite Smith 2009 and Köpf-Basin 2007** to honestly attribute.
6. **Vs Constructive Cryptography**: The naturality diagram approach has prior art in Maurer's work, though with computational simulators rather than information-theoretic bounds. **Should be cited.**
7. **Vs SICP closures**: Genuinely fresh framing. Adding Morris 1973 sealer/unsealer would not hurt but is not required.

The paper's positioning survives literature scrutiny *provided* the related-work section is expanded to:
- Mention updatable encryption explicitly (Everspaugh et al. 2017, Lehmann-Tackmann 2018, Klooß et al. 2019, or at least a survey reference)
- Cite Smith 2009 in the chain-bound discussion
- Add one-sentence mention of Maurer's Constructive Cryptography

Without these additions, a knowledgeable reviewer at PLAS or TCC will note the missing UE citation as a serious gap.

---

## G. Notable uncited-but-bibbed entries

These entries are present in `references.bib` but never `\cite{}`d:

- `bellare1993random`, Random oracle model. Implicit in totality discussions but not cited.
- `cash2015leakage`, Leakage attacks. Relevant to §7 leakage.
- `gentry2009fully`, FHE. Mentioned by reference in §7's "sub-Turing computation" para; should be cited explicitly.
- `landin1964mechanical`, Closures predate SICP. Optional historical reference.
- `maclane1978categories`, Categories. The category-theoretic language uses these concepts (functor, natural transformation) without citation.
- `naveed2015inference`, Inference attacks on PPE. Relevant to §7.
- `shannon1948mathematical`, Shannon. Could be cited at first mention of H(X|V).
- `smith2009foundations`, QIF. **Should be cited** in §7.2 chain bound.
- `towell2026bernoulli`, Bernoulli data types. Optional.

The most important to add: `smith2009foundations` (chain bound attribution), `naveed2015inference` or `cash2015leakage` (correlation leakage context), `gentry2009fully` (FHE comparison in §7.3 sub-Turing discussion).
