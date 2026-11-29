# Canonical representatives realize every unrestricted prefix-decoded subspace law

Date: 2026-10-13. Read-only mathematical investigation for the prospectus. Repository inspected: `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`. No repository files were changed.

## Result and scope

**The suggested strict gap between arbitrary subspace laws and freely selected canonical-subset laws does not exist for a complete all-valid finite binary prefix codec.** There is an elementary constructive proof using a basis adapted to a descending filtration. The construction can replace the stored label multiset. It does not preserve prescribed training outputs, label multiplicities, an allowed subset of labels, or a prohibition on storing reject classes.

The algorithm is polynomial **given a basis of a witnessing subspace and an explicit list of prefix leaves**. This is not yet an algorithm deciding whether an arbitrary proposed mass vector is realizable or constructing a witness from that vector alone.

No priority or novelty claim is made. The proof uses standard linear algebra: extend bases along a nested chain, define a linear map on a basis, and use equal-sized fibers of a linear map. It resolves the manuscript's currently unclaimed general-coincidence question, but should be assessed as an elementary theorem/application rather than advertised as a foundational breakthrough.

## Definitions

Let a complete finite binary prefix tree have leaves `c_v` of lengths `ell_v <= L`. Every word in `F_2^L` reaches exactly one valid leaf. Distinct leaves have distinct decoded labels and their own canonical words. A coarser label merging multiple leaves is outside this statement. Write `d(x)` for that leaf's label and `ell(x)` for its length. The canonical representative is

`a_v = c_v followed by L - ell_v zeros`.

Coordinates are read in prefix order. In the exploratory Python checks, the first coordinate occupies the least significant bit; strings below nevertheless display the first coordinate first.

For a linear subspace `U <= F_2^L`, let `q_U` be the law of `d(X)` for `X ~ Uniform(U)`. The empty generating set spans `{0}`.

## Theorem: a pointwise canonical realization

For every `U`, there are a basis `B` of `U` and a linear map `T: U -> F_2^L` such that:

1. `T(b) = a_{d(b)}` for every `b in B`;
2. `d(T(u)) = d(u)` for every `u in U`.

Consequently, `V = T(U) = span{a_{d(b)} : b in B}` is a canonical-subset span satisfying `q_V = q_U`, with `dim V <= dim U`. Every selected label is in the support of `q_U`, although it need not be among the labels of an originally supplied generating-row multiset.

### Proof

For `j = 0,...,L`, define

`S_j = {u in U : ell(u) >= j}`, and `H_j = span(S_j)`.

These give a descending chain

`U = H_0 >= H_1 >= ... >= H_L`.

Choose a basis `B` by scanning vectors of `U` in nonincreasing order of their decoded lengths, retaining each vector that increases the span. Equivalently, construct a basis of `H_L` from `S_L`, then extend it to a basis of `H_{L-1}` using `S_{L-1}`, and continue. Thus, for every `j`,

`B_j = {b in B : ell(b) >= j}`

is a basis of `H_j`.

Define the linear map `T` on the basis by `T(b) = a_{d(b)}`. Fix `u in U` and a coordinate `j <= ell(u)`. Since `u in S_j`, it belongs to `H_j`, so it is a linear combination of basis vectors in `B_j`. Each such vector is truncated only after coordinate `j`, hence `T(b)_j = b_j`. Linearity gives `T(u)_j = u_j`.

Therefore `T(u)` and `u` agree through the whole leaf prefix reached by `u`. Prefix freeness implies that they decode to the same leaf. Finally, uniform input on `U` has uniform image on `T(U)`, because all fibers have the same cardinality `|ker T|`. This establishes equality of decoded laws even if `T` is not injective. QED.

The same argument works over any finite field with a complete field-symbol prefix tree. Completeness can also be weakened to requiring that every point of the particular input subspace reaches an allowed prefix leaf. Those extensions are not needed for the binary result.

## Sharp generator-count corollary

For a realizable law, define

`k = max_{v:q(v)>0} (-log_2 q(v))`.

All positive masses of a prefix-decoded uniform-subspace law are reciprocal powers of two, so `k` is an integer. Then:

- the minimum dimension of a linear subspace realizing `q` is exactly `k`;
- the minimum number of nonzero canonical generators needed to realize `q` is exactly `k`;
- if `k > 0`, a realization uses `k` distinct canonical leaf words;
- if `k = 0`, the law is concentrated on the zero-word leaf; the empty store realizes the algebraic span `{0}`, while a deployment requiring a nonempty store can use one zero canonical row.

