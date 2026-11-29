# Grouped labels: codes, subspace avoidance, and quadratic restrictions

Date: 2026-10-15. Baseline: `9186ad6`. Bounded literature gate; no implementation or experiment was added. Source versions, exact reading coverage, access issues, searches, and SHA-256 hashes are recorded in [codes-sources.json](codes-sources.json).

## Assessment

The strongest match is **the critical-number problem for binary matroids**, not merely weight-enumerator terminology. A natural two-label family is exactly equivalent to finding a subspace avoiding an explicitly listed nonzero set, even when the realizing rank is unrestricted. The equivalence is proved below, including the higher-rank case. Sparse forbidden points admit an explicit complete prefix tree of polynomial size. Thus standard graph-coloring hardness reaches the actual explicit-tree model without a prescribed-rank promise.

Quadratic labels supply a second, different benchmark. Their restriction weights obey classical quadratic-form laws. These laws give examples whose minimum source rank exceeds the exponent of the reduced probability denominator. Such examples do not themselves constitute a new quadratic-form result.

Recommend at most these two families for the parent to select after this gate:

1. Sparse forbidden sets with target `1 - 2^-k` (or the label-complemented target `2^-k`): a direct classical-equivalence and complexity boundary.
2. Quadratic Boolean labels: a structured rank-spectrum benchmark, with a clear classical baseline and an elementary unbounded denominator/rank gap.

The comparisons establish close mathematical matches. They do not establish historical priority for the stopped-tree formulation or its reductions.

## Model and indispensable distinctions

Write `f = g o d : F_2^D -> {0,1}`, where the complete explicit prefix tree has maximum depth `D <= L`. For a linear source `U`, projection onto the first `D` coordinates is uniform on its image and cannot increase dimension; zero-padding that image preserves the decoder law. Hence minimum-rank questions reduce to `L = D` without an affine shift.

For `r = dim U`, the objective is

    |U intersect f^-1(1)| = p 2^r.

This is unknown-subspace design. Computing the left side for a supplied code, transforming its enumerator to a dual enumerator, or recognizing a supplied refinement to distinct leaf probabilities is a different task.

The zero vector belongs to every source. Since rank zero is permitted, `p = f(0)` always has optimum zero; the opposite endpoint is impossible. The target `p = 1/2` is feasible exactly when some `x` has `f(x) != f(0)`, in which case `span{x}` has optimum one. Consequently endpoint normality results and arbitrary fixed-rank results cannot be imported without accounting for rank freedom. A nontrivial reduced target `a/2^k`, with odd `a`, forces rank at least `k` but need not have optimum `k`.

## Matched primary statements

