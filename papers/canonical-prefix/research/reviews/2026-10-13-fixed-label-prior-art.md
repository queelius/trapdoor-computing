# Fixed-label prefix synthesis and deletion robustness: prior-art boundary

Reviewed 2026-10-13 against baseline `198228a`. Scope: complete binary prefix
codecs, distinct leaf identities, at most four prescribed rows and depth four
for the pilot, and the conditional `Uniform(span(rows))` law. This review does
not establish the law of fixed native Ribbon queries.

**Strongest overlap:** selecting representatives that span a supplied subspace
is precisely an independent-transversal / matroid-intersection problem. For
affine fibers, Gaussian elimination gives a polynomial-size exact reduction.
Neither representative compression nor the resulting feasibility criterion is
a credible foundational novelty claim. Generalized weights already solve
deletion thresholds for rank loss. Unequal-depth whole-law loss additionally
depends on which affine leaf regions remain hit, as the explicit example below
shows. The inverse law and robust-design questions need separate treatment;
none should be called novel because this bounded search found no exact title.

## 1. Exact supplied-subspace match

Let `U <= GF(2)^D`, `d = dim U`, and let prescribed row `i` have admissible
vectors `A_i`. Put `B_i = A_i intersect U`. Assume repeated representatives are
permitted across rows. Before checking rank, require **every** `B_i` nonempty.
A successful choice of all `m` rows spans `U` exactly when the maximum partial
independent transversal has size `d`. In the linear matroid, its size is

\[
\rho=\min_{J\subseteq[m]}
\left(m-|J|+\dim\operatorname{span}\bigcup_{i\in J}B_i\right).
\]

Thus feasibility is `rho=d`, with all fibers nonempty. The chosen independent
rows can be completed by arbitrary points in the remaining fibers; completion
cannot enlarge the span beyond `U`. Requiring all `m` rows to be independent
would incorrectly reject the necessary redundancy when `m>d`.