**Proof.** Let `m` be the greatest length of a leaf hit by `U`. Project `U` to its first `m` coordinates and pad with zeros. This preserves every decoded value. A hit leaf of depth `m` has mass `2^{-rank pi_m(U)}`, and no hit leaf has smaller mass, so this projected subspace has dimension `k`. Apply the theorem to it. The resulting canonical span has dimension at most `k`; any subspace realizing a mass `2^{-k}` must have dimension at least `k`, since every nonzero probability under a uniform distribution on a `d`-dimensional subspace is an integer multiple of `2^{-d}`. Thus the rank is exactly `k`. Extract a basis from the canonical generating set. QED.

These counts assume freely chosen stored labels and enough distinct keys to supply the rows. They do not assert that a given original multiset can be shortened or replaced without changing the application being represented.

## Polynomial construction from a witness

Input model: an explicit `r x L` basis matrix for `U`, and `n` explicit leaves with their bit prefixes and lengths. The output is a list of at most `r` canonical leaf generators. If the sharp count is desired, first find the deepest hit leaf and perform the projection described above.

The exponential scan of all `2^r` points in the proof is unnecessary:

1. Process leaves in nonincreasing order of length.
2. For leaf `v`, solve the linear equations defining `U intersect class(v)`.
3. If it is empty, skip it. Otherwise express the intersection as `u_0 + K`, where `k_1,...,k_t` form a basis of `K`.
4. The actual points `u_0, u_0+k_1, ..., u_0+k_t` all decode to `v`, and their linear span equals the linear span of the entire affine intersection. Feed these points into ordinary incremental Gaussian elimination, retaining an original point exactly when it increases the span. Record its label.
5. Once all leaves have been processed, the retained original points form an adapted basis `B` of `U`. Return the canonical representatives of their recorded labels, then remove zero vectors/dependencies if desired.

The important detail in step 4 is to use **points of the affine fiber**, not just the kernel directions: a kernel direction can decode to a different, shorter leaf and would not carry the required length weight.

At every length threshold, the processed fiber-point sets span exactly `H_j`; consequently this finite candidate algorithm produces the same adapted-basis property as the proof. Gaussian elimination gives a straightforward polynomial bound, for example `O(n L^3)` field operations with naive implementations and `r <= L`. This is a bound in the explicit-leaf input size, not in the size of a succinctly represented tree.

This construction requires a witnessing `U`. It does not by itself solve inverse realizability from `(tree, q)`.

## Smallest fixed-label counterexample

Use the complete three-leaf tree

| Label | Leaf | Canonical word |
|---|---|---|
| A | 00 | 00 |
| B | 01 | 01 |
| C | 1 | 10 |

Fix the stored output multiset to `{C,C}`. Two legal within-class representatives are `10` and `11`. They span all of `F_2^2`, giving

`q_U(A,B,C) = (1/4, 1/4, 1/2)`.

Any number of canonical C rows is just repeated `10`, whose span is `{00,10}`, giving

`q_can(A,B,C) = (1/2, 0, 1/2)`.

The unrestricted theorem realizes the former law using canonical B and C. The newly introduced B word is `10 XOR 11 = 01`, so the adapted basis changes the stored label multiset explicitly.

This is minimal in maximum depth (2), number of leaves (3), and number of generating rows (2):

- a complete tree of depth at most 1 only observes the first bit; canonicalizing rows preserves whether that projected span has rank 0 or 1;
- with a single generating row, its span consists of zero and that row (or just zero). Its decoded law depends only on its label and the zero-word label, which canonicalization preserves.

A variant with distinct stored labels uses tree `{A=0, B=10, C=11}` and legal rows `A=01, B=10`. Their span has the full Kraft law `(1/2,1/4,1/4)`, whereas canonical rows `00,10` give `(1/2,1/2,0)`.

**Reject limitation:** In the first example, mark B as a reject leaf that may be queried but may not be stored. Even with freedom to store any valid labels A and C, their canonical words span only `{00,10}`. Thus completing an incomplete codec with formal reject leaves does not justify unrestricted canonical realization when those reject representatives are prohibited as rows.

## Why a tempting direct inverse greedy algorithm fails

