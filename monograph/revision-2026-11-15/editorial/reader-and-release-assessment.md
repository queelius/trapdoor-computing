# A coherent corrected tutorial is feasible

Assessed 15 November 2026 against the current fourteen-chapter draft and the bounded correction reviews. This is an editorial/dependency assessment, not certification of a finished successor. The accompanying `claim-inventory.json` identifies 36 claims, source labels, dependencies, evidence and required dispositions. Its source hashes preserve the inspected boundary; concurrent successor work is outside those hashes.

The reader benefit is concrete: a graduate reader who knows elementary probability can learn how to specify a finite computation on encoded values, build it correctly, identify what the server actually observes, and avoid confusing a flat token histogram with secrecy. Definitions, elementary proofs, complete finite examples and instructive counterexamples support that benefit. A general privacy theorem, novel algebra, universal minimum-space claim, and successful native Ribbon hiding are unnecessary for this edition.

A clean successor separate from the historical fourteen-chapter draft is the right scope. The current draft repeatedly contradicts its own corrections in Chapters 1, 3, 5–7, 11 and 13 and the preface. A general correction banner cannot make a first-time reader recover the valid account from that text.

## Recommended reader journey

1. **A finite computation and its observer.** Introduce one watchlist or finite map, the trusted encoder/decoder, released evaluator, build randomness and the server's complete observation. State precisely which correctness and privacy questions the tutorial will answer. Show an actual finite lookup construction before introducing a framework-wide tuple.
2. **Representations and correctness.** Define the encoder as a finite family of representation fibers, explicitly disjoint when used for homophonic identities. Demonstrate exact evaluation, then approximate evaluation and compatible intermediate representations. Prove the conditional-stage composition bound, including the failure of a marginal-only shortcut.
3. **The cost of a specified construction.** Account for public evaluator, private decoding information, build cost and query cost separately. Acceptance partitions are useful. The ideal constraint-cost identity can be retained with its assumptions; remove universal storage optimality. An implementation's bytes should be measured independently.
4. **Flat traffic and semantic uncertainty.** Prove the homophonic allocation identity and entropy continuity bound; use the visible-tag witness immediately. Define the complete observer experiment and residual conditional entropy. This gives the book a reusable analytical method rather than an unsupported assurance.
5. **Operations expose additional information.** Explain visible selectors, deterministic equality and labeled orbits with the corrected finite examples. Include only conditional interface facts for products/sums. The orbit counterexample is a strong teaching example because its calculation is short and complete.
6. **Linear retrieval as a case study.** Separate stored-key correctness, row-span support and the fixed-build pushforward law. One explicit nonuniform coefficient example teaches why rank does not determine probabilities. Cite original Ribbon and the dated codec successor separately; omit empirical numbers unless the exact evidence and controls are packaged.
7. **Finite structures and rekeying, if complete.** A correct per-occurrence list or finite translation table can extend the worked construction. Prove repeated-payload behavior and terminal semantics. If the implementation/analysis does not close, retain only the XOR-cancellation example and move the proposed construction to open problems.
8. **What the tutorial establishes and what remains open.** Give a compact result/source map, reproduction instructions and scoped research questions. Do not make the entire document read as a catalogue of withdrawals; the new exposition should stand on its own.

This is compatible with six to eight sections in a short successor. Do not preserve fourteen chapters or expand to a publisher's page range artificially. If the resulting self-contained text is shorter than a book format, a substantial tutorial/research note is a valid complete outcome.

## Consequential inherited claims to remove or rewrite

The inventory carries exact stable labels. The least obvious problems are these:

