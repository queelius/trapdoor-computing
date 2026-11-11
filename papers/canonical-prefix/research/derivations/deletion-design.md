# Fixed-subspace deletion severity: occupancy, design, and coding reductions

Date: 2026-10-13. These are elementary finite-geometry deductions and matched
reductions, without a historical novelty claim. Throughout, the query law is
uniform sampling from the **logical representative span**. No claim about
physical Ribbon storage or native query distributions follows.

The preceding [feasibility derivation](fixed-label-feasibility.md) supplies the
affine missed-leaf identity, Rado selection criterion, and exact-preservation
code-distance reduction. The results below resolve the proposed occupancy
formulation, give an exact parameterized design algorithm, and identify a
restricted unequal-depth family whose entire severity curve is classical
generalized-weight data. They do not give a polynomial algorithm at unrestricted
rank or establish hardness for unrestricted full-prefix representative fibers.

## 1. Model and occupancy theorem

Fix an explicitly supplied `d`-dimensional `U <= F_2^L`, a complete prefix codec
with distinct leaf identities, and indexed slots with legal subsets `S_i` of U.
Usually
`S_i` is an affine restriction intersected with a prescribed leaf and `U`.
Choose `v_i in S_i` and independently require `span(v_i)=U`. Distinct slots may
contain identical vectors. Deleting one copy does not delete its other copies.
All reference masses below are the fixed baseline `q_U`.

For a linear `W <= U`, write

`loss(W) = TV(q_U,q_W)` and `out_v(W) = #{i : v_i notin W}`.

The missed-leaf identity gives

`loss(W) = sum_{a : W misses leaf a} q_U(a)`.

Consequently `W <= W'` implies `loss(W) >= loss(W')`. Define `F_v(t)` as the
worst loss after at most `t` indexed deletions; budgets above the store size can
be clipped to that size.

**Theorem 1 (occupancy).**

`F_v(t) = max {loss(W) : W <= U, out_v(W) <= t}`.                    (1)

This maximum permits every subspace of `U`, including subspaces not generated
by subsets of the stored rows.

**Proof.** If deletion set `D` leaves span `V`, every row outside `V` lies in
`D`, so `out_v(V)<=|D|`. Thus every deletion outcome is included on the right.
Conversely, for a candidate `W`, delete precisely the indexed rows outside it.
The remaining rows span some `V<=W`, possibly properly. These deletions cost
at most `t` and have `loss(V)>=loss(W)`. Taking maxima proves both inequalities.
The proof uses monotonicity, not any assumption that all ambient subspaces are
realizable as survivor spans. Empty stores and `U={0}` are included.

For a fixed store it also suffices to catalog the spans of subsets of its rows.
The ambient formulation is useful in design because its subspace catalog and
leaf losses are independent of the particular representatives being chosen.

## 2. Threshold design is an integer covering system

Fix a threshold `tau>=0`, and let `B_tau` be the subspaces with `loss(W)>tau`.
It is closed downward under inclusion. Let `M_tau` be its inclusion-maximal
members. Then

`F_v(t)<=tau iff out_v(W)>=t+1 for every W in M_tau`.               (2)

**Proof.** Theorem 1 first gives the equivalent inequalities for all of
`B_tau`. Every bad subspace lies inside a maximal bad subspace because the
lattice is finite. Since `out_v(W)>=out_v(W')` when `W<=W'`, a constraint for
the larger bad subspace implies the smaller one's constraint. This proves that
the maximal members suffice. They form an antichain; this does not imply their
catalog is small.

**Hyperplanes do not suffice at positive thresholds.** With a depth-two
equal-length codec and `U=F_2^2`, all lines have loss `1/2` and `{0}` has loss
`3/4`. At `tau=1/2` the only maximal bad subspace is `{0}`, of codimension two.
For rows `(e_1,e_2)` and `t=2`, every bad-hyperplane constraint is vacuous even
though actual worst loss is `3/4`.