| Source and inspected location | Relevant statement | Match and limit |
| --- | --- | --- |
| [Gluesing-Luerssen, arXiv:1304.1207v1](https://arxiv.org/abs/1304.1207), §2, (2.12), Theorem 2.4 and proof, pp. 6–7 | A partition enumerator records `|C intersect P_i|`. For compatible dual partitions, its MacWilliams transform yields the dual-code enumerator. | Our two grouped counts are precisely partition-enumerator coefficients. The theorem relates a supplied code and its dual; it is not a general construction algorithm for an unknown code with specified grouped counts. The two-cell grouping need not itself be Fourier-reflexive. |
| [Rameshwar–Kashyap, arXiv:2301.05098v4](https://arxiv.org/abs/2301.05098v4), §III-A, Theorem III.1 and proof, printed pp. 7–8 | For any linear code `C` and constraint set `A`, `|C intersect A| = |C| sum_{s in C^perp} hat(1_A)(s)` with normalized Fourier coefficients. | This is an exact alternative expression for our scalar probability. The authors explicitly note potential code-design uses when the Fourier structure is simple. Their theorem alone does not solve arbitrary unknown-code inverse design. Their constrained subset `C intersect A` need not be linear. |
| [Geelen–Nelson, author version dated 2015-05-12](https://www.math.uwaterloo.ca/~apnelson/trianglethreshold.pdf), introduction, pp. 1–2 | The critical number is the minimum codimension of a flat disjoint from the represented nonzero set. For a graphic matroid it equals `ceil(log2 chromatic(G))`. | This is exactly the subspace-avoidance problem below. The paper attributes the concept to Crapo–Rota's critical exponent; their original chapter was not obtained or read in this pass. The paper's triangle-free density theorems are not used. |
| [Canteaut–Daum–Dobbertin–Leander 2006](https://www.rocq.inria.fr/secret/Anne.Canteaut/Publications/Canteaut_et_al06.pdf), Definition 5 and §4, especially Algorithm 1 and Lemmas 30–32 | Normality asks for a constant restriction to an affine flat of designated dimension; their algorithm combines constant flats to enumerate affine restrictions. | This is established unknown-flat search, not merely evaluation on a supplied subspace. Affine translates and a designated dimension matter. §4.4 analyzes expected running time for random Boolean functions; it does not furnish a worst-case polynomial algorithm in explicit-tree size. |
| [Carlet, author-hosted preliminary monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf), §5.2.1, Proposition 55 and Theorem 10, pp. 194–196 | The weight of a quadratic Boolean function is determined by whether it is constant on its polar radical, and otherwise by polar rank and a sign; the Dickson forms describe the alternatives. | These are classical results, with a self-contained proof of the weight law in the inspected text. Applying them to `q` restricted to an unknown linear subspace gives the benchmark below. The book's affine equivalence transformations cannot be silently used as origin-preserving source transformations. |

The scalar Fourier identity is valid for arbitrary `A`, without a two-cell reflexivity assumption. It expresses the remaining search as finding a dual subspace with a specified sum of Fourier coefficients. It does not remove the combinatorial search.

## Exact critical-number equivalence, including unrestricted rank

The following is a local derivation from standard subspace avoidance and a first-moment argument, not a theorem attributed verbatim to the cited sources. The threshold observation was developed here; the parent supplied the higher-rank argument, which this branch independently checked.

Let `E` be any explicitly listed subset of `F_2^D minus {0}`, choose `1 <= k <= D`, and set

    f_E(x) = 0 when x belongs to E union {0}, and 1 otherwise,
    p_k = 1 - 2^-k.

The following conditions are equivalent:

1. Some uniform linear source of any rank realizes `p_k` under `f_E`.
2. Some `k`-dimensional subspace is disjoint from `E`.
3. The minimum codimension of a subspace avoiding `E` is at most `D-k`.

Whenever they hold, the minimum realizing rank is exactly `k`.

**Proof.** A `k`-space disjoint from `E` has exactly one zero-labeled point, its origin, and therefore realizes `p_k`. Conversely, any realizing `r`-space has `r >= k`, by the reduced denominator, and

    |E intersect U| = 2^(r-k) - 1.

Put `m = r-k`. Choose a uniformly random linear map `A: U -> F_2^m`. Each fixed nonzero point is in its kernel with probability `2^-m`. The expected number of points of `E intersect U` in the kernel is

    (2^m - 1) 2^-m < 1.

Thus some map has a kernel avoiding every forbidden point. Its kernel has dimension at least `r-m = k`; a `k`-subspace of that kernel also avoids `E`. The case `m=0` simply says that `E intersect U` is empty. This proves the equivalence and the optimum. Complementing both output labels gives the corresponding `p=2^-k` family.

To match the matroid convention, let `V = span(E)` have dimension `s`, possibly smaller than `D`. Avoidance inside `V` and avoidance in `F_2^D` have the same minimum codimension: extend an avoiding subspace of `V` by a complement of `V`; in the other direction, intersection with `V` has codimension no greater than the original codimension. Thus nonspanning representations cause no gap.

**Graph interpretation.** For a simple graph on `D` vertices, take `E = {e_i + e_j : ij is an edge}`. A map `H: F_2^D -> F_2^c` has kernel disjoint from `E` exactly when the vertex labels `H(e_i)` form a proper coloring with at most `2^c` colors. Every such coloring extends linearly to `H`. Taking `c=2`, `k=D-2`, gives graph 4-colorability. The parent owns the original coloring-hardness source and the complete complexity statement in [hardness.md](hardness.md); this branch does not substitute a prescribed-rank claim for unrestricted feasibility.

**Explicit-tree cost.** Construct a trie of the full-length words in `E union {0}`. Give these terminal words label zero. Every missing sibling branch terminates immediately with label one. This is a complete prefix tree, computes exactly `f_E`, and has `O(D(|E|+1))` nodes. Its zero words remain distinguishable as tree leaves even though their output label is shared. The fraction `(2^k-1)/2^k` has `O(k)` ordinary binary encoding length. Both labels occur in the graphic reduction once harmless small-instance padding is made. No circuit, membership oracle, or exponentially expanded truth table is hidden in this construction.

This directly overcomes the main obstacle to reductions from succinct predicates: a small circuit generally cannot be expanded to an explicit tree at polynomial cost. A short Hamming-distance formula, an arbitrary CNF, or a compact quadratic polynomial does not by itself justify an explicit-tree hardness reduction. Explicit sparse accepted points can also be encoded by a trie with opposite default labels. For unequal-depth accepting prefixes, a subspace may meet a whole cylinder; the sparse-point avoidance proof then needs a new argument.

## Quadratic restriction benchmark

Let `q: F_2^D -> F_2` have algebraic degree at most two. For a subspace `U` of dimension `r`, the pullback of `q|_U` along a linear basis is again quadratic. Let its polar form have rank `2t`, so its radical has dimension `r-2t`. Proposition 55 yields:

    Pr_U[q=1] = 1/2,                         if q|_U is nonconstant on its radical;
    Pr_U[q=1] = 1/2 +/- 2^(-t-1),            otherwise.

The sign requires the quadratic form's type; polar rank alone is insufficient. Constant restrictions are included by `t=0`. These are restrictions through the origin: arbitrary affine translation from a normal-form theorem is not an allowed replacement source.

**Local consequence.** On `F_2^4`, take `q=x_1 x_2 + x_3 x_4`. The two independent products are one with probability `1/4`, so their sum modulo two is one with probability `2(1/4)(3/4)=3/8`. Rank below three is excluded by the denominator. A three-dimensional quadratic restriction has weight in `{0,2,4,6,8}`, never three. Hence the minimum realizing rank is four, whereas the reduced denominator exponent is three.

More generally, for `q_m = sum_{i=1}^m x_(2i-1) x_(2i)` on `F_2^(2m)`, independence gives bias `E[(-1)^q_m]=2^-m`, and therefore

    p_m = 1/2 - 2^(-m-1) = (2^m-1)/2^(m+1).

A restriction with this probability must have polar rank `2m` by the displayed weight law. Its dimension is at least `2m`, achieved by the whole space. For `m>=2`, the gap from the denominator exponent is `m-1`. This is a corollary of classical quadratic weights, not a claimed new classification.

A full-depth tree displays these Boolean functions with `2^(2m)` leaves. That is a valid explicit instance and a useful structural benchmark, but the compact formula must not be mistaken for a polynomial-size tree as `m` grows. This gate has not classified all attainable signed restriction types for an arbitrary supplied quadratic form; a complete treatment would compare directly with quadratic-space embedding theory.

## Coverage and handoff

Five sources support the comparisons; a sixth original article, Garey–Johnson–Stockmeyer (1976), was downloaded and handed to the parent before this branch read its proof. The parent inspected its coloring proof and records it separately. The source record distinguishes that handoff from this branch's reading.

The findings justify testing the two proposed families. They do not justify claiming that code enumeration solves unknown-code design, that normality at a specified affine dimension proves the rank-free endpoint problem hard, or that a succinct Boolean predicate automatically yields an efficient explicit-tree reduction. No literature-search absence is used as novelty evidence.
