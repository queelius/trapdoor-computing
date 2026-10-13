# Fixed-label representative feasibility and deletion loss

Date: 2026-10-13. Scope: exact finite binary geometry, conditional on sampling uniformly from the span of logical representative rows. This does not establish a law for physical Ribbon storage or native query rows.

## Results and historical status

For a **supplied subspace**, selecting one legal representative per prescribed row so that those rows span the subspace is exactly a partial independent-transversal problem. Its rank inequalities, quota formulation, and matroid-intersection algorithm are established results. They are not an original codec theorem. For unrestricted representatives in distinct prefix leaves, nested prefix kernels simplify all subset inequalities to one inequality per stored depth.

The latter gives a conditional characterization of fixed-label **target-law** feasibility: once a target law is known to be realizable, fixed labels with unrestricted tails impose only positivity, a minimum row count, and explicit prefix-rank inequalities. It leaves inverse realizability of the proposed law unresolved. Arbitrary representative restrictions retain the more general transversal problem and require a stated input/access model.

Deletion TV equals the original mass of newly missed affine leaves. For exact preservation of a prefix law under deletion, it suffices to preserve rank at the deepest originally hit leaf. Thus the minimum deletion count causing any law change is the minimum distance of one projected-row code. The magnitude of positive TV still depends on which leaves disappear. A repeated-label family below has an exact parity obstruction to surviving every single-row deletion.

The primary-source investigation is recorded in [fixed-label-source-records.json](../reviews/fixed-label-source-records.json). Welsh's [*Transversal Theory and Matroids*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf/transversal-theory-and-matroids.pdf), Section 2, p.1324, explicitly gives the Perfect-attributed partial-transversal extension of Rado's theorem; its Theorems 3–4 use repeated set copies for quotas. Edmonds' intersection min–max theorem is explicitly stated as Theorem 2.1 in [Bérczi et al., *Matroid Intersection under Restricted Oracles*](https://arxiv.org/pdf/2209.14516). The prefix simplifications and examples here are applications of these facts and elementary linear algebra; no priority claim is made.

## Model and boundaries

Let `U <= F_2^L` have dimension `d`. There are `m` prescribed row slots. Slot `i` must receive a representative in `A_i`, and put `S_i = A_i intersect U`. Representatives can repeat; zero is legal exactly when it belongs to the relevant allowed set. The required condition is

`v_i in S_i for every i, and span(v_1,...,v_m) = U`.

This is stronger than merely matching `q_U`: another, smaller subspace may have the same decoded law. The empty row tuple spans `{0}`. Obligatory slots must be filled even when `d=0`.

For the prefix specialization, a complete finite binary prefix tree partitions `F_2^L` into affine leaf classes. A leaf `a` has prefix `c_a` and length `ell_a`; every leaf has its own distinct decoded identity, including reject leaves. Let `q_U` be its decoded law for a uniform point of `U`. Unless explicitly discussing restrictions, `A_i` is the **entire** class of prescribed leaf `a_i`. A prohibited stored leaf makes its slot illegal. Merging several leaves into one output requires treating that output's representatives as a union of fibers, and does not satisfy the single-fiber specialization below.

The first printed prefix coordinate is coordinate 1; the independent Python checks store it in integer bit zero.

## 1. Exact supplied-subspace selection

**Theorem 1.** A full legal tuple spanning `U` exists if and only if every `S_i` is nonempty and

`min_{J subset [m]} [m - |J| + rank(span union_{i in J} S_i)] >= d`.  (1)

Equivalently, every subset `J` has union rank at least `d - m + |J|`. Under nonemptiness the minimum in (1) is the maximum achievable rank of a selected full tuple.

**Necessity.** For any `J`, rows outside `J` contribute at most `m-|J|` dimensions; those inside `J` belong to its union span. A full tuple cannot be filled if any obligatory `S_i` is empty.

**Sufficiency and the exact min–max formula.** Use ground elements `(i,v)` for `v in S_i`, with their vectors representing a linear matroid `M`. Copies of the same vector in different slots are parallel; zero copies are loops. A partition matroid `P` permits at most one element per slot. A common independent set is an independent partial representative selection.

For any ground subset `X`, let `J` consist of the slots whose entire fiber lies in `X`. Nonemptiness gives

`rank_P(E minus X) = m - |J|`,

