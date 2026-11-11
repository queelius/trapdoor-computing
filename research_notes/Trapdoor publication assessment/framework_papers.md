# Framework-paper publication assessment

Assessed 2026-11-11. Scope: the six local manuscripts below, their provenance records and latest located internal reviews, with a focused refresh of primary literature. This is a bounded assessment, not a complete priority search or external peer review. Sources were preserved; no experiments, publication actions or source revisions were undertaken.

Scores assess the **currently defensible research contribution**, not the author's originality, the age of his interest, or acceptance probability: 1 = established material/repackaging; 2 = incremental synthesis or application; 3 = a scoped nontrivial distinction; 4 = a substantial new result/method supported by strong evidence; 5 = a foundational advance with compelling evidence. None of these six currently warrants 4 or 5. An invalid claimed theorem is not credited toward novelty.

## At a glance

| Local paper | Earliest documented current-paper start | Earlier precursor, separately dated | Score and confidence | Recommendation |
|---|---|---|---|---|
| Algebraic Cipher Types | 2026-03-28, commit `5d3130c` | 2019–2022 archived C++ notebook; not a finished paper | **2/5, medium** | Retain useful constructor analysis and experiments; repair observer model before promoting its confidentiality calculus. |
| Cipher Closures | 2026-06-03, `76acda1` and explicit origin record | XOR-orbit iterator sketches in the 2019–2022 notebook | **2/5, medium-low** | Defer submission; repeated-payload correctness and leakage claims need repair. |
| Cipher Program Construction | 2026-06-03, `6f79b78` | Direct paper precursor: algebraic-types program section, 2026-04-08, `a571815`; broader earlier notebook sketches | **2/5, medium-high** | Keep as a framework chapter until there is an implemented, evaluated algorithm or new optimization result. |
| Cipher Rekeying via Closures | 2026-04-12, explicit `.papermill/state.md:71` | Rekeying sketch in the 2019–2022 notebook | **2/5, medium** | Keep the finite-table translation construction; withdraw/repair the chain-entropy guarantee before a new paper version. |
| A Quantitative Security Model for Trapdoor Computing | 2026-06-18, `afbc378`; composition revision 2026-06-21, `f2a567d` | Earlier confidentiality work, not an earlier version of this paper | **2/5, medium** | Foundational repair/specification work; merge into core paper or monograph unless it yields a new sound composition theorem. |
| Trapdoor Computing: Computing on Opaque Encodings | 2026-06-18, `afbc378` | Public Boolean-trapdoor notes June 2023 and entropy-map notes February 2024; broader earlier research | **1/5, high for research novelty** | Use as the monograph introduction or a candid position/survey piece; not currently a standalone research result. |

The archival notebook's **2019–2022** date range is stated in `.archive/algebraic_cipher_types-legacy/ARCHIVED.md:3`; it does not establish a particular day of invention or public disclosure. Its provenance identifies the underscore repository `queelius/algebraic_cipher_types`, distinct from the later hyphenated Python project. The archive record explicitly says the notebook is neither a paper nor a working library. Do not replace these dates with the monorepo import date, a file modification time, or a DOI date. The rekeying manuscript has no tracked path history in this checkout; its explicit April 12 origin record is better evidence than the May metadata addition.

## Algebraic Cipher Types

### Key question and takeaway

What happens to opaque encodings when a program needs products, tagged unions and functions? The paper offers a coherent vocabulary for choosing encoding granularity, explains why visible branch selection discloses a tag, and evaluates Boolean search. This is useful synthesis with possible construction-specific results. Its broad orbit-based confidentiality claim is not presently supported for the evaluator actually described.

### Cited findings

Current source: `papers/algebraic-cipher-types/paper/main.tex`. Product trade-off is at line 414 (`prop:product-tradeoff`), sum result at 471 (`thm:sum-impossibility`), entropy theorem at 907 (`thm:confidentiality-bound`), active-adversary interpretation at 935 (`rem:two-scales`), typed composition at 1094, and search experiments at 1315. The June 4 state calls this a revising, approximately 20-page manuscript, with whole-program construction already extracted into its companion. That scope differs from the older public `main.pdf`, which still advertises the extracted compiler and Turing-machine material.

