# Audited contribution ledger

Review date: 2026-10-13, including the fixed-label follow-up to `198228a`. [program.json](program.json) is the structured source of truth: each claim records assumptions, evidence, source IDs, origin, novelty status and next check. A local result is not automatically original. Audit derivations are distinct from claims already in Alexander Towell’s source material.

There are **64 tracked claims**: 10 prior-art entries, 24 local results/models, 19 invalid or underspecified claims, 6 unresolved novelty candidates and 5 proposed extensions. Some claims support the same direction; only three research directions are selected. “Invalid” applies to the stated scope or cited evidence, not every restricted version.

The [source catalog](sources.json) contains 69 records: 66 external research/software comparisons at varying inspection depth and three author-publication/provenance records. This targeted audit is not a novelty clearance. The [fixed-label derivation](derivations/fixed-label-feasibility.md), [exact study](experiments/fixed-label-codecs/README.md) and [matched prior-art review](reviews/2026-10-13-fixed-label-prior-art.md) close or narrow several earlier targets.

## Established prior art

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `hidden-mixtures` | Hidden-world joint laws must be mixed before computing inference metrics. | [Record](../framework/src/trapdoor_framework/ensembles.py) |
| `homophonic-allocation` | Probability-proportional homophone multiplicities flatten symbol marginals under uniform within-class sampling. | [Record](../formalism/cipher-map-formalism.md) |
| `marginal-entropy-secrecy` | A high output entropy or uniform token marginal alone does not imply low information about the latent secret. | [Record](../framework/tests/test_analysis.py) |
| `refresh-retained-knowledge` | Appending observations cannot reduce information or expected optimal guessing about a fixed secret for an observer retaining history. | [Record](theory-notes.md) |
| `coding-marginals` | Dual-distance coordinate-uniformity claims require the uniform codeword law; support containment is insufficient. | [Record](theory-notes.md) |
| `capped-allocation` | The balanced-prior continuous homogeneous allocation relaxation is solved by descending-cap greedy majorization. | [Record](reviews/2026-10-13-distribution.md) |
| `joint-estimation-rate` | Labeled multinomial estimation rates apply after observations identify the target labels or the target is explicitly quotiented by permutations. | [Record](reviews/2026-10-13-distribution.md) |
| `approximate-map-space` | Entropy plus membership costs and distortion-dependent variants have close prior art in Bloom maps and rate-distortion coding. | [Record](reviews/2026-10-13-foundations.md) |
| `attack-forecasting-precursor` | Attack-threshold forecasting and bootstrap appear in the author's published 2016 work; later archived forecasts are not a new generic idea. | [Record](reviews/2026-10-13-history.md) |
| `fixed-subspace-transversal` | With every obligatory row fiber nonempty, selecting representatives spanning a supplied subspace is exactly the Rado–Perfect partial-transversal / linear-partition matroid-intersection problem. | [Record](derivations/fixed-label-feasibility.md) |