and `rank_M(X) >= rank(span union_{i in J} S_i)`. Conversely, taking `X` to be the whole union of all copies in a chosen `J` achieves equality. Edmonds' min–max formula therefore gives exactly the minimum in (1) as the maximum common-independent-set size. A size-`d` selection is a basis of `U`. Fill its unused slots with any legal representatives. All rows remain in `U`, so the full tuple still spans `U`.

Conversely, extracting a basis from any full tuple gives a common independent set. This explains why **the full tuple need not be independent**: requiring an independent representative in every slot would incorrectly reject redundant stores.

**Boundary cases.** When `m=0`, (1) is `0>=d`, so precisely `U={0}` is feasible. When `d=0` and `m>0`, every legal nonempty fiber is `{0}`, and repeated zero rows fill the store. Omitting nonemptiness is incorrect even for `S_1=empty`, `U={0}`: the rank condition passes but no row can be selected. A positive-dimensional counterexample is `S_1={u}`, `S_2=empty`, `U=span(u)`; the bound is 1 but the second slot cannot be filled.

### Repeated outputs and capacities

If every slot of label `a` has the **same** allowed set `S_a`, let its multiplicity be `c_a>0`. Repetitions compress to

`min_{J subset active labels} [sum_{a not in J} c_a + rank(span union_{a in J} S_a)] >= d`,  (2)

with all active `S_a` nonempty. Once any copy of a label is included in a minimizing slot subset, including its other copies cannot increase union rank and only decreases the outside count. Hence a minimum occurs at whole groups, proving (2).

Alternatively, put one candidate element `(a,v)` per label-vector pair in a partition matroid of capacity `c_a`; independent selections cannot use two copies of an identical vector, and unused slots can still be filled by repetition. Groups with capacity zero are omitted and impose no nonemptiness requirement. Identical labels with different row-specific restrictions do **not** justify this compression.

### Affine-fiber compression and input size

For a nonempty affine fiber `S_i = p_i + K_i`, with basis `k_1,...,k_t` of `K_i`, the actual points

`P_i = {p_i, p_i+k_1, ..., p_i+k_t}`

span exactly `span(S_i)`: their pairwise differences supply every kernel basis vector, and every affine point lies in their span. Each candidate is legal and `|P_i|<=d+1`. Replacing every fiber by `P_i` preserves every union span in (1) and (2), and therefore preserves selection feasibility. One can remove rank-redundant points to retain at most `d` spanning points when the span is nonzero; a zero-only fiber must retain its zero point for filling.

Kernel directions alone are invalid candidates: they can decode to a different leaf. Likewise, compression preserves **feasibility**, not the best robustness of a redundant selected tuple. A sharp example uses dimension 3, leaf C=`1`, and four zero-leading singleton leaves at depth 3. Prescribe four C rows and the uniform-full-space decoded law. The full fiber `{100,110,101,111}` is a four-vector circuit: deleting any one leaves rank 3 and TV zero. Its actual affine-point compression, taking particular point `100` and directions `010,001`, is `{100,110,101}`. This still spans the full space, but any spanning four-row tuple from these three independent points repeats one basis point and leaves two singleton points. Deleting either singleton lowers rank and incurs TV `1/4`. The optimum single-deletion loss therefore worsens from zero to `1/4` under a union-rank-preserving compression.

Given an explicit basis of `U` and polynomially many affine constraints describing the fibers, Gaussian elimination computes their emptiness, particular points and kernel bases in polynomial time. The compressed linear/partition matroid intersection then decides feasibility and returns a partial basis; filling yields the complete tuple. This is a polynomial claim in that **explicit affine-input model**. It is not a claim for arbitrary succinct allowed sets, arbitrary membership predicates, exponentially many implicit leaves, or an output containing exponentially many explicitly listed row slots. Binary-encoded capacities permit a compressed decision formulation, while printing every selected row still costs the output size.

## 2. Prefix kernels reduce all subsets to stored depths

Assume each allowed set is its full leaf class. Write `pi_ell` for projection to the first `ell` coordinates, `r_ell=rank(pi_ell U)`, and `K_ell=U intersect ker(pi_ell)`. The kernels descend as `ell` increases. First require every stored leaf to hit `U`.

For a nonempty slot subset `J`, put `ell=min_{i in J} ell_i`. A fiber of that shallowest length supplies all of `K_ell` through differences of its points. Every other selected fiber has a kernel contained in `K_ell`. Its points project to its prescribed prefix truncated to `ell`. Consequently

