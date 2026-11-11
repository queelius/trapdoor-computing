# Canonical prefix realization: fresh comparison and inverse characterization

Research date: 2026-10-15. Starting evidence: `8e5249e`, branch
`codex/finite-trapdoor-framework`. This is a new exploration record; the frozen
submission and its evidence were not changed. Source versions, reading depth,
retrieval failures, search queries, and file hashes are in
[prefix-sources.json](prefix-sources.json).

## Assessment

**Continue the compact paper, adding exact inverse recognition and construction.**
The existing pointwise canonical map remains mathematically sound in its stated
scope. Its adapted-basis machinery is classical. The closest newly inspected
trellis sources account exactly for uniform prefix projections and synchronized
branching, but their stated optimization problems preserve a supplied code;
they do not state the paper's decoder-preserving map into canonical leaf words.
This is a bounded comparison, not a historical-priority determination.

The previously open computational boundary is removable: a complete explicit
tree with distinct leaf identities admits polynomial-time recognition and
minimum-rank realization of a prescribed law, without a supplied witness.
The independent derivations in this research cycle establish the theorem below.
The frozen paper's statement that it supplies no polynomial inverse bound was
accurate about that version; it should not survive as a boundary of a revised
paper. Constrained approximation has a different boundary: the nearest-law
problem already encodes nearest-codeword when one prescribes a simple prefix
rank profile. No unrestricted approximation hardness follows from that fact.

These additions strengthen one coherent finite linear-source paper. They do not
establish native retrieval guarantees, fixed-label feasibility, cryptographic
security, a historical first, or likely venue acceptance. The denominator bound
alone is not a strong contribution claim; the exact normal form, synthesis
criterion, and sharply stated constraint boundary are the defensible package.

## Exact model and comparisons

Input is a complete finite binary prefix tree, with one distinct output identity
per leaf. A leaf word `c_v` of length `ell_v <= L` has canonical representative
`a_v = c_v 0^(L-ell_v)`. A source is uniform on a binary linear subspace
`U <= F_2^L`. The decoder stops at the first leaf. Generator labels are free,
and equality of laws means equality for each leaf identity, not a coarsened
output. Input may be an explicit tree or its complete prefix-free leaf list.

The original theorem constructs a basis `B` of supplied `U` and a linear map
`T:U -> F_2^L` satisfying `T(b)=a_dec(b)` for `b in B` and
`dec(T(u))=dec(u)` for every `u in U`. Equal fiber sizes then transfer the uniform
law. Its flag is `H_j=span{u in U: decoded length(u)>=j}`. Greedy selection in
decreasing decoded length selects original points adapted to that flag.
The sharp minimum dimension and number of nonzero canonical generators are
`k=-log2(min positive leaf mass)`.