## Local conditional results and audit lemmas

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `artifact-order` | Lexicographic latent training-row order can disclose the full input codebook through the public ordered reference mapping. | [Record](../framework/src/trapdoor_framework/training.py) |
| `fiber-size-posterior` | For one fully published order-free function table under independent uniform input/output permutations, the posterior is the prior restricted to the observed fiber-size class. | [Record](theory-notes.md) |
| `history-correlation` | Individually private epoch ciphertexts with fresh representation indices can jointly reveal a secret under correlated codecs. | [Record](theory-notes.md) |
| `ribbon-span-containment` | The pinned zero-free-variable builder keeps raw outputs within the span of programmed values/physical stored words; this does not establish every nonmember output or its probability. | [Record](../papers/codec-controlled-retrieval/paper/codec_retrieval.tex) |
| `uniform-span-model` | The codec mass formula based on Uniform(W) is conditional on that output law; actual band support alone does not imply it. | [Record](../papers/codec-controlled-retrieval/paper/codec_retrieval.tex) |
| `window-affine-law` | Artificial fair tail coefficients produce a local affine-coset law; start-weighted mixtures admit rank and parity diagnostics. | [Record](theory-notes.md) |
| `graded-realizability` | The graded law theorem parametrizes uniform-span laws; for a promised realizable distinct-prefix law, unrestricted fixed-label feasibility reduces to explicit depth-rank tests. Arbitrary-target inverse realizability remains separate. | [Record](../papers/codec-controlled-retrieval/paper/codec_retrieval.tex) |
| `graded-robustness` | For nested spans and distinct affine decoder cells, TV is baseline mass of newly missed classes. For distinct prefix leaves, the first positive-loss deletion threshold is deepest-hit projected cogirth; positive severity retains affine-region information. | [Record](../papers/codec-controlled-retrieval/paper/codec_retrieval.tex) |
| `affine-full-support` | A linear subspace hitting every cell of a complete affine-subspace partition realizes each ambient cell share under its uniform law. | [Record](theory-notes.md) |
| `robust-representative-support` | For a complete prefix codec, full Kraft-law control under every representative choice is equivalent to blocking every nonzero annihilating hyperplane by a stored affine class. | [Record](theory-notes.md) |
| `canonical-free-label` | Every complete all-valid prefix-decoded uniform-subspace law has a canonical-generator realization; the minimum generator count is minus log2 of its smallest positive mass. | [Record](derivations/canonical-realizability.md) |
| `fixed-label-obstruction` | Canonicalization can change the law when the stored labels are fixed; two rows and three leaves suffice. | [Record](derivations/canonical-realizability.md) |
| `bayes-membership-risk` | Optimal decoded-tuple membership accuracy is 1 minus the sum of min(pi*p_y,(1-pi)*product_i alpha_i(y)). | [Record](reviews/2026-10-13-distribution.md) |
| `private-decoder-identifiability` | Identical public maps and all token histories can correspond to latent MI 0 or 1 under different private decoders. | [Record](reviews/2026-10-13-distribution.md) |
| `legacy-token-retention` | Preserving all previously emitted representatives in an explicit-key map can require sum_x max_s K_s(x) accepted keys. | [Record](reviews/2026-10-13-distribution.md) |
| `bucket-surprisal` | Fixed bucket sizes have partition-invariant product success probability but different total expected search work. | [Record](reviews/2026-10-13-foundations.md) |
| `selector-leakage` | Observable correct handler choice supplies a tag estimator and an elementary information lower bound. | [Record](reviews/2026-10-13-types.md) |
| `phrase-semantic-floor` | Approximate biword phrase retrieval has false-positive law E[epsilon^R \| phrase absent] and a nonzero semantic floor when R=0. | [Record](reviews/2026-10-13-history.md) |
| `fixed-prefix-label-criterion` | For a known realizable distinct-prefix law, full-tail prescribed-label feasibility is equivalent to positive stored-label masses, enough rows for the minimum rank, and one explicit prefix-rank inequality per stored depth. | [Record](derivations/fixed-label-feasibility.md) |
| `deepest-hit-preservation` | Under nested row spans, a distinct-prefix law is preserved exactly iff projected rank at the deepest originally hit leaf is preserved; first positive-loss deletion count is the corresponding code minimum distance/cogirth. | [Record](derivations/fixed-label-feasibility.md) |
| `feasibility-compression-robustness` | Rank-preserving actual-point compression of an affine fiber can preserve fixed-label feasibility yet worsen optimal one-deletion TV from zero to one quarter. | [Record](derivations/fixed-label-feasibility.md) |
| `prefix-rank-loss-severity` | Even the entire surviving prefix-rank profile and deletion count do not determine nonzero decoded-law TV: a single depth-three store gives losses one quarter and three eighths. | [Record](derivations/fixed-label-feasibility.md) |
| `repeated-label-single-erasure` | For all rows in leaf 1 and singleton zero-leading leaves at dimension d, the full-space law survives every single deletion with minimum row count d+1 for odd d and d+2 for even d. | [Record](derivations/fixed-label-feasibility.md) |
| `restricted-deletion-pareto` | The one-free-tail-bit policy has a depth-four fixed-label/fixed-law group whose Pareto profiles cross: one-deletion optimum and two-deletion optimum require different stores. | [Record](experiments/fixed-label-codecs/README.md) |

## Invalid, underspecified or unsupported claims

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `orbit-cardinality-bound` | The number of words in one orbit/history cannot generically replace the number of possible views in an entropy bound. | [Record](theory-notes.md) |
| `randomized-codec-boundary` | Correction8 establishes full support as sufficient, not necessary; saturation alone is insufficient and stale lower-ledger wording remains. | [Record](../papers/codec-controlled-retrieval/FINDINGS.md) |
| `independent-error-product` | The product-of-success expression needs conditional local bounds and is not generally an exact final-error identity because errors can cancel. | [Record](../framework/tests/test_analysis.py) |
| `not-operation-scope` | Approximate-NOT limitations must be scoped to their representation/operation construction, not all opaque computation. | [Record](../CLAUDE.md) |
| `trusted-decoder-attack` | The realized recovery experiment invokes trusted seeds and decoders and therefore does not validate the described untrusted latent-recovery attack. | [Record](reviews/2026-10-13-distribution.md) |
| `universal-validation-cost` | A full-alphabet empirical-estimation bound does not imply a universal sample lower bound for testing or trusted structured validation. | [Record](reviews/2026-10-13-distribution.md) |
| `filler-budget-normalization` | Per-observation Fisher dilution does not imply the same variance multiplier when the number of real queries is fixed and bandwidth expands. | [Record](reviews/2026-10-13-distribution.md) |
| `seed-length-equality` | Geometric-search expected bit length, entropy and logarithm of mean index are distinct; all binary strings are not a prefix-free seed code. | [Record](reviews/2026-10-13-foundations.md) |
| `dense-signature-error` | Dense signatures require averaging the nonlinear false-positive function over bucket occupancy; substituting mean occupancy can be far wrong. | [Record](reviews/2026-10-13-foundations.md) |
| `byte-sensitive-rekeying` | Decoded naturality does not justify moving rekeying through a byte-equality context. | [Record](reviews/2026-10-13-types.md) |
| `rekeyed-average-error` | A sound rekeying can concentrate mass on rare erroneous representatives, amplifying average downstream error from .01 to 1. | [Record](reviews/2026-10-13-types.md) |
| `inactive-branch-noise` | Totality alone does not make a mux ignore an invalid inactive arm outside its guaranteed input domain. | [Record](reviews/2026-10-13-types.md) |
| `universal-branch-work` | Selector leakage does not prove that every implementation must evaluate both branches or pay the full product table cost. | [Record](reviews/2026-10-13-types.md) |
| `xor-list-traversal` | XOR accumulator lists can cycle, lose order and merge equal-multiset prefixes; the untrusted traversal also needs a terminal test. | [Record](reviews/2026-10-13-types.md) |
| `higher-order-representation` | An evaluator is not automatically a fixed-width token; encoding all functions needs a representation budget and an apply operation. | [Record](reviews/2026-10-13-types.md) |
| `closure-enforcement` | A closure captures confidential state only when its execution environment protects that state; deletion cannot revoke retained copies. | [Record](reviews/2026-10-13-types.md) |
| `security-tuple-composition` | The claimed security tuple lacks a joint secret/channel experiment, relies on an invalid orbit bound and admits an open composition component. | [Record](reviews/2026-10-13-security.md) |
| `neighbor-positioning` | Approximate FHE and reusable garbling invalidate blanket exact-only and one-shot-only comparisons. | [Record](reviews/2026-10-13-security.md) |
| `archival-collision-binomial` | The number of keys participating in collisions is not generally binomial under ordinary uniform hashing. | [Record](reviews/2026-10-13-history.md) |

