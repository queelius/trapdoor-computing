# Fixed-subspace deletion-severity design: primary-source comparison

Review date: 2026-10-13. This is a selective fresh investigation, not an exhaustive priority search. The input is an explicit binary subspace `U`, indexed nonempty affine allowed fibers `S_i <= U` (affine subsets, not necessarily linear subspaces), a complete finite prefix tree with distinct leaf identities, and an explicit nonnegative integer deletion budget `t`. Select one legal vector in each slot, require their span to equal **the supplied U**, and minimize worst-case total variation under uniform sampling from the surviving logical span. This does not describe native Ribbon query sampling or physical storage.

**Assessment.** Existing fault-tolerant matroid bases cover unconstrained full-rank survival; generalized Hamming weights cover rank-loss thresholds; existing matroid interdiction principally optimizes remaining minimum-basis weight or rank. Those are exact reductions for special objectives, not a general solution to positive decoder-law severity with affine representative choices. A useful exact reformulation is geometric: the adversary selects a subspace with at most `t` stored positions outside it. Threshold design becomes a finite integer covering system over decoder-dependent bad subspaces. The formulation below is an independently checked application of the local deletion identity; no historical novelty is inferred.

Source records, including versions, access failures and reading depths, are in [deletion-design-source-records.json](deletion-design-source-records.json). Earlier feasibility attribution remains in [fixed-label-feasibility.md](../derivations/fixed-label-feasibility.md).

## 1. Matched assumptions