`rank(span union_{i in J} S_i) = d - r_ell + rank({c_i restricted to ell : i in J})`.  (3)

Substitution into (1) cancels `d`. Let `I_ell={i : ell_i>=ell}`. Nullity of a vector list, `number of vectors - rank`, never decreases when a vector is added. Thus among subsets whose minimum stored depth is `ell`, the hardest inequality is the entire `I_ell`. Its minimum depth really is `ell` because a stored leaf of that depth exists.

**Theorem 2.** Prescribed full-prefix fibers can span a supplied `U` exactly if and only if all stored leaves hit `U`, `m>=d`, and for every distinct stored depth `ell`,

`#{i : ell_i<ell} + rank({c_i restricted to ell : ell_i>=ell}) >= r_ell`.  (4)

The empty subset in (1) gives `m>=d`; every nonempty subset is covered by (3) and monotone nullity. This proves both directions without enumerating subsets. Repeated prefixes contribute to counts but only once to rank. At a root leaf, `ell=0`, the prefix rank and `r_0` are both zero, as required.

These decision inequalities require only ordinary prefix ranks. A witness tuple can be constructed by the compressed matroid algorithm above. Canonical singleton restrictions or other tail restrictions invalidate (3), because the shallowest fiber no longer supplies the full kernel; Theorem 1 still applies.

### Conditional target-law characterization

Suppose a proposed distinct-leaf law `q` is already known to be realizable by some subspace. Its positive leaf masses are `2^{-r_ell}`. Define

`k = max_{a:q(a)>0} -log_2 q(a)`.

The minimum dimension of a realizing subspace is `k`. Indeed, let `h` be the deepest leaf hit by a witness `U`. Its mass is `2^{-r_h}`, and prefix ranks are nondecreasing, so `r_h=k`. Project the witness to `h` coordinates and pad with zeros: every original point decodes by depth `h`, hence this rank-`k` image has the same law. Any realizing dimension must be at least `k`, since a positive mass `2^{-k}` cannot be an integer multiple of `2^{-d}` when `d<k`.

**Corollary 2a.** Conditional on realizability of `q`, a prescribed multiset of permitted-to-store leaf labels, with every representative in each such leaf class allowed, realizes `q` if and only if:

1. every stored leaf `a_i` has `q(a_i)>0`;
2. `m>=k`;
3. for every distinct stored depth `ell`,

   `#{i : ell_i<ell} + rank({c_i restricted to ell : ell_i>=ell}) >= -log_2 q(a)`,

   where `a` is any stored leaf of depth `ell`.

All hit leaves at the same depth have the same mass under a realizable law, so the right-hand side is unambiguous. Necessity follows from Theorem 2 for the selected span and its dimension at least `k`. For sufficiency, take any rank-`k` witness of `q`; positivity makes all stored fibers nonempty, and their projection ranks at stored depths are the stated log masses. Theorem 2 supplies the tuple in that witness. In particular, **for full prefix classes this condition depends on the realizable law rather than the orientation of a chosen witness**.

This reduces the unrestricted fixed-label law problem to **unconstrained inverse realizability plus explicit rank tests**. It does not decide inverse realizability. Without that premise even `q=(0,1)` on leaves `0,1` and one prescribed label `1` passes the listed numerical conditions but is impossible: every linear subspace contains zero. A supplied witness with unnecessary tails can also fail `m>=d` although another subspace realizes the law with fewer rows; supplied-subspace feasibility and law feasibility are different requests.

The familiar leaves `A=00, B=01, C=1`, target `(1/4,1/4,1/2)` and fixed labels `C,C` satisfy these unrestricted tests: `k=2`, `m=2`, and at depth 1 the truncated prefix rank is 1. Legal rows `10,11` realize it. Restricting both rows to canonical `10` fails Theorem 1 for `U=F_2^2`; arbitrary canonicalization therefore does not preserve fixed-label feasibility.

## 3. Whole-law deletion identity and exact preservation

Let the decoded cells be a complete partition into **distinct affine subspaces**. Prefix leaves are a special case. If `V<=U` and a cell remains hit by `V`, its mass under uniform `V` is at least its original mass under uniform `U`: its defining linear map has no larger rank on `V`. If the cell is missed, its mass becomes zero. Summing decreases and using total probability one gives