The classical full-transversal theorem is due to Rado (1942). The precise
partial-rank form used here is explicitly stated in Welsh's 1969 paper,
Section 2, p.1324, as an extension first noted by Perfect: partial-transversal
rank at least `t` iff every `J` satisfies `r(A(J)) >= t+|J|-|I|`.
Welsh also treats quotas via repeated set copies (Theorems 3–4) and
representatives with repetition (Theorem 5). Original Rado full text was
inaccessible; the theorem comparison rests on the inspected primary Welsh
paper. [Welsh, publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf/transversal-theory-and-matroids.pdf),
[Rado, publisher metadata](https://academic.oup.com/qjmath/article-abstract/os-13/1/83/1520949).

The algorithmic reduction uses tagged elements `(i,v)`, one per available
candidate in a row fiber. One matroid is linear independence of their vector
images; equal vector images are parallel elements, and zero is a loop. The
other is the partition matroid allowing at most one selected element per row.
An independent set of size `d`, followed by row completion, is the witness.
Identical admissible sets can instead be grouped by label with quota `c_y`;
the rank expression becomes

\[
\min_{J\subseteq Y_+}
\left(\dim\operatorname{span}\bigcup_{y\in J}B_y
+\sum_{y\notin J}c_y\right).
\]

This quota form assumes all rows of each grouped label have the same
admissible set. Arbitrary row-specific restrictions require row tags.

Edmonds' intersection theorem supplies the common-independent-set min–max
formula and polynomial algorithms. The original 1979 paper was inspected only
through publisher summary and bibliographic information. The accessible
research paper by Bérczi et al. states Edmonds' theorem as Theorem 2.1,
Section 2; its Theorem 1.1 also supplies an independently inspected polynomial
algorithm under a rank-sum oracle, which Gaussian elimination and partition
counting provide here. [Edmonds, publisher record](https://www.sciencedirect.com/science/article/pii/S0167506008708173),
[Bérczi et al., author preprint](https://arxiv.org/pdf/2209.14516).

## 2. Affine-fiber compression is exact for feasibility

For a prefix class intersected with `U`, linear equations give either an empty
fiber or `B_i=c_i+K_i`. If `b_1,...,b_k` is a basis of `K_i`, retain actual
points

\[
C_i=\{c_i,c_i+b_1,\ldots,c_i+b_k\}\subseteq B_i.
\]

Then `span C_i = span B_i`: subtracting `c_i` recovers every kernel basis
direction, and every affine point lies in the resulting span. Consequently
**every union rank in the Rado–Perfect criterion is preserved** when replacing
`B_i` by `C_i`. Empty fibers remain empty; the zero singleton remains a
nonempty admissible set even though it contributes no rank. This gives at
most `m(d+1)` tagged points, without enumerating an affine fiber of size `2^k`.

This is elementary linear algebra, also the singleton case of rank-preserving
representative families. The published Fomin–Lokshtanov–Panolan–Saurabh paper
defines extension-preserving representative families in Definition 3.1 and
proves the representable-matroid size bound and constructive result in
Theorems 1.1 and 3.7. For singleton families a spanning subset preserves
whether some candidate lies outside any proposed independent extension span.
The general exterior-algebra machinery is unnecessary here.
[Published paper on an author's site](https://fedorvf.github.io/articles/2016/2016b.pdf).

**Boundary:** this compression preserves existence of a spanning choice. It
does not preserve the best deletion robustness among all choices. Robustness
depends on the tuple of selected vectors and their redundancies; a separate
proof would be needed before using the compressed candidate sets for that
optimization. The project's existing `AffineFiber.spanning_points` already
implements these actual translated points.

## 3. Prefix specialization and inverse law

The concurrent mathematical investigation proposes a further specialization
using nested prefix kernels. For supplied `U`, write
`r_ell(U)=dim pi_ell(U)`, and let `P_ell` be the truncated length-`ell`
prefixes of all stored rows whose leaves have length at least `ell`.
Subject to nonempty fibers and `m>=d`, its proposed reduced conditions are

\[
\#\{i:|p_i|<\ell\}+\operatorname{rank}(P_\ell)\ge r_\ell(U)
\]

at each distinct stored depth. This review does not independently certify
that derivation; its natural classification is an elementary nested-kernel
corollary of the exact classical reduction above. A focused search on affine
transversals, nested subspaces and flag transversals did not locate an
inspected theorem giving this exact prefix form. That search result provides
no priority evidence. Merely sharing the words “flag transversal” is
insufficient: rank-partition and flag-base results have different inputs.

Keep the inverse questions separate:

- **A witnessing `U` is supplied:** check its law and apply the classical
  feasibility reduction.
- **`q` is promised realizable by some subspace:** if the proposed prefix
  specialization and the local minimum-realization theorem apply, then
  fixed-label feasibility can use `r_ell=-log2(q_y)` at any stored leaf `y`
  of depth `ell` and a minimum witness rank
  `k=max_{q_y>0} -log2(q_y)`. It must not be described as an unsolved
  fixed-label decision problem simply because a witness is absent.
- **An arbitrary target `q` is supplied:** deciding whether any subspace has
  those leaf-cylinder counts, producing a witness, and handling arbitrary
  restricted representative sets are distinct tasks. This review establishes
  neither general tractability nor hardness for them.

The leaf count vector is a partition-intersection enumerator of an additive
code. The existing `partition-enumerators2015` and `ordered-codes2009` sources
match these algebraic objects, but their inspected statements supply neither
this inverse synthesis algorithm nor a complexity reduction. MacWilliams
identities have their own dual/reflexivity hypotheses; those identities should
not be imported merely because prefix sets partition the space.
[Gluesing-Luerssen, primary preprint](https://arxiv.org/pdf/1304.1207),
[Barg–Purkayastha, primary preprint](https://arxiv.org/pdf/cs/0702033).

## 4. Deletion: known rank thresholds and geometry beyond them

For a fixed chosen tuple `v_1,...,v_m`, deleting row indices `T` leaves
`W_T=span{v_i:i notin T} <= U`. For distinct affine leaf cylinders `A_y`,
the uniform-subspace probability is zero if the fiber is empty, and otherwise
`2^(-rank pi_|p_y|(W_T))`. Every surviving leaf's probability is at least its
baseline probability. Therefore

\[
\operatorname{TV}(q_U,q_{W_T})
=\sum_{y:U\cap A_y\ne\varnothing,\ W_T\cap A_y=\varnothing}q_U(y).
\]

This is the local elementary identity, not a new coding theorem.

The projected row matroid at depth `ell` has rank function
`r_ell(S)=rank{pi_ell(v_i):i in S}`. The minimum row deletions causing a rank
deficit `j` are

\[
\min\{|T|:r_\ell([m]\setminus T)\le r_\ell([m])-j\}.
\]

These are the generalized Hamming weights of the **linear code generated by
the transpose of the projected row matrix**, equivalently nullity thresholds
in the dual projected-row matroid. The first threshold is cogirth / minimum
cocircuit size. Using the primal row matroid's nullity instead would reverse
the intended invariant. Wei's original 1991 paper was checked only at the
publisher abstract/metadata level; the rank formula and code/matroid duality
were inspected in Section 2.2, Theorem 2.1 and Remark 2.3 of the existing
`generalized-weights2024` source. [Wei, publisher](https://ieeexplore.ieee.org/abstract/document/133259/),
[DiPasquale et al., primary preprint](https://arxiv.org/pdf/2406.13658).

Rank-reduction optimization is already an explicit research problem.
Joret–Vetta define it in Section 2 and study partition, transversal and
graphical matroids. Their representation classes and hardness reductions
should not be assumed to apply unchanged to binary prefix-codec design.
The existing Crenshaw–Oxley source also documents binary cogirth hardness.
[Joret–Vetta, primary preprint](https://arxiv.org/pdf/1211.4853),
[Crenshaw–Oxley, author manuscript](https://www.math.lsu.edu/~oxley/gStar_Paper_v2.pdf).

Exact **law preservation** reduces even further. Let `h` be the deepest leaf
hit by `U`. For nested `W<=U`, equality of decoded laws holds iff
`pi_h(W)=pi_h(U)`. Indeed, equal laws give equal positive mass at a depth-`h`
hit leaf, so the rank formula forces equal projected ranks; inclusion then
gives equal projected spaces. Conversely, equal `h`-projections preserve
every shorter hit cylinder, and a subspace of `U` cannot hit an originally
missed cylinder. Consequently the minimum deletions causing **any** positive
TV is exactly cogirth of the depth-`h` projected stored-row matroid. This
elementary local specialization excludes exact-preservation thresholds from
a separate whole-law novelty target, even for unequal depths.
If that projected rank is zero, no deletion can change the law; the minimum
positive-loss budget is absent (or infinite by convention).

For a complete codec with all leaf depths `D`, decoding distinguishes every
ambient vector. In that special case
`TV(q_U,q_W)=1-|W|/|U|=1-2^(-(dim U-dim W))`. Thus the whole objective
reduces exactly to ordinary rank-reduction / generalized-weight data.
Equal-depth examples cannot establish a separate whole-law contribution.

For unequal depths, even the **entire surviving prefix-rank profile** need not
determine loss. Consider leaves `0,10,110,111`, with three printed row words
`100,110,001`. These span `GF(2)^3`; the baseline law is
`(1/2,1/4,1/8,1/8)`. Here printed words use the project's convention: the
leftmost bit is the first prefix coordinate.
Indeed `100+110=010`, so the three rows generate `100,010,001`. Retaining one
nonzero row gives its two-point span with `000`. Both displayed surviving
nonzero words have nonzero prefixes at every depth, hence each projection
has rank one. Their nonzero point decodes respectively to `10` and `110`;
`000` decodes to `0`. This directly yields both exact surviving laws.

| Two-row deletion leaves | Surviving ranks at depths 1,2,3 | Surviving law | TV |
|---|---|---|---|
| `100` | `(1,1,1)` | `(1/2,1/2,0,0)` | `1/4` |
| `110` | `(1,1,1)` | `(1/2,0,1/2,0)` | `3/8` |

Both outcomes occur in the same store, with the same deletion budget. The
first misses total mass `1/8+1/8`; the second misses `1/4+1/8`. Hence rank
profiles alone lose leaf-region information. This example was checked with
the existing independent `counting_law` and exact `Fraction` arithmetic; it
does not prove complexity or novelty of optimizing that information.

There is also an exact useful reformulation. For survivor index set `S`,
take its linear-matroid closure `F={i:v_i in span(v_j:j in S)}`. Keeping all
rows in `F` gives the same surviving space, with no more deletions. Thus
worst-case budget-`t` loss can be searched over flats `F` with `m-|F|<=t`,
scored by the weighted affine-region miss sum above. This is a local
reduction to a flat objective carrying external leaf-region geometry, not
an identified classical polynomial algorithm. Matroid rank interdiction and
weighted-basis interdiction do not automatically solve this nonadditive
objective.

## 5. One recommended narrowed target

**Fix an unequal-depth complete prefix codec, prescribed leaf counts, a supplied
subspace `U`, and an integer deletion budget `t`; choose representatives in
their affine fibers that span `U` while minimizing the worst weighted missed
leaf mass over all common row deletions of size at most `t`.**

Start at `m<=4`, depth `<=4`, and distinguish this design problem from the
already solved supplied-`U` feasibility subproblem. Use the Rado–Perfect
criterion as the feasibility baseline and per-projection generalized weights
as the rank-only baseline. Seek severity thresholds `TV>=tau` with specified
`tau>0`, or the full minimax severity, rather than merely the first positive
loss threshold. Preserve exact leaf identities and report each worst deletion
set. A candidate theorem should either characterize a
tractable unequal-depth family or give a matched reduction showing its
equivalence to an existing optimization problem. An advantage should be
measured against the actual equivalent baseline. A failed search for such a
theorem is not evidence that the target is new.

The parity obstruction for identical `1`-leading rows and single-erasure span
preservation belongs first to binary circuits, binary linear codes containing
the all-ones codeword, and functional parity. Its local proof may be useful,
but should carry no foundational novelty claim before comparison at that
level.

## Inspection and artifact limits

New source records are in `fixed-label-source-records.json`, an array with the
existing catalog entry schema. Existing source IDs above retain their original
catalog records. Full text was inspected for Welsh, Bérczi et al., the
published Fomin et al. author copy, and Joret–Vetta; only stated sections were
inspected in the existing ordered/partition/weight/cogirth sources. Rado and
Edmonds 1979 remain metadata/summary-only, and Wei remains abstract-only.
The Fomin PDF on Lokshtanov's older site has placeholder 2010 journal metadata;
the reviewed source URL instead points to Fomin's correctly typeset published
2016 copy. Cambridge's 2018 online upload of Welsh is not its publication year.

No manuscript, archive, canonical formalism, or existing catalog was changed.
This is a theorem-match review and a checked finite example, not a global
literature completeness claim or a native-query validation.