| Primary source and inspected locus | Proof-level overlap | Remaining distinction |
| --- | --- | --- |
| [McEliece 1996, §§IV, VI](https://authors.library.caltech.edu/records/rr13a-7te87) | Prefix projections, rank-nullity, common layer outdegrees (Theorem 4.6), and span-adapted generators. This supplies the linear algebra behind the inverse theorem's necessity. | The code is input. Minimal trellis realization optimizes its state representation while preserving every codeword, rather than synthesizing an unknown code from a stopped leaf law. |
| [Forney 2010 preprint, §§III–IV](https://arxiv.org/pdf/0910.4336) | Greedy shortest bases, predictable span, and subsystem-basis equivalence (Theorem 3). Adapted bases are established machinery. | Its intervals and support spans are coordinate-defined. Our relevant flag uses the decoder's word-dependent stopping depth, and the image may be a different code. |
| [Duursma 2015, §§2–3](https://arxiv.org/pdf/1509.08376) | Minimal span form, distinct start/end positions, and reduced basis normal forms; proofs of Lemmas 2.1, 2.2, 3.1 and Proposition 3.3 inspected. | Row operations preserve the full row space. They do not by themselves justify replacing a vector by its decoded leaf's padded word. |
| [Barg–Purkayastha 2009, §1-A](https://arxiv.org/pdf/cs/0702033) | Ordered orthogonal arrays require uniform initial-segment projections; ordered code/array duality is relevant background. | The input and objective are ordered code/array parameters, not arbitrary unequal-depth labeled leaf laws or their canonical realization. |
| [Gluesing-Luerssen, §2, (2.12), Theorem 2.4](https://arxiv.org/pdf/1304.1207) | Leaf intersection counts are a partition enumerator. | Compatible-partition code/dual identities do not construct a decoder-preserving image or minimize dimension over all realizing codes. |
| [Saad–Freer–Rinard–Mansinghka 2020, §§2–3](https://arxiv.org/pdf/2003.03830) | Exact fair-bit sampling trees and dyadic probabilities; Theorem 2.1 presents the Knuth–Yao expected-bit characterization. | The sampler tree may be designed and output labels may repeat. Their objective is expected bits, plus preprocessing/space; ours fixes the tree and asks for a linear uniform source and pointwise map. |
| [Shpilka–Tal–Volk 2013, §2.1](https://arxiv.org/pdf/1304.0371) | A parity-decision-tree path fixes affine linear constraints. | General parity trees choose queries adaptively. Here the generator induces one fixed coordinate-query sequence; only stopping is adaptive. That restriction causes layer synchronization. |

The original Knuth–Yao chapter and Kschischang–Sorokine's 1995 trellis paper
were located bibliographically but not read in full in this pass. Claims about
their proof contents are consequently not made. McEliece's inspected text
explicitly attributes and rederives relevant trellis results. The earlier
[2026-10-14 review](../reviews/2026-10-14-paper-prior-art.md) separately compares
Rado–Perfect representative selection; its fixed-label problem is different
from the present free-label source transformation.

### Why a standard minimum-span basis is insufficient

Take `U=F_2^3` and leaves `{0,10,110,111}`. The ordinary minimum-span basis
`{100,010,001}` has singleton support intervals. Canonicalizing its elements
gives `{100,000,000}`. The original leaf law is
`(1/2,1/4,1/8,1/8)`; the new span gives `(1/2,1/2,0,0)`.
Thus a cited shortest-span theorem does not immediately replace the
decoder-adapted selection in the paper. This example distinguishes the
particular basis construction, not the broad classical adapted-basis method.

Ordinary trellis theory does imply the fair-or-deterministic extension lemma
used below. Together with elementary extension of linear functionals, that
lemma gives our inverse theorem. The inspected sources do not formulate the
unknown-code, stopped-tree input problem. The honest attribution is a new
problem-specific derivation from standard code and linear algebra facts, with
historical equivalence still unresolved.

## Exact inverse theorem

Let `q_v` be nonnegative rational leaf masses summing to one. For every tree
node `p`, let `Q(p)` be the total target mass of leaves below it. Let `m` be the
maximum depth of a positive-mass leaf. At level `j`, call an internal node
`p` of depth `j-1` active when `Q(p)>0`.

**Theorem.** A uniform binary linear subspace realizes `q` if and only if, at
each level `1 <= j <= m`, one of the following alternatives holds:

1. Every active parent is fair: `Q(p0)=Q(p1)=Q(p)/2`.
2. Every active parent is deterministic: exactly one child `p b(p)` has mass
   `Q(p)`, the other has mass zero, and the equations
   `h_j dot p = b(p)` over `F_2`, for all active parents at that level, are
   consistent for an ambient linear functional `h_j` on `F_2^(j-1)`.

At least one active parent exists at each tested level, so fair and deterministic
alternatives cannot be confused. In particular, mixed fair and deterministic
positive parents at one level are forbidden. One may instead test that all
positive nodes at depth `j` have the same mass `2^(-r_j)`, where `r_0=0` and
each increment `r_j-r_(j-1)` is zero or one, together with the deterministic
linear equations. These are equivalent formulations.

### Necessity

Write `W_j=pi_j(U)` for the projection onto the first `j` coordinates. Projection
from `W_j` onto `W_(j-1)` is onto and has kernel dimension zero or one.
Uniformity on `U` pushes forward to uniformity on `W_j`.

If the kernel has dimension one, `W_j=W_(j-1) x F_2`. Every reachable prefix
therefore has two equally likely next bits. If the kernel is zero, `W_j` is
the graph of a linear functional on `W_(j-1)`, so all reachable prefixes have
a deterministic next bit. That functional extends to the ambient prefix
space, proving consistency of the equations. Tree nodes whose paths have not
stopped earlier are precisely the applicable prefix events. Consequently the
same choice, fair or deterministic, applies to every active parent at a depth.

### Sufficiency and the absence of backtracking

Start with the single empty prefix. At a fair level append a new independent
fair bit to all previously generated prefixes. At a deterministic level solve
the displayed equations once and set the next coordinate equal to
`h_j dot x_<j`. After level `m`, append zeros. These operations define a linear
map from a uniform seed to a subspace. Each fair step increases its dimension
by one; deterministic steps do not.

Induct on levels. The probability of reaching every tree node at the current
level equals its target `Q(p)`. This holds at the root. A zero-mass parent
remains unreachable. Every active parent splits exactly as prescribed by the
selected alternative, establishing the invariant at its children. A stopped
leaf has already acquired its final mass and imposes no later condition.
All leaf probabilities are therefore correct.

This also explains why an arbitrary solution of a deterministic linear system
is safe. The linear system is imposed on actual ambient prefix vectors, not
on temporary names for seed coefficients. Every future active prefix already
has the required probability by the induction. Changing the functional away
from current active prefixes only changes continuations of branches that have
stopped. Those continuations are never future tree nodes. No later equation
can be invalidated by that choice, so no search over extensions is necessary.

### Rank and sharpness

Let `r_j` count fair steps through level `j`. Every positive node at depth `j`
then has mass `2^(-r_j)`. A deepest positive leaf has depth `m`, so the smallest
positive leaf mass is `2^(-r_m)`. The constructed source has dimension
`r_m = k`. Conversely, if a source of dimension `s` realizes the law, each
positive leaf fiber has at least one of its `2^s` points. Its probability is
at least `2^-s`, giving `s>=k`. Applying the existing pointwise canonical
theorem to the constructed minimum-rank witness gives exactly `k` independent
nonzero canonical leaf words when `k>0`. For the root-only tree, `k=0` and
the zero-dimensional source suffice.

### Input size and costs

Let `n` be the number of leaves, `D` their maximum explicit depth,
`S=sum_v ell_v`, and `B` the total bit length of the ordinary binary rational
numerators and denominators. This is not an oracle or succinct-tree result.
The theorem applies to exact rational targets; feasible positive masses are
necessarily reciprocal powers of two, a stronger condition than dyadicity.

A conservative scalar-bit algorithm first rejects any positive `a/b` that is
not `2^-e` with `e<=ell_v`. Even an unreduced fraction can be checked by taking
the difference of numerator/denominator bit lengths and comparing `b` with
`a << e`; no huge least common denominator is required. Then scale all masses
to denominator `2^D`, sum them bottom-up, and perform the layer tests. The
tree has `n-1` internal nodes, so all deterministic systems together contain
at most `n-1` rows of length at most `D`. Scalar Gaussian elimination and
construction of a seed-to-word generator give the safe bound
`O(S+B+n D^2)` bit operations. This bound describes a suitable implementation,
not an unmeasured optimization claim about the current Python code. The
existing canonical-extraction algorithm gives a conservative combined bound
`O(S+B+n D^3)` when canonical generators are also required.

The construction's rank satisfies `k<=D<=n-1` for a nontrivial complete tree.
If an ambient width `L>D` is supplied in binary, output the width-`D` generator
and implicit zero padding, or charge `Omega(kL)` to emit the full padded
matrix. A bound polynomial only in `log L` cannot include explicit padded
output. A succinctly encoded exponent or compressed tree would be a different
input model and is not covered by the above cost accounting.

## Bounded approximation question and reduction

The next discriminating question was: given a complete explicit decoder and
dyadic target law, is nearest-law fitting hard even for sources with the fixed
profile `rank(pi_j U)=j` through `j=k`, and `dim U=k` in ambient width `k+1`?
The following reduction answers this constrained question affirmatively.

Such sources are exactly graphs
`U_h={(x,h dot x): x in F_2^k}`, with `h in F_2^k`.
Given a binary nearest-codeword instance with generator matrix
`G in F_2^(k x M)`, target `b in F_2^M`, and threshold `w`, let `p_i` be
column `i` of `G`. Repeated columns and the zero column are allowed. Let `P`
be the distinct columns, `N=|P|`, and
`D_p = #{i:p_i=p,b_i=0} - #{i:p_i=p,b_i=1}`.
Choose a power of two `W>=M` with `W<2M` when `M>0`.

Construct the trie of the distinct length-`k` contexts. Every missing sibling
becomes a side leaf; split every context `p` into two final leaves `p0,p1`.
This is a complete prefix tree with `O(M(k+1))` nodes. Give every side leaf `s`
mass `2^(-|s|)`, and set

`q(p0)=2^-k (1+D_p/W)/2`,

`q(p1)=2^-k (1-D_p/W)/2`.

The masses are nonnegative, dyadic, and sum to one; each observed context has
total mass `2^-k`. Each mass needs `O(k+log M)` ordinary binary bits. Construction
and threshold encoding are polynomial in the explicit matrix input. A trie
encoding is economical; an explicit leaf-word list may take `O(M(k+1)^2)` symbols,
which is still polynomial and must be charged if that format is used.

For the source `U_h`, all side-leaf masses already match. At an observed
context `p`, its entire mass goes to the child `h dot p`. Its contribution to
total variation is

`2^-k [1-(-1)^(h dot p) D_p/W]/2`.

If `E(h)=d_H(hG,b)`, then
`sum_p (-1)^(h dot p) D_p = M-2E(h)`. Hence the exact identity is

`TV(q,q_(U_h)) = 2^-k [N/2 - M/(2W) + E(h)/W]`.

Consequently `E(h)<=w` if and only if the TV distance is at most the same
affine expression with `w` substituted for `E(h)`. The additive term is
nonnegative and the coefficient of `E` is positive. Duplicates and zero
contexts cause no exception. A candidate `h` has polynomial length and its
graph law and TV distance can be evaluated exactly on the explicit tree in
polynomial time. The constrained decision problem is therefore in NP as
well as NP-hard, and is NP-complete.

### Closest primary hardness evidence

The original source is Berlekamp, McEliece and van Tilborg, *On the inherent
intractability of certain coding problems*, IEEE TIT 24(3), 384–386 (1978),
[DOI 10.1109/TIT.1978.1055873](https://doi.org/10.1109/TIT.1978.1055873).
Its institutional metadata and abstract were inspected, but its open Caltech
PDF failed retrieval in this session; the original proof was not read.

A directly inspected primary proof is [Xu–Hassibi 2007, §§I and IV](https://arxiv.org/pdf/cs/0702147).
It states binary syndrome decoding as: given binary `H`, syndrome `y`, and
weight bound `w`, find `v` with `v^T H=y^T` and weight at most `w`.
Section IV gives the matching-to-incidence-matrix reduction, explicitly
following the 1978 argument, for a restricted family of parity-check inputs.
The hardness claim used here is worst-case binary decoding; no average-case
claim or expander-decoding claim is needed.

For completeness, the change to generator input is elementary and constructive.
Solve `bH=y`. If inconsistent, use a fixed no-instance. Otherwise take the
rows of `G` to be a basis of `{z:zH=0}`. All syndrome solutions are
`b+hG`, whose weights equal `d_H(hG,b)`. Gaussian elimination has polynomial
cost and a generator basis gives full row rank. This identifies precisely the
hard problem transferred by the reduction, without assuming distinct columns.

### Falsifiers, competing approach, and limits

The essential falsifiers are a counterexample to the TV identity, a non-graph
source satisfying the prescribed profile, or an exponential encoding hidden
in the trie or rational masses. The derivation above addresses each, and
the independent implementation/reviewer should test repeated and zero contexts,
ties, and thresholds on either side of the optimum.

Enumerating `2^k` graph functionals is an exact competing solver. If all `2^k`
contexts are supplied explicitly, a Walsh–Hadamard transform also searches
all correlations in time polynomial in that much larger input. Neither
approach contradicts hardness for a sparse context trie with variable `k`.
This investigation does not supply approximation-ratio hardness: the affine
offset and scaling must be tracked before making such a claim.

**The profile restriction is essential to this reduction.** For example,
contexts `[1,1]` and target bits `[0,1]` give leaves `{0,10,11}` and target
`(1/2,1/4,1/4)`. Every rank-one graph has TV distance `1/4`, whereas the
unrestricted source `F_2^2` realizes the law exactly. Thus the current proof
does not settle unrestricted nearest-law fitting. A precise follow-up would
either find a rank-profile forcing gadget whose size remains polynomial, or
give a polynomial algorithm for unrestricted TV minimization. That is a new
bounded question, not an asserted gap established by search failure.

## Provenance, validation, and reading limits

The local paper, canonical derivation, goal/scope records, and existing source
catalogs were read. The inverse criterion was derived independently in this
literature branch and by the parent investigation before their constructions
were compared. The initial deterministic-context nearest-codeword connection
was proposed in this branch; the parent supplied the bias encoding for repeated
contexts, and this branch independently checked its algebra and bit-size
accounting. These are 2026-10-15 derivations. They must not be attributed
retrospectively to earlier drafts or public manuscripts.

Before the parent reserved code ownership, a transient independent probe
accepted 45,804 realizable tree/subspace pairs through width four and matched
enumerated subspace-law membership on 6,937 reciprocal-power target vectors
through width three (277 accepted). It used the frozen independent-check
module as an enumeration utility and wrote no source file. These preliminary
counts are not a substitute for the parent's saved tests, are not independent
of the utility's enumerator, and do not prove the general theorem. Subsequent
implementation and persistent validation belong to the parent branch.

The search followed backward references from Forney and McEliece to older
minimal-span and trellis work; forward comparison included Duursma's matrix
formulation. Alternative searches covered ordered arrays, finite linear
sources, exact random generation/DDG trees, and parity decision trees. The
nearest-codeword search followed the 1978 citation to its original institutional
record and a later primary proof reproducing the reduction. Not every cited
reference was obtained or read; the JSON marks partial, abstract-only, and
failed-access items individually. No claim of exhaustive literature coverage,
priority, or a previously unknown general adapted-basis principle is justified.