The algebraic presentation does not by itself establish new secrecy results. [Darais, Sweet, Liu and Hicks, *A Language for Probabilistically Oblivious Computation*](https://arxiv.org/abs/1711.09305v5) already develops a type system addressing correlation and independence in probabilistic oblivious programs, with a formal guarantee. Its exact guarantee and cryptographic backend differ; it is a comparison for what a genuine type-directed leakage theorem must specify, not evidence that the present model must adopt ORAM. [ObliVM](https://www.cs.umd.edu/~elaine/docs/oblivm.pdf) already executes both branches of secret conditionals and uses public bounds for secret-dependent loops. The sum selector impossibility is a direct information-flow observation in this established territory.

Local `CITATION.cff:12` records DOI **10.5281/zenodo.20607285**, release 2026-06-09. The current [author research hub](https://metafunctor.com/research/trapdoor-computing/) calls it deposited. The DOI landing page could not be retrieved in this check, so the exact latest deposited file was not compared byte-for-byte. No corrected successor was identified in the checked central index/hub; this is a bounded status check, not a claim of absence.

### Inferences and missing ingredients

- Keep the elementary implication “correct observable handler selection reveals the tag.” Remove the implication “pooled marginal uniformity implies tag hiding”; counterexample B below separates them.
- Replace the active/full-view use of the orbit bound. The literal fixed-support entropy lemma is true, but a reachable set's cardinality is not the alphabet size of a labeled transcript; counterexample A below demonstrates the distinction.
- Product claims must separate recovery of observed cipher frequencies from recovery of **semantically labeled** latent joint probabilities. Unknown label permutations, multiple representations, auxiliary knowledge and support size matter to identifiability and sample complexity.
- Establish which Boolean-search error dependencies are genuinely new findings, with the actual observer model and comparable baselines. An AND-chain discrepancy from a wrongly assumed independent-error prediction alone is not a new general theorem.

**What could raise the score:** a sound type-directed bound for a specified adversary view that is stronger than applying an existing QIF channel theorem, or a distinct, reproducible result on this construction's dependence. The current internal reviews do not establish either.

## Cipher Closures

### Key question and takeaway

Can a single opaque lookup map represent operations, captured environments and iterable data? The proposed dispatch interface and value-dependent XOR traversal are a recognizable construction idea. The current list construction does not support arbitrary repeated cipher payloads as claimed, and the privacy accounting inherits the orbit/view problem.

### Cited findings

Current source: `papers/cipher-closures/paper/main.tex`: closure definition at 299, dispatch at 426, XOR-list construction at 511, length leakage at 660, per-element entropy claim at 713, code/data discussion at 793. `.papermill/state.md:87` explicitly dates the spin-out to June 3. The June 4 `novelty-assessor.md` regards the idea favorably but also notes dispatch and homoiconicity positioning concerns; those are internal assessments, not independent confirmation of the mathematical claims.

The XOR recurrence is `k_(i+1) = k_i XOR h(y_i)`, `y_i = fhat(k_i)`. Distinct inputs to a random oracle have independent outputs; repeated payloads have the same hash. Counterexample C is deterministic and does not depend on finding a cryptographic collision.

[Jakobsson, *Fractal Hash Sequence Representation and Traversal*](https://eprint.iacr.org/2002/001.pdf) (2002) studies logarithmic-space/time traversal of preimages in a conventional hash chain. It does not automatically subsume this payload-dependent lookup recurrence, but it is required prior art for traversal/checkpoint claims. The direction of iteration, secret information, stored data, available queries and costs must be matched before claiming improvement. Ordinary closures, dispatch and code/data encodings are older ideas; the contribution must be the useful guarantees of this particular representation.

### Inferences and missing ingredients

1. Give a construction for the full requested sequence, including repeated values. Per-occurrence randomized encodings might avoid the elementary cancellation, but would change storage, encoding assumptions and the security analysis; it is not already a proof of the stated construction.
2. Specify who recognizes the end sentinel. The text says the iterator decodes it, whereas the untrusted evaluator ordinarily lacks the decoder.
3. Restrict unlinkability to an explicit observer. An evaluator that computes `k_(i+1)` from visible `k_i` and `y_i` knows that relation. Calling its keys unrelated to that evaluator is unsupported even with distinct payloads.
4. Repair the per-element bound and compare a working implementation with a simple encrypted linked-list/opaque-pointer baseline under the **same** allowed leakage. No ORAM guarantee need be imposed.

**Rating 2/5, medium-low confidence:** a possible scoped construction contribution remains, but correctness and model gaps defeat a present publication recommendation. Do not mint a separate paper merely for the dispatch analogy; merge exposition into the framework until the construction earns an independent result.

## Cipher Program Construction

### Key question and takeaway

Where should a normal expression graph be cut into cipher maps, and what becomes of branches and loops? This is a useful implementation agenda. The local manuscript is an approximately eight-page **scaffold/working draft**, not a completed compiler paper.

### Cited findings

`papers/cipher-program-construction/paper/main.tex` and `.papermill/state.md` describe upward propagation of ciphering, cut points, fused versus separate maps, evaluating both branches, and fixed-shape bounded loops. State lines 67–73 explicitly concede that the structural laws are shared with existing secure-computation and constant-time work. Commit `6f79b78` creates the companion on June 3; `a571815` had introduced the program-construction material into algebraic types on April 8.

The primary [ObliVM paper](https://www.cs.umd.edu/~elaine/docs/oblivm.pdf) supplies both an implemented programming framework and the earlier both-branches/public-loop-bound pattern. The later [Lambda Obliv work](https://arxiv.org/abs/1711.09305v5) shows why probabilistic correlation needs stronger analysis than ordinary syntactic control-flow restrictions. Different trust and leakage models prevent a direct performance ranking without a matched benchmark.

### Inferences and missing ingredients

The plausible new question is an optimization problem over cut placement with **proved semantics, explicit allowed leakage, table size/build cost and evaluation cost**. Define that problem, obtain a tractability/complexity result or useful algorithm, and evaluate a working compiler against manual/fused/decomposed choices. The present orbit budget cannot be used as the security objective until repaired. Scope “fixed computation graph” claims to the restricted language; do not promote them into a universal impossibility for all secure protocols.

**Rating 2/5, medium-high confidence.** Keep this material as a chapter or software design document. A new algorithm could justify a paper; folklore compilation rules alone do not.

## Cipher Rekeying via Closures

### Key question and takeaway

A trusted builder knowing both encoders makes a finite translation table; an untrusted evaluator can then convert one encoding to another without doing a fresh trusted decode. The correctness diagram is useful, but the central chain confidentiality guarantee counts the number of observed ciphertexts rather than the possible observed transcripts.

### Cited findings

`papers/cipher-rekeying/paper/main.tex`: construction `def:rekeying-cipher-map` at 459; soundness at 479; explicit enumeration/decoding/re-encoding by the builder at 500; chain theorem `thm:chain-bound` at 704; randomized representation proposition at 819; forward-secrecy discussion at 917. `.papermill/state.md:71` records April 12 as the paper start. `.archive/algebraic_cipher_types-legacy/ARCHIVED.md` identifies `cipher_value_older.hpp:40–67` as the earlier sketch.

Untrusted conversion between key domains is already the subject of [Blaze, Bleumer and Strauss, *Divertible Protocols and Atomic Proxy Cryptography*](https://doi.org/10.1007/BFb0054122) (EUROCRYPT 1998). Match the stronger cryptographic adversary, key-generation and collusion properties before claiming either equivalence or an advantage. Here the trusted builder enumerates the latent domain and knows both secrets; a finite table with that setup is not by itself a new general proxy-re-encryption method.

Local `CITATION.cff:12` records **10.5281/zenodo.20607283**, released 2026-06-09; the author hub still lists rekeying in preparation with a DOI. Deposited does not mean refereed. A latest deposit-file comparison remains unchecked because the landing page could not be retrieved.

### Inferences and missing ingredients

- Counterexample D refutes `H(X | {c0,c1}) >= H(X)-1` under the stated distinct-secret construction. The missing joint key/encoding assumptions cannot be supplied by merely asserting a two-element orbit.
- The randomized proposition establishes only `I(k;k' | x)=0` for independently sampled representation indices. That does not establish latent-value unlinkability, hide a pairing directly observed by the evaluator, or repair the chain theorem.
- Forward secrecy requires a precise compromise/erasure model. An untrusted party can retain a formerly public translation table; deleting the trusted copy does not erase the adversary's copy. The paragraph's assumption that those tables were deleted must include and justify adversarial nonretention.
- Natural commutation should specify exact versus approximate correctness and representation equivalence, and count all table construction/storage costs.

**Rating 2/5, medium confidence.** Worth retaining as a construction/use case; not ready to promote as a new confidentiality theorem. A sound result under a useful independently sampled key model could alter the recommendation.

## A Quantitative Security Model for Trapdoor Computing

### Key question and takeaway

This paper attempts to collect marginal distribution shape, passive joint recovery and active evaluation into one quantitative security specification. A common observer model is necessary infrastructure. The local paper explicitly says it proves no new leakage bound, and its claimed composition still excludes the difficult passive joint component.

### Cited findings

`papers/cipher-security-model/paper/main.tex:90` identifies the definition as the contribution; `def:view` at 115 grants an unbounded adversary the whole table, query tokens, outputs and available operations. `prop:composition` at 267 treats correctness, per-token marginal nonuniformity and reachability; lines 305–319 explicitly leave a full composition law for component (C) open. The June 18 review records earlier serious errors and fixes; the June 21 commit narrows composition. The abstract/conclusion still overstate the scope by saying the security tuple composes.

[Boldyreva, Gui and Warinschi, *Understanding Leakage in Searchable Encryption: a Quantitative Approach*](https://petsymposium.org/popets/2024/popets-2024-0127.php), PoPETs 2024(4), 503–524, is a direct primary comparison for quantitative leakage analysis of encrypted search and its relationship to standard security. **The local bibliography misattributes this exact article to Falzon/Markatou** (`paper/references.bib:63–68`). [Bordenabe, McIver, Morgan and Rabehaja, *Compositional security and collateral leakage*](https://arxiv.org/abs/1604.04983) directly treats correlations with surrounding secret state. Neither paper is replaced by renaming three quantities a security tuple.

### Inferences and missing ingredients

Define one joint experiment containing secrets, tables, keys, representations, auxiliary knowledge and adaptive observations. Specify which quantities are conditioned on. Distributional flatness is an observable-stream statistic; it is not itself a bound on mutual information with a secret. Apply the source-model repair consistently across all three components. Counterexample A defeats reachability as a stand-in for the alphabet of this full view. Distinguish worst-case multinomial estimation rates from identifiable recovery of a particular unknown latent law. Then either prove a genuinely useful composition theorem or explicitly present this as a specification chapter, not a new security result.

**Rating 2/5, medium confidence** for the synthesis, with substantial correctness work outstanding. This assessment does not reject QIF or require negligible cryptographic leakage; it asks for a valid channel and bound within the intended QIF model.

## Trapdoor Computing: Computing on Opaque Encodings

### Key question and takeaway

This June 18 position draft is an accessible front door to the research program: trusted encoders/decoders, untrusted total functions, approximate answers, and a map of the papers. It currently offers no independent new theorem or method.

### Cited findings

`papers/trapdoor-paradigm/paper/main.tex:102` says four structural properties guarantee four things the adversary cannot do. The June 18 shared review in `papers/cipher-security-model/REVIEW-2026-06-18.md` regards the framing as close to submission, but that assessment does not supply missing implications. The [public research hub](https://metafunctor.com/research/trapdoor-computing/) identifies June 2023 Boolean-trapdoor and February 2024 entropy-map antecedents. Those establish a research lineage, not a 2023 date for this 2026 manuscript.

### Inferences and missing ingredients

Rewrite the “four cannots” as conditional claims with actual supporting assumptions. Totality removes an exception channel; it does not equate the distributions of real and filler queries. Marginal uniformity does not hide a tag (counterexample B). A nonzero average error rate does not prevent the evaluator knowing some outputs are correct: a system can be exact on one public input class and err only on another. Hash one-wayness alone does not specify resistance to low-entropy dictionary guesses or auxiliary information. These are implication gaps, not demands for ORAM.

Explain how this model relates to existing leakage-aware structured encryption without a false dichotomy between quantitative analysis and cryptographic security. The PoPETs 2024 work above explicitly studies their relationship.

**Rating 1/5, high confidence as a standalone research result.** Its exposition may be valuable. Fold it into the book/core paper; consider a position venue only with an honest thesis, concrete evidence and a defensible intended audience.

## Small counterexamples and precise scope

### A. Orbit size does not bound a labeled evaluator transcript

Let `X=(x0,x1,x2,x3)` be uniform on `F2^4`, let the secret `P` be a uniformly random permutation of those 16 words, and encode `C=P(X)`. For `j=1,2,3`, provision the total exact operation

`f_j(x) = x XOR (x_j e0)`, and `F_j = P ∘ f_j ∘ P^{-1}`.

Each `f_j` is an involution, so every map preserves a uniform input distribution. Correctness is exact, each encoded marginal is uniform, and there are no out-of-domain inputs. All operations either fix a value or swap it with its partner differing only in coordinate 0. Thus every realized orbit has size at most two.

Nevertheless `1{F_j(C) != C} = x_j`. Three labeled probe results disclose three bits. `H(X | C,F_1,F_2,F_3) = 1`: the remaining orientation bit is hidden by the random secret permutation. Hence the full-view leakage is 3 bits, greater than `log2(2)=1`. The observer still cannot fully decode the value; the example does not depend on giving it the secret encoding. Known operation semantics are the same kind of auxiliary knowledge used when calling an operation AND or NOT.

This does **not** refute the elementary theorem that an observation with one common fixed alphabet of size M leaks at most log M bits. It refutes replacing that alphabet with the size of a pointwise orbit and calling the result a full active-adversary guarantee. The construction-independent presentation does not exclude secret permutations; restricting to a specific hash construction would require a new proof for that restriction. The monograph assessment agent independently checked this finite mathematical counterexample. It is not a machine-checked proof or external peer review.

### B. A uniform marginal can expose the tag

Take a uniform latent pair `(T,B)` of bits and a secret uniform bit `K`. Encode `(T,B)` as `(T,B XOR K)`, with `A={0}×{0,1}` and `B_type={1}×{0,1}` the two variants. The pooled token distribution is perfectly uniform (`delta=0`), and the second component remains hidden without `K`, but the first token bit reveals the sum tag exactly. Identity evaluation is total and exactly correct.

This refutes the sum proof's inference from pooled representation uniformity to tag hiding. It does **not** refute the valid statement that a correct visible selector violates an independently assumed tag-hiding property. Analogously, uniformity alone cannot establish the product proposition's pairwise indistinguishability.

### C. Repeated cipher payloads break the written XOR list

Attempt to store `[a,a,b]` with `b != a`. The written recurrence forces `k1=k0 XOR h(a)` and `k2=k1 XOR h(a)=k0`. Determinism gives `y2=fhat(k2)=fhat(k0)=a`, contradicting the requested third value `b`. This works for every hash, including a random oracle, without a hash collision. The construction allows lists of cipher values and states no distinct-occurrence precondition. Placing an early sentinel avoids looping by truncating the requested data; it does not implement that list. Distinct randomized encodings for repeated latent values are a possible changed design, not a repair already established in this manuscript.

### D. Two rekeyed ciphertexts can reveal more than one bit

Let `X,K` be independent uniform two-bit vectors. Choose the invertible binary matrix `A=[[0,1],[1,1]]`; `I+A` is also invertible. Use distinct secret identifiers `s0=(K,0)` and `s1=(K,1)`, with encodings `enc0(x)=x XOR K` and `enc1(x)=A x XOR K`. Their decoders invert these maps. Each encoding separately is perfectly hiding over K, and for each fixed secret and uniform X its token distribution is uniform. The trusted builder can construct the total exact translation

`r(c)=A c XOR (A+I)K`.

For one rekeying, the written adversary view is `{c0,c1}`. Even this unordered pair reveals `c0 XOR c1=(I+A)X`, hence all two bits of X. The theorem predicts residual entropy at least `2-log2(2)=1`, but it is zero.

The current definition requires **distinct**, not independent, secrets; the example therefore meets that written requirement. It does not establish failure under an additional independent-random-permutation key model. Such a strengthened useful model needs its own proof; cardinality of the two-element observed set is insufficient. The generic soundness construction survives this counterexample; its universal chain-confidentiality inference does not.

## Publication priority and remaining gaps

The family has a common dependency: a well-defined observer and valid channel-level leakage statements. Repair that once, then propagate explicit amendments through algebraic types, closures, rekeying, security-model and the monograph. Avoid investing in six parallel submissions on the same currently unsupported bound. The best near-term salvage is the valid constructor/dispatch analysis and carefully delimited experimental behavior; the strongest new direction would be a useful compositional analysis or evaluated cut-placement algorithm.

This review did not check every historical remote revision or the exact latest Zenodo files, independently rerun old experiments, or prove the restricted-hash versions of the disputed claims. A DOI and favorable internal AI reviews are publication/provenance evidence, not evidence of refereeing or correctness. The existing author corpus deserves accurate attribution; overlapping program papers should be consolidated unless each acquires a distinct, sound result.
