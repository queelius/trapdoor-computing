# Stopped prefix laws and code-tree completion: bounded equivalence audit

Date: 2026-10-15. Audit baseline: `300ebe6`, branch `codex/finite-trapdoor-framework`.
The object audited is `research/papers/canonical-prefix/revision-2026-10-15/paper.tex`.
Source versions, reading depths, access failures, queries, and download hashes are
recorded in [trellis-sources.json](trellis-sources.json).

**Judgment.** The exact inverse theorem is an elementary stopped-code-tree
completion theorem. Its algebra is precisely triangular parity-check completion,
with one additional stopping invariant. It should be presented as fixed-decoder
compatibility and synthesis derived from standard linear-code structure, not as
a new principle of linear-source realization. The pointwise canonical image is
not an application of an arbitrary shortest-span basis theorem: it needs actual
vectors selected by decoder stopping depth. That extra argument is a standard
greedy basis selection on nested spanning families followed by coordinate
agreement. The distinction is mathematically defensible, but the present evidence
does not establish historical priority or a substantial new algebraic technique.

The package can have value as a compact, self-contained problem-specific paper
or technical note, especially with its explicit input model and approximation
boundary. The trellis comparison alone does not justify a strong standalone
novelty claim. The recommendation is conditional on clear problem motivation and
modest framing; it is not a finding that the named venue is likely to accept it.

## Fixed problem and three different meanings of a tree

The input is a complete finite binary prefix decoder with distinct leaf
identities, exact leaf masses, and maximum depth at most `L`. The unknown is a
binary linear code `U <= F_2^L`, sampled uniformly. Optimization is over the
dimension of that unknown code. The optional stronger output is a linear map
`T: U -> F_2^L` preserving the decoded leaf pointwise whose image has canonical,
zero-padded leaf words as generators. Labels are free. No claim about fixed
generator labels, repeated decoder labels, succinct trees, native retrieval,
or security is being audited here.

