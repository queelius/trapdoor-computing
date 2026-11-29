# Audited contribution ledger

Review date: 2026-10-15, including the first systematic exploration cycle from `8e5249e`. [program.json](program.json) is the structured source of truth: each claim records assumptions, evidence, source IDs, origin, novelty status and next check. A local result is not automatically original. Audit derivations are distinct from claims already in Alexander Towell's source material.

There are **100 tracked claims**: 15 prior-art entries, 51 local results/models, 25 invalid or underspecified claims, 4 unresolved novelty candidates and 5 proposed extensions. Only three research directions are selected. “Invalid” applies to the stated scope or cited evidence, not every restricted version.

The completed [first exploration cycle](exploration/README.md) adds polynomial
exact inverse synthesis and a graph-constrained approximation reduction to a
[new six-page research revision](papers/canonical-prefix/revision-2026-10-15/README.md).
The generic compiler candidate reduces to existing semantics/assignment.
[Versioned provenance](exploration/provenance.md), [primary comparisons](exploration/problem-map.md),
and [independent reviews](exploration/validation.md) retain unresolved priority.
The original inverse proposal and compiler assessment are preserved in the
structured claim history.

The earlier bounded [publication pass](publication-decision.md) packages the existing
`canonical-free-label` and `fixed-label-obstruction` results into one
[local theorem note](papers/canonical-prefix/README.md). That earlier pass added no scientific claim
or experimental family; the separately activated October 15 cycle does. Its [claim-to-evidence map](papers/canonical-prefix/claims.json)
and [fresh primary comparison](reviews/2026-10-14-paper-prior-art.md) preserve
unresolved priority. The coupled native Fourier bound is an application of
published general identities, and its negative cost comparison remains explicit.

The [source catalog](sources.json) contains 94 records at varying inspection depth. This targeted audit is not a novelty clearance. The latest [allocation dossier](dossiers/construction-aware-allocation.md) reports a finite native tradeoff: three of six improvements over repaired uniform meet 1/64; none over the best other baseline meets that margin. Generic ideal allocation reduces to established resource optimization. The prior [fixed-geometry](dossiers/fixed-geometry.md), [native-law](dossiers/native-law-deletion.md) and [deletion-design](dossiers/deletion-design.md) results remain intact.