`TV(q_U,q_V) = sum_{a:q_U(a)>0, q_V(a)=0} q_U(a)`.  (5)

This holds for arbitrary common row deletions, with `V` the span of the retained rows. It requires no independence assumption between deleted rows, leaves or projection events.

**Limits of (5).** Merged output labels can cancel opposing leaf changes. With leaves `00,01,1`, `U=F_2^2` and `V=span(10)`, leaf `01` loses original mass `1/4`, but merging `00` and `01` makes both resulting laws `(1/2,1/2)`, so decoded-label TV is zero. At the fine leaf level (5) is still exact and gives an upper bound after any deterministic merge. Arbitrary non-affine cells also fail: partition `F_2^2` into `{00,01,11}` and `{10}`; for `U=F_2^2`, `V=span(10)`, both cells remain hit, but their laws change from `(3/4,1/4)` to `(1/2,1/2)` and TV is `1/4`.

### Only the deepest hit projection is needed for zero loss

For a complete distinct-leaf prefix codec, let `h=max{ell_a:q_U(a)>0}` and `k=rank(pi_h U)`. For nested `V<=U`,

`q_V=q_U iff pi_h V=pi_h U iff rank(pi_h V)=k`.  (6)

If the laws are equal, a deepest hit leaf remains hit with its original mass `2^{-k}`. Its mass formula forces the same rank at `h`; projection containment gives equality. Conversely, equal uniform projected subspaces at `h` give equal decoded laws because every projected point from `U` already reaches its leaf by depth `h`. The corresponding points from `V` therefore reach the same leaves. Rank zero means no deletion can change the law.

Let the logical rows be `v_1,...,v_m`, and make a matrix `G` whose columns are their `h`-prefix projections expressed in any basis of `pi_h U`. It has rank `k`. The associated binary length-`m` code is `C={zG:z in F_2^k}`. The minimum number of row positions whose deletion changes the decoded law is

`min_{0 != c in C} wt(c)`; interpret this as infinity when `k=0`.  (7)