A full **code tree** has the codeword prefixes as nodes and all codewords at
the common final depth. Sorokine, Kschischang, and Durand explicitly use this
object and describe constructing successors from a supplied code. Their public
preview covers pp. 270-271, including the introduction and beginning of Section
2; the construction in the rest of Section 2 was not accessible.
[Publisher record and preview](https://link.springer.com/chapter/10.1007/3-540-57936-2_44).

A **trellis** merges appropriate prefixes while preserving the complete set of
codewords. A **tree realization** in graphical coding theory instead assigns
fixed coordinate variables to vertices, state variables to edges, and linear
constraint codes to vertices. Its leaves are graph vertices, not decoder
stopping decisions. Kashyap's definitions and minimal realization preserve the
given code, as do Forney and Gluesing-Luerssen's local reductions. Identifying
one of these graph trees with a value-dependent prefix decoder would require a
separate reduction; the word “tree” supplies none.
[Kashyap, Section 2](https://arxiv.org/pdf/0711.1383v1),
[Forney–Gluesing-Luerssen, Sections II-A–C and III](https://arxiv.org/pdf/1203.3115v2).

This difference in objects is real, but it is not itself evidence that the
fixed-decoder problem is new. The next reduction shows how little additional
machinery its exact inverse theorem requires.

## Exact equivalence with triangular parity-check completion

The following is this audit's explicit reduction, not a theorem-content
attribution to an inaccessible source.

For each decoder node `p`, let `Q(p)` be its target subtree mass. Let `m` be the
deepest positive-mass leaf. At every level `1 <= j <= m`, a positive internal
prefix at depth `j-1` is an active parent. The target determines either a fair
level, where every active parent has two children of mass `Q(p)/2`, or a
deterministic level, where every active parent chooses one bit `b_j(p)` with
all of its mass. A mixed level, or any other split, is rejected. Let `F` and `D`
denote the fair and deterministic levels.

At each `j in D`, solve the independent ambient-prefix interpolation problem

`h_j · p = b_j(p)` for every active `p` of length `j-1`.

For any solutions, put into a parity-check matrix `H` the row

`v_j = e_j + sum_{i<j} h_{j,i} e_i`, for each `j in D`,

and put in no row at fair levels. Define

`C_H = {x in F_2^m : H x = 0}`.

The rightmost nonzero position of row `v_j` is `j`. Thus these rows have
distinct rightmost pivots; equivalently, the submatrix in the deterministic
columns, with levels ordered increasingly, is unit lower triangular. Therefore
`rank H = |D|` and `dim C_H = m - |D| = |F|`. These are not necessarily
ordinary leftmost row-echelon pivots.

More concretely, assign independent fair bits at the positions in `F`, then
compute each position `j in D` by `x_j = h_j · x_<j`. This is a linear bijection
from `F_2^|F|` to `C_H`. Every prefix satisfying the earlier checks extends to
a full word: later coordinates are either free or assigned by their own
triangular equation. In particular,

`dim pi_j(C_H) = |F intersect {1,...,j}|`.

This is the ordinary causal/systematic parameterization of a binary linear
code, with information positions interspersed among parity positions. It is
not a minimum-state trellis algorithm.

**The necessary extra stopping lemma.** Suppose the code-tree generation
already assigns every decoder node reached so far its target mass. At the
next level, the chosen row specifies the correct next bit at every active
prefix. Any reachable prefix on which the row is unspecified is below a leaf
where the decoder has already stopped. No extension of that prefix can later
be an internal node of the same prefix tree: a leaf cannot be a proper prefix
of a tree node. Unreachable prefixes remain unreachable. Therefore arbitrary
solutions on the unspecified prefixes preserve the invariant at all later
levels. This proves sufficiency without backtracking.

Conversely, if `U` realizes the target, the restriction
`pi_j(U) -> pi_(j-1)(U)` has kernel dimension zero or one. In the latter case
both next bits occur equally; in the former case the next bit is a linear
functional on `pi_(j-1)(U)`, extendible to the ambient prefix space. Thus it
supplies exactly the deterministic interpolation equations above. Up to
zero-padding after `m`, the following are equivalent:

1. A uniform binary linear source realizes the fixed stopped leaf law.
2. Its positive node masses obey synchronized fair/deterministic branching,
   and every deterministic partial functional is linearly consistent.
3. A triangular parity-check completion of the displayed form realizes the
   stopped law.

This is an exact existence equivalence and a polynomial construction for the
explicit input. It does not say every realizing code has zero tails or is
the same chosen completion. Different extensions can give different full
codes with identical stopped laws.

If `r_j` counts fair levels through `j`, every positive reached prefix at
depth `j` has mass `2^-r_j`. A deepest positive leaf has mass `2^-|F|`, which
is the smallest positive leaf mass. A dimension-`s` uniform source has no
positive event smaller than `2^-s`. Hence the completion has the minimum
dimension `|F| = -log2(min positive leaf mass)`. The root-only case has no
rows, no information positions, and dimension zero.

The construction, its dimension, and the probability bound follow from
linear extension, triangular elimination, and equal-size fibers. The
problem-specific step is the stopping lemma. It is short and necessary;
it should not be inflated into an independent algebraic discovery.

## What the inspected trellis results already supply

McEliece's past-projection formula and equal-outdegree theorem give the
relevant prefix-rank increments. With `U_>j` the subcode zero in its first
`j` coordinates,

`r_j = dim pi_j(U) = dim U - dim U_>j`.

Its one-bit increment gives the one- or two-branch alternative. Equal fibers
give the fair probabilities. This is standard forward code-tree structure.
The source also formulates trellis optimization for a given code, not
optimization of the code dimension itself.
[McEliece, equations (4.11), (4.16), Theorem 4.6 and (4.24), p. 1080](https://authors.library.caltech.edu/records/rr13a-7te87).

For comparison, minimal trellis **state** dimension at a cut is

`s_j = dim U - dim U_<=j - dim U_>j`,

where `U_<=j` is supported on the first `j` coordinates. Thus `s_j` and
`r_j` are different quantities. Trellis minimization changes the state
representation while leaving `U` and `dim U` fixed. Reducing unused source
randomness under a decoder changes the represented code and is not the same
optimization.

The four additional source targets were bounded as follows:

| Source | What was actually read | Consequence for this audit |
| --- | --- | --- |
| Kschischang–Sorokine, *On the trellis structure of block codes* (1995) | Author bibliography and publisher landing record; indexed abstract used only to identify the target. Full PDF access failed. | The original proof-level priority gap remains. Its atomic-generator results are not newly attributed from the abstract. [Author entry](https://www.comm.utoronto.ca/~frank/PUBtrellis.html), [DOI](https://doi.org/10.1109/18.476317). |
| Sorokine–Kschischang–Durand, *Trellis-based decoding of binary linear block codes* (1994) | Public preview pp. 270-271; publisher abstract, references, citation metadata. | Confirms the explicit full code-tree formulation and supplied-code successor construction. The inaccessible continuation of Section 2 prevents a proof-level exclusion of a stopped-tree completion corollary. [Publisher](https://link.springer.com/chapter/10.1007/3-540-57936-2_44). |
| Forney–Gluesing-Luerssen, *Codes on Graphs: Observability, Controllability and Local Reducibility*, arXiv v2 (2012) | Code/minimality definitions; trim/proper definitions; Theorems 2 and 3 with proofs, pp. 5-8; bibliography. | Local trimming and quotient merging preserve the code. Theorem 3 characterizes minimal finite cycle-free realizations. The text explicitly links back to Forney's 2011 shortest-basis approach. It does not eliminate the stopping lemma or the canonical interpolation argument. [Version read](https://arxiv.org/pdf/1203.3115v2). |
| Kashyap, *On Minimal Tree Realizations of Linear Codes*, arXiv v1 (2007; journal 2009) | Section 2, pp. 3-7; Section 3, pp. 8-10, including Theorem 3.4 proof and Corollary 3.5; references. Deferred appendix proofs were not audited. | The state-merging construction preserves external codeword coordinates; its quotient is a state-space quotient. It does not synthesize the unknown code from stopped masses. This is a backward follow from the newer Forney paper, not a direct citation of McEliece 1996. [Version read](https://arxiv.org/pdf/0711.1383v1). |

For bounded forward following of both original seeds, the already obtained
Duursma 2015 preprint was revisited at its introduction and bibliography:
references [9] and [16] explicitly cite Forney 2011 and McEliece 1996.
Its reduced minimal-span forms remain forms of a given row space. The
new Forney–Gluesing-Luerssen source is an additional direct forward citation
of Forney 2011 (reference [6]). This is a small, topic-selected forward
sample, not a complete citation census.
[Duursma](https://arxiv.org/pdf/1509.08376).

## Canonical image: the exact additional argument

The decoder's length `ell(u)` is a function of the word, not the last
nonzero coordinate. Let `S_j = {u in U : ell(u) >= j}` and
`H_j = span S_j`. Select actual vectors greedily in decreasing `ell`,
retaining a vector exactly when independent of previous selections. Then
the selected vectors in `S_j` form a basis of `H_j` for every `j`.

This is the generic greedy basis fact for nested spanning families. Having
an arbitrary basis adapted to the subspace flag is weaker: the vectors
assigned to its `j`th piece must be representatives in `S_j`, so that they
really decode at length at least `j`. For each selected `b`, set
`T(b)` to its own zero-padded leaf word and extend linearly. If `u in S_j`,
write it in the selected basis of `H_j`. Every summand retains coordinate
`j` under this replacement, so `(Tu)_j = u_j`. Applying this through
`j = ell(u)` proves pointwise leaf preservation. Uniform-image fibers then
give equality of laws. This is a filtered linear interpolation argument,
not a new version of minimum-span basis theory.

The recorded counterexample is decisive only against blindly substituting
ordinary shortest-span generators: with `U = F_2^3` and decoder leaves
`{0,10,110,111}`, canonicalizing `{100,010,001}` leaves the span of `{100}`
and changes the leaf law. It does not show that the generic adapted-basis
idea is new or that a coding theorist could not derive the above argument.

There is also a precise obstruction to directly treating the leaf identity
as an ordinary linear state quotient. In this same decoder, `000` and `001`
decode to `0`; adding `110` gives `110` and `111`, which decode to different
leaves. Thus equality of decoded leaves is not a translation-invariant
equivalence relation and need not be the coset partition of a subspace.
The canonical theorem preserves this nonlinear observation; it does not
identify every fiber with a linear quotient class. No experiment is needed
for either three-bit calculation.

## Standard ingredients, residual priority, and value

The fair/deterministic projection dichotomy, uniform fibers, systematic code
parameterization, linear extension, triangular independence, and greedy
selection from nested spanning sets should be credited as standard. The
audit's exact problem-specific assembly consists of (a) deriving the layer
constraints from the fixed stopped law, (b) the no-reentry induction, and
(c) using decoded lengths to choose original representatives before taking
canonical images. The dimension formula is an immediate consequence once
these are in place. Polynomial Gaussian elimination is implementation of
that structure, not an additional complexity-theoretic surprise.

Two materially distinct conclusions follow. **Priority:** unresolved.
The original Kschischang–Sorokine paper and the code-tree construction in
Sorokine–Kschischang–Durand Section 2 were not fully obtained. A separate
automata formulation, Shankar et al. 2003, was located at abstract/metadata
level only and not used to infer theorem contents. No claim excluding an
older partial linear-code-tree completion or stopped-code result is
justified. Even full access to the four selected targets would not prove
absence elsewhere.

**Value:** a modest standalone note remains defensible as a clear
fixed-decoder compatibility problem with a complete solution, constructive
canonical representation, and explicitly constrained approximation result.
However, the exact theorem now has a very short reduction to familiar
linear-code machinery. If the paper's motivation amounts only to presenting
that reduction in new terminology, the contribution is thin and better
treated as a proposition/application in broader work. The canonical
interpolation plus the distinct approximation boundary can make the
package more useful, but usefulness and coherent exposition are separate
from historical novelty. This audit does not assess the hardness proof
anew, the application demand, or venue fit.

No paper, earlier record, archived source, implementation, or test was edited.
No experiments, posting, submission, push, external contact, or spending were
performed. Repository `AGENTS.md` was absent in this worktree; the existing
original-checkout file and the worktree `CLAUDE.md` were read. The finite
search stops here with the access and priority gaps above.