## Established prior art

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `hidden-mixtures` | Hidden-world joint laws must be mixed before computing inference metrics. | [Record](../framework/src/trapdoor_framework/ensembles.py) |
| `homophonic-allocation` | Probability-proportional homophone multiplicities flatten symbol marginals under uniform within-class sampling. | [Record](../formalism/cipher-map-formalism.md) |
| `marginal-entropy-secrecy` | A high output entropy or uniform token marginal alone does not imply low information about the latent secret. | [Record](../framework/tests/test_analysis.py) |
| `refresh-retained-knowledge` | Appending observations cannot reduce information or expected optimal guessing about a fixed secret for an observer retaining history. | [Record](theory-notes.md) |
| `coding-marginals` | Dual-distance coordinate-uniformity claims require the uniform codeword law; support containment is insufficient. | [Record](theory-notes.md) |
| `capped-allocation` | The balanced-prior continuous homogeneous allocation relaxation is solved by descending-cap greedy majorization. | [Record](reviews/2026-10-13-distribution.md) |
| `finite-acceptance-design` | The generic positive finite-region problem with an ideal product build constraint is a finite multiple-choice resource-allocation problem; the tested binary specialization has an elementary exact candidate algorithm. | [Record](derivations/construction-aware-allocation.md) |
| `joint-estimation-rate` | Labeled multinomial estimation rates apply after observations identify the target labels or the target is explicitly quotiented by permutations. | [Record](reviews/2026-10-13-distribution.md) |
| `approximate-map-space` | Entropy plus membership costs and distortion-dependent variants have close prior art in Bloom maps and rate-distortion coding. | [Record](reviews/2026-10-13-foundations.md) |
| `attack-forecasting-precursor` | Attack-threshold forecasting and bootstrap appear in the author's published 2016 work; later archived forecasts are not a new generic idea. | [Record](reviews/2026-10-13-history.md) |
| `fixed-subspace-transversal` | With every obligatory row fiber nonempty, selecting representatives spanning a supplied subspace is exactly the Rado–Perfect partial-transversal / linear-partition matroid-intersection problem. | [Record](derivations/fixed-label-feasibility.md) |
| `small-bias-fourier-tv` | Nontrivial output parity biases bound TV from a uniform binary span by one half their Euclidean norm; affine indicator Fourier expansions give decoder-specific refinements. | [Record](reviews/2026-10-13-native-law-prior-art.md) |
| `reusable-affine-fourier-evaluation` | Bit-sliced parity evaluation, affine-indicator Fourier expansion and signed aggregation provide standard reusable evaluation of finite linear-query laws; coefficient caching or the Fourier inequality alone is not a new contribution. | [Record](reviews/2026-10-13-fixed-geometry-prior-art.md) |
| `contract-aware-compiler` | For a bounded finite program retaining the full joint build/representation/history state, contract checking is established kernel semantics; optimizing over the same legality and cost tables is ordinary constrained assignment. | [Record](exploration/composition-prior-art.md) |
| `prefix-synchronized-branching` | Successive uniform linear prefix projections extend by a fair independent bit or the graph of a linear functional, synchronously across all reachable prefixes. | [Record](exploration/prefix-prior-art.md) |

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
| `deletion-occupancy` | Worst decoded-law TV after at most t indexed deletions equals the maximum loss of a subspace W of required U with at most t selected row positions outside W. | [Record](derivations/deletion-design.md) |
| `maximal-bad-subspace-cover` | A TV threshold is equivalent to placing at least t+1 selected rows outside each inclusion-maximal subspace whose loss exceeds the threshold, plus independent baseline spanning constraints. | [Record](derivations/deletion-design.md) |
| `capped-multiplicity-design` | Capping each nonzero-vector multiplicity at t+1 gives an exact fixed-U design DP with at most (t+2)^(2^d-1) states per layer, fixed-parameter tractable in binary rank d and deletion budget t for explicit slots. | [Record](derivations/deletion-design.md) |
| `repeated-label-weight-reduction` | For repeated 1-leading rows with singleton zero-branch leaves, the entire deletion-severity curve before total deletion is one half of the ordinary generalized-weight rank-loss curve; total deletion has loss 1-2^(-d). | [Record](derivations/deletion-design.md) |
| `restricted-zero-loss-hardness` | A polynomial-size comb decoder with singleton affine slots reduces binary minimum-distance decision to existence of a law-changing deletion; fixed-store zero-loss verification is coNP-complete. | [Record](derivations/deletion-design.md) |
| `logical-rebuild-span-correspondence` | For successful nonempty pinned Ribbon rebuilds, the physical solution-word span equals the surviving logical RHS-value span, but the actual native query law is not thereby uniform. | [Record](reviews/2026-10-13-deletion-native-mapping.md) |
| `native-compaction-law-mismatch` | A native-builder-derived 65-cell state can be compacted to an accepted 64-cell layout with unchanged rank-one span yet constant nonzero output; its decoded law has exact TV 1/2 from Uniform(span). | [Record](reviews/2026-10-13-deletion-native-mapping.md) |
| `native-deletion-model-transfer` | If actual pre/post-rebuild raw laws differ from their respective uniform-span laws by delta_0 and delta_E, actual decoded before/after TV differs from modeled deletion TV by at most delta_0+delta_E. | [Record](reviews/2026-10-13-deletion-native-mapping.md) |
| `rank-hierarchy-severity-gap` | Two legal fixed-U comb stores can have identical complete worst-rank-loss curves (hence identical generalized-weight hierarchies) and unequal worst decoded-TV curves; maximum-distance ties can contain different severities. | [Record](experiments/deletion-design/README.md) |
| `native-realized-parity-certificate` | For each successful rebuild, forced-window geometry g and needed conditional parity residual R bound each output bias by min(1,\|g\|+R); raw, mixed and decoder bounds transfer simultaneously over a declared finite deletion family. | [Record](derivations/native-law-deletion.md) |
| `native-sparse-exposed-masks` | The pinned zero-free-cell builder emits at most n nonzero physical words for n logical rows, so every exposed 63-bit tail parity mask has weight at most min(n,63). | [Record](derivations/native-law-deletion.md) |
| `native-shared-hash-coefficient-obstruction` | Even under an ideal uniform 64-bit fingerprint, the pinned shared start/tail mapper cannot supply independent uniform 63-bit tails for start laws of entropy greater than one; conditional support gives an explicit coefficient-TV obstruction. | [Record](reviews/2026-10-13-native-law-prior-art.md) |
| `native-one-row-pivot-law` | In a 65-cell one-row native build, a nonzero pivot at 0 gives Pr(Y=v)=p0, whereas a pivot at 1 gives p1+p0(1-beta0(bit1))/2; the same logical span can therefore support different actual query laws. | [Record](derivations/native-law-deletion.md) |
| `native-logical-deletion-mismatch` | The complete 266-state native study has 260 successful deletion comparisons with zero ideal span loss, yet actual decoded loss reaches 27307/65536 on a short fixture and 8373/32768 on a concentrated fixture. | [Record](experiments/native-law-deletion/README.md) |
| `native-diffuse-deletion-certificate` | For the two diffuse 64-row fixtures, exact delta0+deltaE is at most 1371/32768 and 453/8192 over every single deletion; structural raw/decoder certificates have maxima about 0.129 and 0.132 and miss the predeclared 1/8 target on two deletions each. | [Record](experiments/native-law-deletion/results.json) |
| `coupled-decoder-deletion-certificate` | Under a common query mapper, subtracting canonical affine-prefix coefficients before taking absolute values yields a valid decoded deletion prediction-error certificate; the complete-partition subset-event form is no looser than its leafwise form. | [Record](derivations/fixed-geometry-certificates.md) |
| `zero-free-deletion-difference-rank` | For successful fixed-mapper zero-free canonical rebuilds, deleting t indexed coefficient equations changes physical words within the span of at most t original freed-pivot words; unchanged coefficient rank implies identical words. | [Record](derivations/fixed-geometry-certificates.md) |
| `fixed-geometry-native-control` | All 256 genuine fixed192 single-deletion controls meet the 1/8 criterion with coupled certificate B, whose maximum is 8343/131072; actual prediction error is at most 365/16384. Separate-artifact A certifies none. All 128 default concentrated comparisons actually violate 1/8. | [Record](dossiers/fixed-geometry.md) |
| `fixed-geometry-matched-cost` | Under matched coefficient-bank reuse, the implemented B certificate has no measured cost advantage: 256 warm deletions take about 14.55 s versus 4.77 s for exact Fourier and 0.861 s for native lookup/aggregation. Their nonzero parity union is identical on fixed192. | [Record](experiments/fixed-geometry/results-benchmarks.json) |
| `binary-budget-six-candidates` | For positive binary region sizes under the ideal product-success floor, at most six endpoint/transition-adjacent candidates contain an exact Bayes optimum after O(log E) exact big-integer comparisons. | [Record](derivations/construction-aware-allocation.md) |
| `finite-seed-bank-cost-risk` | Uniform seed-bank sampling with replacement and a cap yields uniform successful seeds conditional on success, exact truncated-geometric work, and a mean fixed-artifact objective computable from all ordered successful seed pairs including equal indices. | [Record](derivations/construction-aware-allocation.md) |
| `native-allocation-finite-tradeoff` | In the six frozen binary construction/scenario cases, native allocation improves mean fixed-pair Bayes accuracy by at least 1/64 over repaired uniform in three cases under the same actual seed-success floor and 32-byte pair format. | [Record](dossiers/construction-aware-allocation.md) |
| `native-allocation-competitive-gap` | None of the six frozen native optima improves on the strongest other repaired baseline by the 1/64 effect threshold; small positive gaps occur, but the full query-side oracle has no demonstrated practical efficiency advantage. | [Record](dossiers/construction-aware-allocation.md) |
| `canonical-free-label` | Every complete all-valid prefix-decoded uniform-subspace law has a canonical-generator realization; the minimum generator count is minus log2 of its smallest positive mass. | [Record](derivations/canonical-realizability.md) |
| `inverse-prefix-synthesis` | An exact rational law on distinct leaves of an explicit complete binary prefix tree is realizable iff every active level has uniformly fair splits or consistent linear deterministic choices. Gaussian elimination constructs a minimum-rank source without backtracking. | [Record](exploration/prefix-prior-art.md) |
| `inverse-canonical-synthesis` | Composing exact inverse synthesis with decoder-adapted canonicalization constructs a minimum-size canonical generator set in polynomial time from a feasible target law alone. | [Record](exploration/prefix-prior-art.md) |
| `graph-prefix-approximation-hardness` | TV nearest-law decision is NP-complete for sources U_h={(x,h dot x)} and explicit complete trees of maximum depth k+1. A biased trie preserves nearest-codeword Hamming distance by a positive affine objective identity, including repeated and zero columns. | [Record](exploration/prefix-prior-art.md) |
| `entropy-map-prefix-precursor` | The preserved entropy-map.Rmd already contains multiple prefix codewords per logical output, asymmetric loss and global/bucket seed search; it does not state the current linear-source canonical or inverse theorem. | [Record](exploration/provenance.md) |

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
| `span-coverage-submodularity-shortcut` | Ordinary submodular set-coverage algorithms do not automatically apply to decoder leaves reached by a linear span: XOR combinations create new hits and violate submodularity in a two-dimensional counterexample. | [Record](reviews/2026-10-13-deletion-design-prior-art.md) |
| `fixed-geometry-implies-small-loss` | Fixed geometry, equal output spans and rank-one word differences alone do not ensure small decoded deletion loss: a nested zero-free linear-system deletion has prediction error one. | [Record](reviews/fixed-geometry-independent-math.json) |
| `independent-builds-native-product` | Independent successful builds do not imply product nonmember outputs on a common query key or justify scoring an averaged channel as fixed-artifact risk; same-key heterogeneity and visible build choice are separate obstructions. | [Record](derivations/construction-aware-allocation.md) |
| `allocation-transfer-budget` | An ideal or unmodified-mode allocation need not preserve the actual build budget after a biased-output change: transferred cuts 128 and 140 have success 1/64 instead of the required 1/16 and each produce 20 failures in 128 capped builds. | [Record](dossiers/construction-aware-allocation.md) |
| `unrestricted-approximation-hardness-transfer` | The graph-constrained hardness result does not prove hardness over all source ranks: a uniform two-bit law is exact at rank2 while every rank1 graph has TV1/2. | [Record](experiments/inverse-prefix/test_inverse.py) |
| `finite-prefix-entropy-equality` | The older exact expected-code-length equals Shannon entropy assertion is unjustified for general finite prefix codes; it also cannot substitute for fixed linear-source rank k. | [Record](exploration/provenance.md) |