Knowing the hit labels and `k` does not justify selecting longest hit canonical words until their rank reaches `k`. An exact depth-4 counterexample is:

Leaves, in order:

`00, 010, 011, 100, 101, 1100, 1101, 111`.

Take

`U = span{1000, 0110, 0101}`

so that its eight words are

`0000, 1000, 0110, 1110, 0101, 1101, 0011, 1011`.

Its law is

`(1/4, 1/8, 1/8, 1/8, 1/8, 0, 1/8, 1/8)`, with `k=3`.

Longest-first canonical greedy with numerical low-bit tie order selects `1101,1000,0100`. Their span instead yields

`(1/4, 1/4, 0, 1/4, 0, 1/8, 1/8, 0)`.

For comparison, canonical generators `1101,1000,0110` do realize the target law. In the correct adapted-basis construction, the original point of leaf `010` is `0101`, which is already dependent on `1101,1000`; its truncated representative `0100` is misleadingly independent. This is exactly why independence is tested on original witness points during construction.

This refutes that particular greedy rule, not all possible polynomial inverse-synthesis algorithms.

## Exact and randomized proof checks performed

Independent transient Python implementations were run; no repository test files were changed.

1. Enumerated all complete binary trees of maximum depth `d` and every subspace of `F_2^d`, built the adapted basis by an exhaustive point scan, and checked **pointwise** `d(Tu)=d(u)`, uniform-fiber divisibility, and exact decoded-law equality by integer cross multiplication.

| d | Trees | Subspaces | Pairs checked | Pairs where image dimension decreased |
|---|---:|---:|---:|---:|
| 1 | 2 | 2 | 4 | 1 |
| 2 | 5 | 5 | 25 | 7 |
| 3 | 26 | 16 | 416 | 76 |
| 4 | 677 | 67 | 45,359 | 4,069 |

The tree lists include the single root leaf and all shallower trees.

2. Implemented the polynomial affine-fiber algorithm independently. With seed `20261013`, tested 64 random cases at each maximum allowed depth 5 through 12: 512 cases total, ranks 0 through 8, up to 90 leaves. Enumerated every point of each sampled subspace. All pointwise-decoding, exact-law, basis-rank, and adapted-flag checks passed. Image dimension decreased in 83 cases.
3. Checked the fixed-label example exactly: arbitrary-representative class counts `(1,1,2)` out of four versus canonical counts `(1,0,1)` out of two.
4. Exhaustive search found the failed inverse-greedy witness above already at depth 4.

For a persistent TDD study, retain separate checks for the mathematical pointwise construction, its affine-fiber implementation, sharp generator count after deepest-hit projection, the fixed-label counterexample, reject prohibition, and the failed inverse greedy. Use exact arithmetic; native Ribbon query outputs are a different experimental question.

## Relation to the existing manuscript

- `paper/codec_retrieval.tex:1164` (`thm:realizable`) characterizes laws as images of arbitrary prefix-projected subspaces. The theorem here supplies an additional canonical realization of every such law, under free-label/all-valid conditions.
- `source/construction-note.md:840-846` explicitly states that canonical-subset laws are contained in all-subspace laws, verifies coincidence only for `{1,2,3,3}`, and makes no general coincidence claim. The elementary proof resolves that stated gap. The existing containment statement is true; an implication of strictness would be false in this scope.
- `FINDINGS.md:99-101` records the same scope. No pinned source or manuscript was edited during this investigation.
- The result does not establish the physical stored-word span of a particular native Ribbon build, its actual nonmember distribution, or its relation to the logical programmed-value span. All law claims here are conditional on a uniform draw from the specified abstract subspace.
- It does not settle constrained synthesis for fixed training outputs, representative restrictions, fixed label multiplicities, or forbidden reject labels. The minimal witness above proves that these constraints matter.
- It also does not settle inverse-law membership/synthesis from a proposed mass vector, or the difficulty of optimizing native construction or deletion behavior. Those should remain separate, precisely stated research targets.

## Independent review and persistent evidence

The [independent mathematical review](../reviews/2026-10-13-canonical-independent.md) accepts the theorem and count corollary. Its requested distinct-leaf clarification is now explicit above. It also gives a counterexample for merged reject labels. The [persistent study](../experiments/codec-geometry/README.md) records testable implementations; the [original independent probe](../reviews/canonical-checks.py) is retained as audit provenance. These checks do not establish historical novelty.
