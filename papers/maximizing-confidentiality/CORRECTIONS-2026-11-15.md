# Corrections: 15 November 2026

**Amended working draft; not publication-ready.** This dated notice supersedes earlier readiness and confidentiality statements in local guidance/state. Historical versions, archives and submitted packages are unchanged.

## Exact scope

The entropy identity and its proof now use the same populated image. The substitution-entropy special case explicitly assumes injectivity; K(x)=1 alone does not imply it. The semantic joint-recovery and rate-optimality claims are withdrawn as universal statements: estimating observed cells does not identify unknown semantic labels or partitions. A known-cell multinomial estimation result is not such an identification theorem. The orbit-based residual-entropy bound and real/filler inference from totality are also withdrawn.

The standalone opening notice in `main.tex` applies throughout, including abstract/conclusion and statements not rewritten in this bounded pass. Inline annotations identify central affected claims. They do not constitute replacement proofs.

## Mathematical source and limits

Read the [shared correction dossier](../../research_notes/Confidentiality%20correctness%20repair/README.md), especially C-13 (populated support), C-14 (complete transcripts), C-15 (rekey/list witnesses), and C-16 (identifiability and native query laws). The canonical spine is [formalism/cipher-map-formalism.md](../../formalism/cipher-map-formalism.md).

Declare X, secret S, randomness R, released artifacts A, auxiliary information Z and complete labeled observation T, with their joint law. Residual uncertainty is H(X | A,Z,T); a fixed-artifact claim conditions on A=a. A support bound for complete T conditional on each (a,z) yields H(X | A,Z,T) >= H(X | A,Z) - E log2 M(A,Z). A pointwise orbit cardinality supplies no such bound. For populated support I with |I|>1, e=H(Q)/log2|I| measures flatness; singleton support has entropy zero and undefined ratio.

## Resume

1. Start from the current source and this amendment; preserve historical and submitted copies.
2. Audit every abstract, theorem, proof and conclusion using the withdrawn implications. Supply explicit observer assumptions or remove the claim. Do not silently strengthen assumptions and call the old proof repaired.
3. Separate exact correctness/reachability from confidentiality, known-cell estimation from semantic identification, and fixed-artifact from averaged-over-build probabilities.
4. Build and inspect the revised PDF, perform independent mathematical and human author review, then prepare a versioned release. No publication, submission or DOI action is authorized by this notice.

Validation and the owned change list are recorded in [paper-amendments-2026-11-15.md](../../research_notes/Confidentiality%20correctness%20repair/paper-amendments-2026-11-15.md). This pass is not a complete gap audit. Substantial AI-assisted editing is disclosed; finite computation, written proof and human review remain distinct.