| Problem/source | Input and choices | Adversary/output | Exact overlap and boundary |
|---|---|---|---|
| This investigation | Explicit `F_2` basis; indexed affine fibers; one representative each; required `U`; distinct prefix leaves | At most `t` row positions; decoded-law TV | Positive loss includes the identities and baseline masses of jointly missed leaves. |
| [Bentert et al. 2025](https://arxiv.org/abs/2506.22010) | Enumerated oracle matroid; choose minimum-size subset | Full rank after every bounded deletion | Full-rank survival only; no fiber quotas or decoder objective. |
| [Bulk robustness](https://doi.org/10.1007/s10107-014-0760-6) | Weighted ground elements; select minimum cost; explicit failure-scenario list | Every listed residual set contains a basis | Arbitrary failure correlation is covered, but exponentially listing all bounded deletions changes input size. |
| [Joret–Vetta](https://arxiv.org/abs/1211.4853) | Fixed graphic/transversal/partition matroid | Minimum deletion count attaining a specified rank reduction | Evaluates a fixed object; rank alone need not determine decoder TV. |
| [Fomin et al.](https://arxiv.org/abs/1710.02300) | Represented regular matroid; selected columns cover terminal vectors | Space Cover; rank reduction via duality | Terminal **vectors** are different from affine cells hit by any member. Regularity is stricter than arbitrary binary representability. |
| [Weninger–Fukasawa](https://arxiv.org/abs/2407.14906) | Fixed oracle matroid; element weights and interdiction costs | Maximize remaining minimum-basis weight under a knapsack budget | Additive basis weights are different from leaf masses and survivor-span membership. |
| [Hausbrandt–Ruzika](https://arxiv.org/abs/2408.07546) | Fixed matroid; rational affine element weights in a real parameter | Exactly a fixed number of deletions; weight of optimal remaining basis | Polynomial statements fix the deletion count; the main finite-value setting excludes rank destruction. |
| [Ketkov–Prokopyev](https://arxiv.org/abs/2401.12010) | Leader and follower each constrained by a partition matroid | Bilevel weighted independent-set objective | Capacity constraints are adjacent structure, not an affine-fiber construction theorem. |
| [Generalized support weights](https://arxiv.org/abs/2406.13658) | A fixed linear code | Smallest coordinate set supporting an `s`-dimensional subcode | Exactly rank-loss thresholds for a generator-column store; no affine orientation information. |
| [Dunning–Robbins](https://doi.org/10.1016/S0019-9958(78)90492-8) | Fixed code, vary encoding of message positions | Unequal protection/separation | Importance-sensitive coding is established; its criterion is message recovery, not TV between two uniform-span pushforwards. |
| [Firer–Panek–Pinheiro](https://arxiv.org/abs/1411.1139) | Discrete channel, code, encoder, decoder, value function | Expected loss of recovered messages | Establishes decoder-sensitive valuation; does not supply our adversarial subspace objective. |
| [Quanrud](https://doi.org/10.1137/1.9781611977912.187) | Weighted matroid/vector collection | Approximate weight preservation outside every flat/subspace | Matches row occupancy cuts, not affine-leaf loss or exact integer deletion thresholds. |

## 2. Bentert theorem/proof checks and reference tracing

The full [arXiv v1](https://arxiv.org/pdf/2506.22010v1) was read, including proofs. Theorem 1 gives `(kr)^{O(kr^4)} n^{O(1)}` time in the independence-oracle model. Its exchange/core argument uses freely replaceable elements and unweighted cardinality. Theorem 2's fixed-rank hardness uses rational vectors. Proposition 1 truncates a binary rank-reduction instance, changes field, and maps a destructive-deletion yes-instance to **nonexistence** of a tolerant basis; the following paragraph states coNP-hardness. Observation 1 uses graphic cardinality optimization. Section 7 leaves weighted and nonuniform extensions open. These statements do not justify fixed-field affine-design hardness or a quota-preserving FPT transfer.

Back references inspected were the bulk-robustness model, Fomin's represented regular-matroid paper, and its rank-reduction proof. In the latter, Section 8 Lemma 8.1 transforms deleting at most `k` elements to lose `h` rank into covering `h` terminal elements by at most `k-h` others in the dual. Proposition 8.1 proves cographic hardness in `h+k`; Theorem 5 has time `2^{O(k)} ||M||^{O(h)}` on regular matroids. It is FPT in `k` for **fixed h**, not jointly FPT in unrestricted `h+k`. [Primary full text](https://arxiv.org/pdf/1710.02300).

A genuine forward citation was found: [Dey–Kavitha, May 2026](https://arxiv.org/abs/2605.13800), reference [4], cites Bentert. Definition 1.2 preserves a minimum-cost basis of the **surviving full ground set**, whose rank may drop. Section 4 Algorithm 2 unions `k+1` successive residual minimum-cost bases. The printed Theorem 1.3 bound `k*r` conflicts with that algorithm and with the following elementary example: rank one, two indexed parallel nonzero elements, and `k=1` requires both elements in any preserver. The straightforward algorithmic size bound is `(k+1)r`. This is a textual inconsistency in the inspected v1, not a verified erratum; no author was contacted. Its objective still differs from maintaining original full rank and from minimizing our TV.

Fresh title/identifier searches also checked the arXiv version record and ESA publisher entry. They found no other directly verified follow-up citation during this search. This describes reading coverage only: it is not evidence of novelty, absence of later work, or completeness of citation indexing.

## 3. Recent rank and basis interdiction

[Joret–Vetta](https://arxiv.org/pdf/1211.4853v2) define minimum-size rank reduction and prove polynomial solvability for explicitly represented partition models (Theorem 3.1), with stronger difficulty for transversal matroids and intersections. Their models and objectives cannot be transferred to prescribed binary affine choices by resemblance.

[Weninger–Fukasawa's inspected 2024 v1](https://arxiv.org/pdf/2407.14906v1) gives a discrete-derivative bound and exact branch-and-bound, with pseudopolynomial partition-matroid algorithms. Section 1 sets an oracle model and a knapsack deletion budget; Section 2 Theorems 2.1–2.2 require explicit bounds/state transitions for the follower value. The uniform-case algorithm (Corollary 2.5) is `O(m^2 C)` in numerical budget `C`; weak NP-completeness (Theorem 2.6) involves encoded costs/weights. This is not hardness for unit-cost row deletions or our TV. The [publisher record](https://link.springer.com/article/10.1007/s10107-025-02273-6) verifies online publication in August 2025 and September 2026 issue placement. Published theorem numbering/full text were not substituted for the read preprint.

[Hausbrandt–Ruzika v1](https://arxiv.org/pdf/2408.07546v1), Definition 2.2, treats missing original-rank bases as infinite value. Assumption 2.6 then fixes `ell` outside the input, assumes all `ell` deletions leave full rank, and imposes tie/genericity conventions. Theorem 4.1 enumerates scenarios in time containing `m^{ell+1}`. Thus its polynomial bound is for fixed `ell`, not FPT in variable deletion budget; assigning a finite decoder TV to rank destruction changes the objective. Its [2026 publication record](https://www.sciencedirect.com/science/article/pii/S1572528626000101) was verified from indexed publisher metadata, while direct page fetch returned 403.

[Hausbrandt–Nemesch–Ruzika v1](https://arxiv.org/pdf/2511.11085v1), Assumption 2.8, retains surviving original-rank bases, nonnegative coefficient conditions and a compact nonnegative parameter polytope. Theorems 4.1 and 4.3 lift approximation oracles for ordinary interdiction, with parameter-space dimension fixed in the running-time claim. The reported partition/graphic guarantees concern basis weight. They cannot be applied to the leaf objective without a matched approximation oracle and its prerequisites.

[Ketkov–Prokopyev v5](https://arxiv.org/pdf/2401.12010v5) explicitly gives a dual reformulation (Theorem 2), an algorithm polynomial when the number of leader capacity constraints is fixed (Theorem 3), and restricted greedy results (Theorem 4). Full input weights, two independent capacity systems and follower weighted selection are essential. The [publisher](https://pubsonline.informs.org/doi/10.1287/ijoc.2024.0599) records August 2025 online publication and the May–June 2026 issue. A per-slot representative quota alone does not instantiate this follower problem.

## 4. Exact subspace-adversary reduction

This section is our deduction from the local affine-leaf identity, not a theorem attributed to an external paper. For each `W <= U`, define

`b(W) = sum_{a: W misses leaf a} q_U(a)`

and `n_out(W) = #{i: v_i not in W}`, counting row **positions**, including parallel/repeated vectors separately. Inclusion `W_1 <= W_2` implies `b(W_1) >= b(W_2)` because every leaf hit by the smaller space is hit by the larger one. For a selected store spanning `U`,

`R_t(v) = max_{D subset [m], |D|<=t} b(span{v_i:i not in D})`

`       = max_{W<=U, n_out(W)<=t} b(W)`. (A)

For the first inequality, every deletion's survivor span is feasible on the second side: each row outside it was deleted. Conversely, for any feasible `W`, delete all positions outside `W`; the retained span `V` lies in `W`, so `b(V)>=b(W)`. Hence arbitrary, non-row-generated `W` cannot enlarge the maximum. They are nevertheless valid formulation indices. Because a removed row adds at most one dimension, feasible `W` have `dim W >= d-t`, with `d=dim U`; this holds only after enforcing baseline spanning.

For threshold `lambda`, finite exact design uses binary `x_{i,v}` for every **actual** `v in S_i`, with

* `sum_{v in S_i} x_{i,v}=1` for every obligatory slot;
* `sum_{i,v not in H} x_{i,v}>=1` for each proper hyperplane `H<U`, enforcing full span;
* `sum_{i,v not in W} x_{i,v}>=t+1` for every `W<=U` with `b(W)>lambda`.

All coefficients come from structured subspace membership and decoder-fiber intersection. The last family is exactly equivalent to `R_t<=lambda` by (A); no deletion scenario is approximated. With `d=0`, there are no proper hyperplanes and the filled legal store has zero loss. Empty obligatory fibers remain infeasible. Loss values are rational and may be evaluated by solving affine linear systems for every leaf. Strict `>` is essential in the bad-space definition.

There are generally exponentially many vector candidates and subspaces; this is an exact finite ILP, not a general polynomial algorithm. The feasibility-only affine compression in the earlier derivation must **not** replace actual candidates: it has a demonstrated robustness counterexample. Identical legal fibers can be grouped with integer counts and capacities; grouping merely by decoded label is invalid when slot-specific restrictions differ.

For a chosen threshold it suffices to impose cuts for inclusion-maximal bad subspaces: every bad space is contained in one, and outside count decreases on enlargement. At zero TV, the deepest-hit projection recovers ordinary projected cocircuit cuts. At positive TV, a maximal bad space can have codimension greater than one; a hyperplane-only assumption needs proof and is not made here.

## 5. Flat coverage, sparsification, unequal protection and distortion

[Quanrud, SODA 2024](https://kentq.s3.amazonaws.com/submodular-sparsification.pdf), Theorem 1.2 and Corollary 1.4, approximately preserves weighted complement-of-flat counts, equivalently total weight of vectors outside every subspace. This is precisely the geometric object `n_out(W)` for a fixed store after aggregation of duplicate points. Theorem 1.5 separately sparsifies **ordinary set-union coverage**. Neither statement preserves decoder leaf-loss values, legal per-slot choices, or the exact integer boundary `n_out<=t` under multiplicative error.

Our leaf coverage as a function of selected row positions need not be submodular. For `U=F_2^2`, singleton leaves and baseline masses `1/4`, define `g(R)` as baseline mass of leaves hit by `span R`. Then `g(empty)=1/4`, `g({10})=g({01})=1/2`, and `g({10,01})=1`; the submodular inequality would require `1>=5/4`. The additional hit `11` arises by linear combination, not union of individual row coverages. Standard maximum-coverage approximation machinery therefore needs additional hypotheses.

[Dunning–Robbins (1978)](https://doi.org/10.1016/S0019-9958(78)90492-8) addresses optimal unequal protection of message positions for a fixed linear code. Only the original publisher abstract was accessible in this investigation; original proof reading is not claimed. [Borade–Nakiboglu–Zheng](https://arxiv.org/pdf/0803.2570) distinguishes bit-wise and message-wise protection in discrete memoryless channels and studies error exponents near capacity. Neither imposes our finite adversarial affine-representative design constraints.

[Firer–Panek–Pinheiro](https://arxiv.org/pdf/1411.1139), Sections II–III, explicitly makes performance depend on the encoder, decoder and a value function on messages; Theorem 1 compares decoders for different value functions. This is relevant historical warning against treating all rank loss as semantically equal. Expected channel loss averages a joint sent/recovered-message experiment, whereas our TV compares two marginal decoded distributions induced by uniform nested subspaces. A direct reduction must identify that joint experiment; it is not supplied by assigning a weight to each stored row.

## 6. Matched coding reductions and computational boundary

[DiPasquale et al.](https://arxiv.org/pdf/2406.13658), Section 2.2 Theorem 2.1 and Remark 2.3, explicitly connect generalized weights and generator/parity-check matroid rank. With full-rank generator `G` whose **columns** are stored representatives, let `d_s(C)` be the smallest support size of an `s`-dimensional subcode of `C=rowspan G`. Then

`min{|D|: dim U-rank(G restricted to surviving columns)>=s}=d_s(C)`.

This equality is also immediate from annihilators: a rank drop of at least `s` creates `s` independent functionals vanishing on surviving columns, whose codewords are supported on `D`. It determines severity exactly when severity depends only on retained rank; the asymmetric-tree counterexample already shows that this premise fails in general.

Three study families therefore have different historical roles:

1. **Equal-depth distinct leaves:** projected uniform-subspace TV is `1-2^{-j}` for projected rank drop `j`; generalized weights determine fixed-store worst loss. If the equal depth is less than ambient `L`, use the projected code, while still enforcing required baseline `U`.
2. **Repeated C=`1`, singleton refinement of its zero sibling, `U=F_2^d`:** if `t<m`, every survivor store contains a C row. A rank-`r` survivor hits `2^{r-1}` zero-branch leaves, giving loss `1/2-2^{r-d-1}`. Thus worst positive severity is exactly determined by the largest `j` with `d_j(C)<=t`. This is an all-ones-generator-row constrained coding study, not an unexplained decoder-severity effect. If every row can be deleted, the zero-span case needs separate handling.
3. **Asymmetric comb with affine restrictions:** the example of equal survivor prefix ranks but unequal leaf loss supplies a membership-sensitive study. Quantifying its design complexity under full fibers versus restricted affine fibers remains a separate question.

There is a polynomial hardness reduction for **fixed-store zero-loss verification** under singleton affine restrictions, without relying on oracle-matroid hardness. [Vardy's inspected STOC paper](https://doi.org/10.1145/258533.258559), Section 3 p.99 and Theorem 5 pp.104–105, proves NP-completeness of a nonzero binary kernel vector with weight at most a supplied threshold. Section 2.1 p.93 gives polynomial generator/parity-check conversion. The accessible [original scanned PDF](https://www.researchgate.net/profile/Alexander-Vardy/publication/221591825_Algorithmic_Complexity_in_Coding_Theory_and_the_Minimum_Distance_Problem/links/00463517a8f459b272000000/Algorithmic-Complexity-in-Coding-Theory-and-the-Minimum-Distance-Problem.pdf) was read through the browser extraction; the journal-version original was inaccessible.

Compute a full-row-rank generator `G` for a nonzero binary code, put `U=F_2^k`, and make the `n` columns singleton allowed fibers in `n` prescribed slots. Use complete comb leaves `0,10,110,...,1^{k-1}0,1^k`, all distinct. The deepest hit length is `k` because `U` is full space. Input size is polynomial: `k+1` leaves, total explicit prefix length `O(k^2)`, and `kn` representative bits. The sole legal store already spans `U`.

The local deepest-projection theorem and code-distance identity imply

`exists |D|<=t with TV>0  iff  d(rowspan G)<=t`.

The left problem is in NP: a deleted index set is a polynomial certificate and residual full rank is checked by elimination. It is NP-complete; its universal zero-loss complement is coNP-complete. Zero-dimensional kernel instances are decidable separately and can be mapped to a fixed no-instance for destructive deletion; they do not obstruct the reduction. Thresholds outside `1..n` are similarly trivial. This establishes an exact existing coding obstruction for evaluation, including the degenerate design decision with no freedom of choice. It does not prove hardness of minimizing **positive** loss with nontrivial representative choices, hardness with every prescribed fiber unrestricted, approximation hardness, or a specific parameterized lower bound.

## 7. Remaining questions and honest search coverage

The defensible unresolved target is the choice-dependent positive-severity objective on explicitly binary affine input, after separating the two rank-only controls above. The finite subspace cuts are an exact formulation suitable for bounded-rank computation. A polynomial or FPT claim needs its own size/running-time proof; a claim for arbitrary affine fibers need not hold for unrestricted prefix fibers, and vice versa. Any lower bound must state whether it concerns evaluation, threshold design, free-choice optimization, or approximation.

Searches used the exact Bentert title and identifier; matroid rank/basis interdiction and parametric algorithms; affine/subspace weighted coverage and sparsification; generalized weights, unequal protection and decoder-sensitive loss; and Vardy minimum distance. Backward references were read selectively, especially Bentert [2], [14] and the forward Dey–Kavitha [4]. Recent retrieved full texts included the 2024/2025 preprints of the 2026 interdiction articles and the November 2025 approximation framework. Bulk-robustness and original Dunning–Robbins were only accessible selectively/at abstract level; original Wei and original journal Vardy proofs were not newly read. The records identify these limitations. Missing search hits were never used as novelty evidence.