To see this, a deleted set loses projected rank exactly when some nonzero functional annihilates every retained column, equivalently when a nonzero codeword is supported inside the deleted set. Deleting the support of a minimum-weight codeword attains the bound. This is the usual code-distance/cogirth correspondence. More generally, projected rank-loss thresholds are generalized support weights; see Section 2.2, Theorem 2.1 and Remark 2.3 of the [existing generalized-weight source](https://arxiv.org/pdf/2406.13658). Column/row orientation matters: `G` has logical representatives as **columns**, or is the transpose of their projected row matrix.

Equation (7) is a matched prior-art reduction for the **onset** of positive TV. It does not give its magnitude. For leaves `0,10,110,111`, take rows `100,110,001`, which span `F_2^3`. Keeping only `100` after two deletions gives TV `1/4`; keeping only `110` gives TV `3/8`. Both retained spans have prefix ranks `(1,1,1)` at depths 1,2,3. The difference is which affine leaves are missed. Thus even the entire rank profile of a retained store does not determine positive-TV severity without membership information.

## 4. A solved repeated-label family and a parity obstruction

Fix `d>=1`. Use leaf `C=1`, and make each zero-leading length-`d` word its own distinct leaf. Prescribe `m` C rows, with every C representative allowed. Require the uniform-`F_2^d` law: C has mass `1/2`; each zero-leading leaf has mass `2^{-d}`. Baseline feasibility is exactly `m>=d`.

The zero-branch leaves force every vector of `H={x:x_1=0}` to belong to any realizing span, and positive C mass requires one vector outside `H`. Hence any realizing span is all of `F_2^d`. After deletion, equal decoded law therefore requires the full rank to survive.

**Theorem 4.** The smallest row count realizing this law and surviving every single row deletion is

`m_min = d+1 if d is odd, and d+2 if d is even`.  (8)

**Lower bound.** A deletion leaves at most `m-1` spanning rows, so `m>=d+1`. If `m=d+1`, the relation space of a full-rank store is one-dimensional. Every coordinate must occur in the unique nonzero relation, or its row is a coloop and deleting it lowers rank. Thus all `m` coefficients are one. Every C row has first coordinate one, so their zero sum requires `m` even. This rules out `d+1` rows for even `d`.

**Odd-dimensional construction.** Choose a basis `p,p+k_1,...,p+k_{d-1}`, where `p_1=1` and the `k_j` form a basis of `H`. Add the XOR of these `d` basis rows. Because `d` is odd, the extra row also has first coordinate one. The unique relation uses every row, so deleting any row leaves full rank. For `d=1` this is simply two copies of `1`.

**Even-dimensional construction.** In a `(d-1)`-dimensional subspace containing C representatives, use the odd-dimensional construction, which takes `d` rows. Add two copies of a new C representative outside that subspace. The total `d+2` rows span `F_2^d`; every original row is protected by the first circuit, and either new copy survives deletion of the other. Repeated representatives are legal here.

The optimal worst-case single-deletion TV is also exact. At budgets `d` and, for even `d`, `d+1`, it is `1/4` when `d>=2`. Some deletion must lower rank, and every such deletion lowers it by exactly one; nonempty retained C rows still hit C. Their hyperplane retains `2^{d-2}` of the `2^{d-1}` zero-branch singleton leaves, so (5) gives loss `2^{d-2}*2^{-d}=1/4`. The exception is `d=1,m=1`, whose loss is `1/2`. At and above (8), the optimal loss is zero by adding legal redundant rows to a robust store.

This is a small circuit/coding application, not a novel robust-code construction. Robustness against every set of at most `t` deletions is exactly designing a binary `[m,d]` code of minimum distance greater than `t` whose generator matrix has an all-ones first row, because every prescribed C representative has first coordinate one. The general optimal redundancy problem is therefore already a constrained coding problem.

## 5. Independent finite checks and what remains open

The standalone [check script](../reviews/fixed-label-theory-checks.py) does not import the production experiment. It counts finite sets, uses exact fractions, enumerates legal row multisets, and checks the theorems against direct spans and laws. Its [JSON report](../reviews/fixed-label-theory-checks.json) is generated by

```bash
python3 research/reviews/fixed-label-theory-checks.py \
    --output research/reviews/fixed-label-theory-checks.json
```

Coverage includes obligatory empty fibers; zero-dimensional witnesses; empty stores; repeated zero/nonzero representatives; quota-zero groups; affine point compression; full-prefix supplied-witness selection; the conditional target-law characterization for all complete trees of depth at most 3 and stores of at most 4 rows; exact nested-subspace deletion TV and deepest-hit preservation through depth 4; deletion-onset/code-distance equality; merged-leaf and non-affine counterexamples; unequal-TV stores with equal prefix ranks; and the single-deletion parity family through dimension 4. These finite checks support the proofs and do not establish historical novelty or native retrieval behavior.

The retained report records 21,845 arbitrary-set/target checks, 2,304 quota cases, 1,679 affine fibers, 69,181 supplied-subspace prefix checks, 54,514 realizable-law checks, 147,431 prefix-union rank checks, 349,084 nested-law deletion/preservation checks, 13,255 row-multiset/code-distance checks, and 3,148 parity-family row multisets. An additional 2,000 randomized set families use seed `20261013`. The explicit compression-versus-robustness witness is checked by exhaustive four-row selection from each candidate set.

The verifier passes `py_compile` and branch coverage reports 99% (306 statements, one uncovered statement). The uncovered statement is the optional stdout-print path; the other uncovered branch is importing the module instead of invoking its CLI. The coverage run's JSON is byte-identical to the retained report. This is coverage of the independent proof-check harness, not the native artifact or production experiment.

**Narrow remaining question: fixed-subspace severity design.** Given an explicitly realizable distinct-leaf target law with a supplied minimal witness `U`, a fixed label multiset, affine legal representative restrictions, and a deletion budget `t`, require the selected representatives to span **that same `U`**. Can one minimize worst-case positive TV in polynomial time for a useful restricted class of prefix trees? Feasibility is covered above; zero-loss robustness is a code-distance constraint; the remaining objective is the coupled original mass of affine leaves jointly missed by one common deletion set. A hardness or tractability claim needs a matched reduction that respects those restrictions. It cannot be inferred from resemblance to generic matroid intersection, weighted additive selection, or unconstrained coding.

The separate **law-only design** problem permits any selected span realizing the target law. The finite study groups stores by labels and baseline law, so its general Pareto comparisons use this broader feasible set; examples explicitly marked as sharing a span also apply to fixed-subspace design. A supplied witness must not silently switch between a required span and merely an initial realization.