If a group `g` of `c_g` slots has an identical legal set `S_g`, use nonnegative
integer multiplicities `x_{g,u}`, one for each `u in S_g`. The complete system is

`sum_{u in S_g} x_{g,u} = c_g` for every group;                     (3)

`sum_g sum_{u in S_g \ W} x_{g,u} >= t+1` for `W in M_tau`;          (4)

`span {u : sum_g x_{g,u}>0} = U`.                                  (5)

Rows within a group can be expanded into indexed copies after solving. If
identical labels have different restrictions, group by the actual legal set,
not merely by the label. For fully distinct indexed restrictions, each slot is
its own group with capacity one. This is an exact finite integer formulation;
it does not assert that its relaxation is integral or tractable at variable
rank. Initial spanning (5) must remain: the one-root-leaf codec has zero loss
on every subspace, so all threshold inequalities are vacuous while prescribed
zero rows cannot span a nonzero supplied `U`.

One can express (5) itself by the inequalities `out_v(H)>=1` for all
hyperplanes `H<U`. This may be useful for a complete integer linear model;
checking the rank of the occupied vectors avoids cataloging those constraints.
All candidate threshold values are among the finite numbers `loss(W)`, so
threshold search is exact once the subspace catalog is available.

The prior affine spanning-point compression is **not** safe here: preserving
union ranks does not preserve redundant circuit choices, hence need not
preserve (4). The four-row circuit counterexample in the preceding derivation
already proves this failure.

## 3. Exact algorithm for small required rank and deletion budget

Choose coordinates identifying `U` with `F_2^d`; ambient width `L` can remain
large. Gaussian elimination computes each affine legal set in these
coordinates. Enumerating its points costs at most `2^d` per slot. Let
`N=2^d-1` be the number of nonzero points of `U`.

**Theorem 3 (capped-multiplicity dynamic program).** For explicit indexed slots,
the exact optimal `F_v(t)` and a witness tuple can be found with at most
`(t+2)^N` states per layer. This is fixed-parameter tractable in the pair `(d,t)`
and polynomial for fixed `d` when slot count `m` is explicit.

A state records, for each nonzero `u in U`,

`z_u = min(number of selected copies of u, t+1)`.

Initially all entries are zero. At slot `i`, try each point of `S_i`: increment
its entry with saturation at `t+1`, or leave the state unchanged when choosing
zero. Merge identical resulting states; retain predecessor pointers when a
witness is needed. An empty obligatory legal set leaves no next states. At the
last layer, discard states whose occupied nonzero points do not span `U`.

For every subspace `W`,

`sum_{u notin W} actual_count(u)<=t iff sum_{u notin W} z_u<=t`.      (6)

Indeed a saturated coordinate alone exceeds `t`, and in the absence of such a
coordinate all counts in the sum are exact. Saturation also preserves which
coordinates are occupied, hence preserves spanning. Therefore all complete
tuples merged into one state have exactly the same score under (1). Score each
remaining state by (1) and select the minimum. Every legal tuple follows a DP
path; every path specifies a legal tuple, proving exactness. Zero multiplicity
need not be stored because zero affects neither rank nor any outside count.

Writing `S(d)` for the number of binary linear subspaces, a direct implementation
uses, after geometry/leaf-loss preprocessing, at most

`O(m 2^d N (t+2)^N + S(d) N (t+2)^N)` arithmetic operations        (7)

for `d>0`, counting the copying/comparison of length-N state vectors.
The `d=0` case is a direct nonemptiness check on every obligatory fiber.

The space catalog depends only on `d`; its size is a sum of Gaussian binomial
coefficients, growing as `2^{d^2/4+O(d)}`. Codec traversal and affine-linear
preprocessing have polynomial overhead in the explicit input, multiplied by
functions of `d`. Reference masses are exact dyadic rationals with denominator
at most `2^d`. Nothing here calls enumeration of a variable-rank catalog
polynomial. Since `t<=m`, the explicit-slot bound is polynomial in `m` for
fixed `d`, but its degree grows exponentially in `d`.