- Chapter 4's homophonic identity needs injectivity on `(x,k)` and its rounding bound needs a stated allocation. Arbitrary `K=(99,1)` for `D=(1/2,1/2)` gives TV `.49`, exceeding `(|X|-1)/N=.01`. For ceiling allocation, restrict to positive-demand symbols and handle the singleton separately; the older paper's strict inequality also needs care at one symbol.
- Chapter 5's acceptance-density argument does not establish a lower bound on all cipher-map memory. It silently excludes structured functions, decoder/encoder cost and amortization. The valid ideal identity is a cross-entropy/KL decomposition, not a byte count.
- Chapter 6's large universe does not imply a surjective hash. Complement the occupied bucket universe `J=F(U)`, not every bit, unless surjectivity is separately assumed. The discrepancy is buckets hit by both sides; it is not monotonically increasing with set size. It vanishes at both the empty and full set. Its bit-image universe has `n` buckets, so the asserted fill ratio `|A|/2^n` mixes conventions. Union preservation and one-sided intersection survive. Even the stated intersection equality condition is too strong: a cross-collision in a bucket already hit by `A intersection B` causes no extra bit.
- Chapter 7's product proposition still converts delta into semantic hiding and an observed histogram into labeled semantic recovery. Its visible-selector argument can survive, but its explanation from totality cannot: total evaluator output does not mean every token decodes to a semantic value.
- Chapter 11's bare minimal-perfect-hash plus valid-codeword array returns a valid codeword on every slot read. It supplies no membership test or low nonmember acceptance without additional verification information. A complete small table construction is safer pedagogically than repeating an inaccurate library description.
- Chapter 13's categorical rekeying naturality and universal infectious-ciphering/control-flow dichotomy require more assumptions than given. Exact decoded agreement is weaker than equality of independently randomized tokens. A finite demonstration should replace universal language.
- The preface still says linear retrieval hides frequency at no per-query cost. The bibliography still cites the software repository as the Cipher Maps manuscript and calls the June codec manuscript under ACM TOPS review. These are not repaired by the later chapter notices.

## Gates for an author-review-ready successor

An author-review-ready manuscript is a concrete review packet, not an acceptance or publication claim. All of the following should be true:

- Each retained mathematical claim has an explicit finite model, a proof in the packet or a precise verified source, and a status. Conditional claims state their conditions where used. Disproved claims occur only as named counterexamples/history; unresolved claims occur only as questions.
- At least one complete construction connects encoding, server evaluation and decoding. Reproduction includes all small-domain cases, invalid inputs, repeated payloads if lists are retained, and meaningful failure controls. Unit and integration checks and coverage results identify what computation did and did not check.
- Essential exposition is intelligible without reading nine companion drafts or an internal correction dossier. The main argument and representative examples are proved inline; the source map credits predecessors rather than outsourcing missing arguments.
- One observer model is used consistently, including secret prior, released artifact, side information, queries and stopping information. Fresh-secret averaging is distinguished from inference conditional on a fixed release. No unqualified semantic guarantee is inferred from entropy ratio, acceptance density, totality or orbit cardinality.
- Source/version provenance is explicit, and stale submission labels are absent. Source pins, actual reproduction outputs, build log, hashes, expected outputs, license decisions and AI-assistance disclosure accompany the PDF. Human author review remains pending until actually performed.
- The PDF has been built and inspected for equations, tables, references and line/figure overflow. No TODO, hidden dependency or false sentence remains under a blanket caveat.

The result should remain **research notes** if the finite example is incomplete, essential claims still depend on disputed assertions, or the text becomes only disconnected corrections without a worked reader journey. That disposition is not warranted solely by lack of a general security theorem, limited research novelty, lack of peer review, or publisher page length. A compact, correct synthesis can be author-review-ready before it is submission-ready.

## Provenance boundaries

The initial source audit records book scaffolding on 10 June 2026 and chapters beginning 17 June. Earlier program dates belong to the research history, not the monograph's birth or a DOI publication date. The local foundations README records public predecessors dated 17 June 2023 and 18 February 2024; source URLs and current primary checks are in `source-comparison-ledger.json`.

The June 9 Algebraic Types, Entropy Ratio and Rekeying DOIs are historical exact artifacts containing claims later corrected. Cite them as predecessors, never as evidence for the replacement proofs without checking the archived version. The Cipher Maps DOI 18371022 is software. The November 7 codec candidate is preserved under `papers/codec-controlled-retrieval/preserved-successor-2026-11-07/`; its README explicitly excludes full experimental evidence. Preservation is not reproduction or external review.

The November 15 correction dossier gives a written and computational basis for the support, visible-tag, orbit, correlated-key and repeated-payload witnesses. Its independent review approved only the declared replacement claims and targeted follow-up; composition, broader constructions and publication readiness remained outside scope. Credit Alexander Richard Towell and substantial AI assistance, distinguish AI review from human peer review, and retain exact dated source boundaries.