## Unresolved novelty candidates

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `typed-structure-symmetry` | The appropriate automorphism action may characterize posterior candidates for several typed public operations and query tuples. | [Record](theory-notes.md) |
| `native-frequency-law` | A prospective construction-specific deletion-uniform certificate may be possible using stable query geometry and reusable bounds on exposed parity masks; the current exhaustive certificate does not establish this. | [Record](dossiers/native-law-deletion.md) |
| `state-compression` | A state abstraction preserving future observations and decoded correctness could make exact analysis scale for useful construction families. | [Record](experiments/composition-errors/README.md) |
| `quantitative-deletion-design` | Find a useful structural or scalable improvement for choice-dependent positive deletion severity beyond the exact finite subspace formulation and capped-multiplicity DP, under a required U and affine representative constraints. | [Record](derivations/fixed-label-feasibility.md) |

## Proposed extensions

| Claim | Assessment | Evidence |
| --- | --- | --- |
| `adaptive-retuning` | Jointly optimize source drift, legacy validity, update cost and retained public histories. | [Record](reviews/2026-10-13-distribution.md) |
| `distortion-allocation` | Choose acceptance regions to optimize finite bounded-error seed search rather than exact-correctness success. | [Record](reviews/2026-10-13-foundations.md) |
| `rank-aware-utility` | Measure top-k/rank loss separately from exact-value and membership errors in approximate retrieval. | [Record](reviews/2026-10-13-history.md) |
| `workload-materialization` | Select heterogeneous materialized subqueries under storage, fallback, rank-loss and declared-observer costs. | [Record](reviews/2026-10-13-history.md) |
| `coarsened-prefix-inverse` | For a fixed tree and fixed grouping of leaves into logical labels, characterize exact realizability and minimum source rank from only the grouped probability law. | [Record](exploration/next-goals.md) |