Binary-encoded group capacities are a different input model: expanding an
enormous capacity into slots is pseudopolynomial in that encoding. The theorem
does not claim a polynomial bound there. The integer formulation suggests
fixed-dimension integer programming as an alternative, but no such stronger
algorithmic theorem is needed or asserted here.

## 4. Exact connection to subcode supports

Let `G` have the selected representatives as columns in a basis of `U`. Because
they span `U`, evaluation gives an isomorphism
`phi: U* -> C`, `phi(z)=(z(v_1),...,z(v_m))`, onto a binary `[m,d]` code.
For `W<=U`, its annihilator `W^perp<=U*` maps to a subcode `D`, and

`|Supp(D)| = out_v(W)`.                                          (8)

A position belongs to the union support precisely when some functional
vanishing on `W` evaluates nonzero on that position's row; finite-dimensional
duality says this is precisely when that row is outside `W`. Consequently (1)
can equally be maximized over subcodes with support size at most `t`, keeping
the codec-dependent loss of the corresponding annihilator. This is an exact
coding reformulation. Ordinary generalized weights retain minimum support by
subcode dimension and discard its orientation, so they need not determine the
general codec-dependent loss.

Let `d_s(C)` be the minimum union-support size of an `s`-dimensional subcode,
with `d_0(C)=0`, and put `s_t=max{s : d_s(C)<=t}`. The largest rank loss under
`t` erasures is exactly `s_t`, by (8). Generalized weights and their relation to
matroid rank loss are established; see Section 2.2, Theorem 2.1 and Remark 2.3
of [DiPasquale et al.](https://arxiv.org/pdf/2406.13658).

**Equal-depth control.** If every leaf is a singleton in `F_2^d`, then
`loss(W)=1-2^{dim(W)-d}`, so

`F_v(t)=1-2^{-s_t}`.                                              (9)

This is ordinary generalized-weight data with a change of scale.

**Unequal-depth repeated-label family.** Use leaf `C=1` and make every
zero-leading `d`-bit word its own distinct leaf. Require `U=F_2^d` and every
stored row in C. For a nonempty surviving tuple with span `W` of rank `r`,
the leaf C stays hit and `W` intersects the zero-leading hyperplane in exactly
`2^{r-1}` points. Each zero-leading baseline singleton has mass `2^{-d}`.
Therefore

`loss(W) = 1/2 - 2^{r-1-d} = (1-2^{r-d})/2`.

It follows that the **whole** severity curve is

`F_v(t)=(1-2^{-s_t})/2` for `0<=t<m`;                             (10)

`F_v(m)=1-2^{-d}`.                                               (11)

The special final step occurs because the empty store spans `{0}`, which
misses C as well. For `d=1` the formula gives zero before complete deletion and
`1/2` afterward, including repeated equal rows. Each column's first coordinate
is one, so the binary code contains the all-ones word. Conversely, choosing a
basis of any binary `[m,d]` code containing that word with the all-ones word
first produces exactly such legal columns. Hence designing this family's
positive severity at a fixed budget is exactly the corresponding
generalized-weight design problem for binary codes containing the all-ones
word. This is a reduction to an established coding objective, not a new code
construction or a claim of polynomial solvability.

The explicit tree in this family has `1+2^{d-1}` leaves. Thus its apparent
exponential dependence on `d` must be counted if the tree is explicit. This
family alone is not a polynomial-size reduction from arbitrary coding input.

## 5. A polynomial-size coding reduction with restricted fibers

Given a full-row-rank binary generator matrix `G` of size `k` by `m`, set
`U=F_2^k` and make slot `i`'s allowed affine set the singleton containing
column `i`. Its prescribed label is the leaf decoding that column. Use the
complete comb codec

`0, 10, 110, ..., 1^(k-1)0, 1^k`.

For `k>=2` this has unequal depths, but only `k+1` leaves and `O(k^2)` prefix
bits in an explicit leaf list. The unique legal store spans the required U.
The baseline's deepest positive leaf has depth `k` and mass `2^{-k}`, so U is
also a minimal-dimensional witness of its law. By the deepest-hit criterion,
some set of at most `t` deletions has positive TV **if and only if**
`d_min(C)<=t`. This is an exact polynomial-time reduction between concrete
binary matrix instances and the restricted-fiber codec problem. It does not
rely on a general-matroid oracle or a growing field.

Vardy's [STOC 1997 paper](https://doi.org/10.1145/258533.258559), Section 3,
Theorem 5 (printed pp.104–105), proves NP-completeness of binary
minimum-distance decision. Its input is a parity-check matrix; Section 2.1,
printed p.93, supplies polynomial conversion between full-rank generator and
parity-check descriptions. A zero-dimensional kernel is a decidable no case
and can map to a fixed no instance here; trivial out-of-range distance
thresholds can likewise be handled directly. The inspected original source
and access details are recorded under `minimum-distance-stoc1997` in the
[source record](../reviews/deletion-design-source-records.json).

Combining that established theorem with the reduction gives NP-completeness
of existence of a bad deletion and
coNP-completeness of certifying zero loss against all such deletions, even in
this unique-store affine-singleton case. The NP membership certificate is the
deleted index set; Gaussian elimination and affine leaf intersections compute
its loss in polynomial time. The reduction implies difficulty of exact optimum-
value evaluation or threshold-feasibility decisions with arbitrary affine
restrictions, already at threshold zero. Finding a tuple alone is trivial in
this unique-store reduction; the hardness concerns certifying its value. It does
**not** prove hardness for unrestricted leaf fibers, positive thresholds
bounded away from zero, fixed rank, or parameterized hardness.

## 6. Independent finite checks

The [standalone verifier](../reviews/deletion-design-theory-checks.py) uses raw
finite XOR sets, brute decoded counting, and exact rational TV. It imports no
production experiment or shared linear-algebra implementation. Its retained
[JSON report](../reviews/deletion-design-theory-checks.json) records deterministic
counts and seed `20261013`.

The exhaustive core considers every complete prefix tree of width at most
three and every representative multiset of size at most four, treating repeated
copies as indexed when deleting. For every such store it compares direct
deletion against all-subspace occupancy, checks loss monotonicity and the
missed-leaf identity, and checks all bad-subspace constraints against only the
maximal bad ones at every attained loss threshold. Random affine-slot cases
compare capped-multiplicity DP optima with complete Cartesian selection.
The generalized-weight checks independently enumerate subcodes and compare
their support hierarchy to directly counted equal-depth and repeated-label
severity for dimensions through four and stores through six rows. Boundary
checks include empty stores, empty obligatory fibers, zero-only stores,
independent spanning, and a codimension-two maximal bad space.

The retained successful run contains 13,255 codec/store pairs, 60,225 occupancy
budget checks, 209,345 maximal-bad threshold checks, 109,675 nested
identity/monotonicity checks, 2,485 affine-slot optimum checks, and 8,747
generalized-weight severity checks on 1,320 repeated-label stores. The script
passes `py_compile`; branch coverage is 99% (172 statements, one uncovered
statement). The uncovered statement is the optional stdout-print path; the
other uncovered branch is module import instead of CLI execution. The coverage
run's report is byte-identical to the retained JSON. These measurements concern
this independent verifier, not the production study or native artifact.

Run with:

```bash
python3 research/reviews/deletion-design-theory-checks.py \
    --output research/reviews/deletion-design-theory-checks.json
```

The checks support the proofs within their finite boxes. They establish neither
historical novelty nor a native-construction law. The design problem remains
fixed-U throughout; permitting any span with the same decoded law changes the
feasible set and is not covered by this optimization theorem.