## Unresolved novelty candidates

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `typed-structure-symmetry` | The appropriate automorphism action may characterize posterior candidates for several typed public operations and query tuples. | [Record](theory-notes.md) |
| `native-frequency-law` | A useful bound on native-law deviation in terms of actual local geometry and class redundancy may extend current evidence. | [Record](../papers/codec-controlled-retrieval/FINDINGS.md) |
| `state-compression` | A state abstraction preserving future observations and decoded correctness could make exact analysis scale for useful construction families. | [Record](experiments/composition-errors/README.md) |
| `finite-acceptance-design` | Optimize Bayes membership risk over positive finite-width regions under an exact build-success constraint. | [Record](experiments/observer-design/README.md) |
| `contract-aware-compiler` | Synthesize/check finite cipher-map DAGs with representation, input-law, noise and declared-observation obligations. | [Record](dossiers/contract-compiler.md) |
| `quantitative-deletion-design` | For a required supplied subspace, prescribed labels and affine representative restrictions, choose spanning representatives minimizing the worst positive decoded-law TV under an indexed-row deletion budget. | [Record](derivations/fixed-label-feasibility.md) |

## Proposed extensions

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `inverse-prefix-synthesis` | For an arbitrary, unpromised probability vector on distinct prefix leaves, decide whether a linear-subspace realization exists and construct one; distinguish this from the solved conditional fixed-label tests. | [Record](derivations/canonical-realizability.md) |
| `adaptive-retuning` | Jointly optimize source drift, legacy validity, update cost and retained public histories. | [Record](reviews/2026-10-13-distribution.md) |
| `distortion-allocation` | Choose acceptance regions to optimize finite bounded-error seed search rather than exact-correctness success. | [Record](reviews/2026-10-13-foundations.md) |
| `rank-aware-utility` | Measure top-k/rank loss separately from exact-value and membership errors in approximate retrieval. | [Record](reviews/2026-10-13-history.md) |
| `workload-materialization` | Select heterogeneous materialized subqueries under storage, fallback, rank-loss and declared-observer costs. | [Record](reviews/2026-10-13-history.md) |

## Priority and novelty discipline

The constructive free-label canonical-realization lemma resolves a local gap using elementary linear algebra. The fixed-label follow-up now also characterizes full-tail feasibility for a known realizable target law: Rado–Perfect selection and nested prefix kernels give explicit tests. Exact law-preservation thresholds reduce to ordinary projected code distance. These useful results are not evidence of a new foundation for confidential computation. Historical priority for the particular specializations remains unestablished.

The narrower optimization target concerns **positive deletion severity** under explicit representative restrictions, with the required span specified. A representative-family compression can preserve feasibility and worsen robustness; equal surviving prefix ranks can hide different lost-leaf mass; one restricted policy has crossing deletion-budget optima. Those counterexamples identify necessary information and constraints, but do not establish a novel optimization algorithm. Unpromised inverse-law realizability remains a separate question.

The Bayes correction and continuous allocation relaxation remain useful elementary baselines. Potential doctoral contributions require a constrained result, operational cost/risk tradeoff or contract-aware compiler capability that survives matched prior-art and native-construction comparisons. Several broad framework claims remain unsupported: marginal entropy is not a secrecy definition, orbit size is not a general entropy bound, totality does not guarantee hiding or safe noise elimination, and trusted decoding is not an untrusted attack.