## Priority and novelty discipline

Free-label canonical realization and promised-realizable full-tail feasibility have constructive proofs; the latter specializes Rado–Perfect selection. Exact preservation thresholds reduce to projected code distance. Fixed-U occupancy/cut formulations and a capped-multiplicity DP are exact but have severe rank dependence. Equal-depth and repeated-coarse families reduce to generalized weights; singleton-fiber zero-loss hardness imports binary minimum-distance hardness. The bounded comparison finds no strict advantage over the best TV among maximum-distance stores.

Native rebuilds can have large decoded changes at zero ideal span loss. Fixed192 controls support useful coupled difference certificates for every tested deletion, without restoring individual uniformity. Matched exact Fourier and native evaluation are faster. These finite findings and standard inequalities do not establish a new foundation or a universal impossibility of useful certificates.

The allocation follow-up completes the planned construction gate. Exact native arithmetic, measured work and all 41 failures are independently reproduced. Known optimization explains the generic ideal problem; the exact native oracle has smaller positive improvements over the best other baseline, but none reaches the 1/64 margin. It has no demonstrated practical efficiency advantage. The `finite-acceptance-design` classification is narrowed to this known ideal core, with the former broad candidate retained in its structured history; broader native applications are not declared solved.

The generic compiler option is now eliminated under the matched finite contract.
Exact inverse synthesis has a reviewed constructive solution, while constrained
TV fitting inherits nearest-codeword hardness. These are additions to one paper,
not evidence of a new general foundation. The [next bounded goals](exploration/next-goals.md)
prioritize paper equivalence review, then grouped-label synthesis. Framework
expansion still requires a concrete reusable need.

Broad framework claims remain unsupported: marginal entropy is not secrecy, orbit size is not a general entropy bound, and totality does not guarantee hiding or safe composition. Manuscripts and archives remain preserved; corrections are recorded here rather than silently rewriting them.
