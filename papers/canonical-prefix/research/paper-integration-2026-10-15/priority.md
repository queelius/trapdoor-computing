# Priority check for the integrated stopped-tree note

Date: 2026-10-15. Requested baseline: `08e6a7b`, branch
`codex/finite-trapdoor-framework`. This is a bounded primary-source check,
not a new research cycle. The [source catalog](priority-sources.json) records
versions, passages, reading scope, input/objective comparisons, hashes, and gaps.

**Assessment.** The organizing contrast is defensible as a modest synthesis
and observation boundary for an explicit prefix decoder: specifying every
leaf mass admits polynomial homogeneous linear-source synthesis; prescribing
only two grouped totals is NP-complete. A newly checked close antecedent,
Abbe–Alon–Bandeira–Sandon (AABS), makes the hard sparse family exactly a
threshold instance of established minimum-rank linear Boolean classification,
not a new subspace-design problem. The literature inspected here does not
supply the combined stopped-tree contrast as a stated theorem. That limited
finding establishes neither historical priority nor sufficient standalone
publication value. Retain elementary/application framing in the short note.

## The precise established equivalent

[AABS, arXiv v3](https://arxiv.org/pdf/1401.6528v3), §§2.1–2.4, pp. 5–8,
provides the closest new primary match. Its §2.3 defines a linear classifier
of disjoint classes `S1,S2` by `Mx1 != Mx2` for all cross-class pairs.
Equation (19) and Definition 4 identify its minimum rank with ambient dimension
minus the largest dimension of a subspace avoiding `S1+S2`. All these relevant
statements and their accompanying equivalences were read; the equivalence
is direct kernel/rank-nullity algebra, with no deferred proof. The annulus
extremal results in §3 are unnecessary to this match.

For an explicit nonzero list `E subset F_2^D`, take the classification classes
`S1={0}` and `S2=E`. Their sumset is exactly `E`, so

`m*({0},E) = D - max{dim W : W is linear and W intersect E is empty}`.

Let the grouped observer be zero on `{0} union E` and one elsewhere. For
`1<=k<=D`, the dossier's already proved elementary extraction gives

`Pr_U[f_E=1]=1-2^-k for some U`

`iff some k-space avoids E iff m*({0},E)<=D-k`.

The forward bridge counts `|E intersect U|=2^(r-k)-1`. For `h=r-k>0`, a
random linear map from `U` to `F_2^h` has expected forbidden kernel count
`(2^h-1)/2^h<1`; an avoiding kernel contains a k-space. This is the ordinary
first-moment existence method, not a new matroid theorem or a promised
polynomial witness-extraction algorithm. Conversely an avoiding k-space has
only its origin in the zero region. Counting gives minimum realizing rank k.
AABS's random-matrix discussion in §2.3, equation (20), is a close antecedent
to the probabilistic avoidance method; its bound need not be imported to
justify the strict calculation above.

The costs and objectives must remain distinct:

- AABS minimizes classifier rank, equivalently **maximizes** avoiding-kernel
  dimension. For this grouped family, the **maximum feasible exponent** k is
  `D-m*`; the minimum source dimension for one already feasible target is k.
- With explicitly listed classes, forming their sumset uses at most
  `|S1||S2|` additions and polynomial storage. Conversely `E` itself gives
  the two lists `{0},E` without expansion. These are local encoding deductions,
  not complexity statements attributed to AABS.
- The sparse-point trie for `{0} union E` has `O(D(|E|+1))` nodes. Missing
  siblings terminate with label one; only forbidden words extend to depth D.
  Ordinary binary encoding of `(2^k-1)/2^k` uses `O(k)` bits. Thus the
  translation is polynomial for the actual explicit-tree input.
- AABS specifies arbitrary sets and extremal ranks; the read sections do not
  select a general computational input representation or prove NP-completeness.
  Its §5 discusses future probabilistic classification and efficient classifiers.
  It is therefore inappropriate to cite AABS as a theorem about our exact
  law or about the complexity of a prefix-tree representation.

[Geelen–Nelson](https://doi.org/10.1016/j.jctb.2015.08.003), introduction,
pp. 1–2 of the preserved 2015 author version, independently supplies the
critical-number formulation and its graphic identity
`critical(M(G))=ceil(log2 chromatic(G))`. Its definition and graphic comparison
were reread. For `E_G={e_i+e_j:ij is an edge}`, avoiding a `(D-2)`-space is
exactly four-colorability. Thus the grouped hardness remains transferred
coloring hardness, with an explicit polynomial trie encoding and the
higher-rank existence bridge. The earlier dossier inspected the original
Garey–Johnson–Stockmeyer coloring proof; that proof is inherited evidence here,
not newly reread. Crapo–Rota's original chapter remains unread.

## What the easy side adds to code-tree machinery

[McEliece (1996)](https://doi.org/10.1109/18.508834), p. 1080, equations
(4.11), (4.16), Theorem 4.6 and its proof, was reread from the preserved
institutional copy. It gives past projection dimensions and equal-size fibers
and branches for a supplied linear code. This supplies the standard
fair/deterministic one-coordinate structure, not synthesis of an unknown
code from a stopped leaf law. Its trellis-state cost is distinct from source
rank; trellis minimization preserves the code.

For the inverse task, the existing local reduction is exact: the prescribed
leaf masses force each active level to be fair or deterministic; deterministic
next-bit values must interpolate to a homogeneous linear functional on the
ambient prefixes. Each solution supplies a triangular parity-check row with
its own rightmost pivot. Later choices below a stopped leaf cannot re-enter
an internal decoder node, so arbitrary consistent extensions remain safe.
Gaussian elimination gives polynomial synthesis. The dimension formula then
follows from the smallest positive leaf mass. These are standard ingredients
assembled with a short stopping argument. No inspected source has been
verified to state this stopped completion theorem verbatim.

The previous proof-level readings of Forney–Gluesing-Luerssen and Kashyap
remain relevant fixed-code/state-space comparisons, not fresh readings here.
The outstanding Kschischang–Sorokine 1995 full-text gap and the inaccessible
continuation of Sorokine–Kschischang–Durand 1994 §2 remain open. The third new
lead was a bounded attempt to resolve the separate Shankar et al. 2003
finite-automata formulation: the institutional report-list link returns 404,
and the publisher full text returns 403. Bibliographic metadata was recovered;
no theorem-content exclusion follows from that access failure.

## Constrained-code design is an antecedent, not just counting

The preserved [Rameshwar–Kashyap v4 (2023)](https://arxiv.org/pdf/2301.05098v4)
was revisited at Theorem III.1 and its complete proof (p. 8), and §IV-A,
pp. 19–23, including Lemma IV.1's proof and the construction discussion around
Lemma IV.2. The Fourier identity expresses the grouped probability as a sum
of indicator Fourier coefficients on the dual code. Importantly, pp. 22–23
use that structure to design codes with controlled 2-charge constrained
counts; it would be too strong to describe this literature as only evaluating
supplied codes. The structured example still does not provide an arbitrary
prefix-tree inverse algorithm or an exact-law NP-completeness theorem.
Its finite-state constraint representation also must not be silently expanded
to a polynomial-size tree.

The second new lead,
[Rameshwar–Kashyap v2 (2022)](https://arxiv.org/pdf/2205.04153v2),
§§II–IV, has a genuine unknown-linear-subcode objective: maximize dimension
under an RLL constraint and a fixed ambient Reed–Muller code. Theorem III.2
bounds asymptotic rates; Proposition IV.1 and its complete proof give a finite
information-set dimension bound. These inspected results concern all-codeword
containment and largest rate in structured codes. They do not specify a
nontrivial exact fraction under an unknown homogeneous source, minimize seed
dimension, or compare distinct and grouped laws on an explicit stopped tree.
The remainder of the rate-bound proof and channel constructions were not
audited. This is a substantive synthesis antecedent without an equivalent
combined theorem.

## Recommended contribution language and citation metadata

A restrained description is: “For a prescribed explicit prefix decoder, we
characterize and construct homogeneous binary linear sources realizing a
prescribed leaf law. Prescribing only two grouped output probabilities yields
an NP-complete feasibility problem, by an explicit-tree translation of
critical-number/linear-classification structure and coloring hardness.”

This means the **same representation class**, and the same decoder within
each instance. It does not mean one constant finite tree is fixed across all
input instances. The hardness target varies; no fixed-probability hardness,
feasible-input optimization hardness, approximation factor, new quadratic
weight theorem, or native retrieval/security consequence is supported.
The quadratic denominator/rank example is a classical illustrative limitation.
Repeated-label DDG/homophonic refinement and free-codeword optimization remain
known; the earlier sampling audit's source and access qualifications persist.
A polynomial versus NP-complete classification is unconditional; calling the
tasks provably separated would additionally assume `P != NP`.

For a concise bibliography, the following metadata is verified. Preprint
versions below are the texts actually read, not claimed journal versions.

1. Emmanuel Abbe, Noga Alon, Afonso S. Bandeira, Colin Sandon. *Linear Boolean
   Classification, Coding and the Critical Problem*. IEEE Transactions on
   Information Theory **62**(4):1667–1673, 2016.
   DOI [10.1109/TIT.2016.2531085](https://doi.org/10.1109/TIT.2016.2531085).
   Read arXiv:1401.6528v3, 27 June 2015; first arXiv submission 25 January 2014.
2. Jim Geelen, Peter Nelson. *The critical number of dense triangle-free binary
   matroids*. Journal of Combinatorial Theory, Series B **116**:238–249, 2016.
   DOI [10.1016/j.jctb.2015.08.003](https://doi.org/10.1016/j.jctb.2015.08.003).
   Read author version dated 12 May 2015. Credit original critical exponent
   to Crapo–Rota via this inspected source; do not imply the original was read.
3. Robert J. McEliece. *On the BCJR trellis for linear block codes*.
   IEEE Transactions on Information Theory **42**(4):1072–1092, 1996.
   DOI [10.1109/18.508834](https://doi.org/10.1109/18.508834).
4. V. Arvind Rameshwar, Navin Kashyap. *Estimating the Sizes of Binary
   Error-Correcting Constrained Codes*. [arXiv:2301.05098v4](https://arxiv.org/abs/2301.05098v4),
   19 April 2023. Cite the version inspected; no journal identity is presumed.

The 2022 RLL preprint and the inaccessible 2003 automata article can stay in
related-work notes rather than expand the short note's core bibliography.
The source catalog provides their verified metadata and exact reading limits.

Three fresh primary leads were selected: AABS, the 2022 RLL preprint, and the
Shankar access attempt. Discovery-only search results were not used for theorem
claims. No new experiment, family, manuscript change, commit, push, publication,
external contact, or spending occurred. Only this report, its catalog, and its
owned source directory were written. This finite check stops with the explicit
priority and access gaps above; missing results are not novelty evidence.
