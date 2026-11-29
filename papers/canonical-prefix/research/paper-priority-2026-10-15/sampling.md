**Sampling comparison, 15 October 2026.** This is a bounded audit of the revision
at baseline `300ebe6`, on `codex/finite-trapdoor-framework`. It compares the
same input throughout: an explicit finite complete binary prefix tree with
distinct leaf identities, exact rational leaf masses, and an unknown source
uniform on a binary linear subspace. The objectives are feasibility, minimum
rank, and optionally generators that are zero-padded original leaf words.
Queries, versions, reading depth, access outcomes, and download hashes are in
[sampling-sources.json](sampling-sources.json).

**Assessment.** The inspected DDG results do not directly solve this fixed-tree
linear-source problem. They do explain the ordinary exact-sampling content,
including an especially close equivalent description of every feasible law:
after deterministic transitions are suppressed, the law has a finite
entropy-optimal DDG tree with each positive original leaf identity appearing
exactly once. Recovering the prescribed physical bit prefixes requires the
additional synchronized-branching and linear-extension conditions in the
revision. Their sufficiency is a short, substantive proof obligation, discharged
by the stopped-path induction; it is an elementary completion lemma rather
than a new entropy bound. Neither that distinction nor this search establishes
historical priority.

The original Knuth–Yao chapter was **not recovered or read**. Its author
bibliography verifies *Algorithms and Complexity*, edited by J. F. Traub,
Academic Press, 1976, pp. 357–428. The same author record describes a later
reprint with additional material; the publisher contents place it at chapter 34,
starting on p. 545 in *Selected Papers on Analysis of Algorithms* (2000).
Author bibliography, preprint index, publisher catalog, and the PRISM record
did not expose an original full-text download in this bounded pass. This is an
access limitation, not a finding that no open copy exists. The 1976 theorem
numbers below are explicitly later authors' attributions, not locations
verified in the original. [Knuth's bibliography, P80, PDF p. 21](https://cs.stanford.edu/~knuth/vita.pdf);
[publisher contents](https://web.stanford.edu/group/cslipublications/cslipublications/site/1575862123.shtml).

The closest inspected texts were:

| Text and exact inspected location | Read depth and matched result | Missing assumption or objective |
| --- | --- | --- |
| [Devroye, *Non-Uniform Random Variate Generation* (1986), chapter XV](https://luc.devroye.org/chapter_fifteen_1.pdf), §2.1 p. 771; Theorem 2.1 and proof pp. 772–773; Theorem 3.1 and proof pp. 778–779 | Author-hosted scan; both indicated proofs read, with equations visually checked. This is Devroye's authored exposition of results credited to Knuth–Yao, not the original chapter. Optimal DDG trees are characterized by binary-expansion leaf counts; the construction checks available node counts at each random-bit depth. | Tree shape and locations of output labels are design choices. No binary-linear embedding into prescribed physical prefixes is part of the theorem. |
| [Saad–Freer–Rinard–Mansinghka, FLDR (2020), publisher PDF](https://proceedings.mlr.press/v108/saad20a/saad20a.pdf), §2 PDF pp. 2–3; Theorem 2.1, Example 2.2, Definition 2.4; §3 Theorem 3.2 statement | Model and relevant statements read; FLDR correctness proof and experiments not audited. DDG edges consume independent fair bits, labels can repeat, and a label probability sums its leaf weights. | The tree is synthesized from a probability list. Its compressed depth may use back edges, so that notion must not be substituted for finite fixed seed dimension. |
| [Draper–Saad (2026), author PDF](https://www.cs.cmu.edu/~fsaad/assets/papers/2026-DraperEtAl-TIT.pdf), §II-A–B, numbered pp. 5–6, equations (1)–(4), Theorems 1–2 | Definitions and theorem statements read. Theorem 1 attributes its equivalent optimality conditions to Knuth–Yao Theorem 2.1; Theorem 2 attributes the entropy bounds to their Theorem 2.2 and corollary. This 28-page author file includes a supplement. | Its optimization ranges over all DDG trees for the same law. Its new rejection-sampling results are unrelated to source-subspace synthesis and were not audited. |
| [Chan–Kashyap–Vippathalla–Zhou (2019), arXiv v1](https://arxiv.org/pdf/1901.05817v1), §II equation (1), PDF p. 2; Appendix B equal-fiber argument and Appendix C basis representation, PDF p. 7 | Model and the specified appendix passages read. A finite linear source is a deterministic linear image of a uniform finite-field vector; equal-size fibers and invertible basis changes preserve the corresponding uniform laws. | Source matrices are given. The optimization is secret-key communication, not fitting a stopped-tree law. Only the linear-source algebra is transferred; no security claim is imported. |

The Devroye proof is the closest construction comparison: binary digits
prescribe numbers of leaves per random-bit level, and the remaining number of
internal nodes satisfies a simple recurrence. That establishes a suitable
fair-bit tree without fixing which original bit words must denote its leaves.
The revision's tests retain precisely that additional information. This is a
comparison of the actual proof mechanisms, not a novelty inference from a
missing keyword or citation. The author's [errata](https://luc.devroye.org/errors.pdf),
PDF p. 7, list no correction to the inspected theorems on pp. 772–773 or
778–779.

**Exact reduction to DDG sampling.** The following is this audit's derivation
from the revision's model, not a theorem being attributed to a source. Let
`r_j = dim(pi_j(U))` for a realizing subspace, let `m` be the deepest positive
leaf, and let `J = {j <= m : r_j-r_(j-1)=1}`. Keep only positive-mass nodes of
the fixed decoder. At a level outside `J`, every surviving internal node has
one surviving child. At a level in `J`, each surviving internal node has both
children, with equal conditional masses. Suppress every unary vertex. The
result is a literal finite full binary DDG tree, including a single root leaf
when no fair bit is needed.

Each positive original leaf remains one leaf with its original identity. To
see that compression cannot identify two leaves or make one a prefix of
another, take their first differing original edge. Both children there have
positive mass, so this is a retained fair split. Their compressed paths
therefore diverge before either terminates. A branch already stopped at a leaf
stays a leaf: later levels of the physical source do not add vertices beneath
it. Suppressing levels on other, still-running branches does not change that
fact.

The compressed word of leaf `v` consists of the bits of `c_v` at positions
`J intersect {1,...,ell_v}`. Its depth is `r_(ell_v)`. Uniform linear fibers give
`q(v)=2^(-r_(ell_v))`; equivalently, multiply the half probabilities at the
remaining branches. Hence

`maximum DDG depth = max_v r_(ell_v) = k = -log2(min_{q(v)>0} q(v))`,

`expected fair bits = sum_v q(v) r_(ell_v) = H(q)`.

For a reciprocal-power mass, its finite binary expansion has a single nonzero
digit at that depth. Thus the compressed tree has exactly the leaf-count
pattern in the cited DDG optimality characterization. The entropy conclusion
also follows immediately from the displayed expectation. This is ordinary
exact-sampling optimality, with no entropy improvement to claim.

There are three different costs. Drawing a uniform seed upfront consumes `k`
bits on every trial. Generating only the seed prefix needed for the output
consumes `H(q)` fair bits in expectation. Executing the original decoder reads
`sum_v q(v) ell_v` physical coordinates in expectation, including deterministic
ones. The latter two coincide only when the relevant deterministic-coordinate
overhead vanishes. For example, leaves `0,10,110,111` under the full cube have
`k=3` and expected fair-bit cost `7/4`; inserting deterministic physical levels
can increase physical reads while leaving those two quantities fixed.

Conversely, the ordinary DDG theorem can construct a distinct-label fair-bit
tree for **every** probability list whose positive entries are reciprocal
powers of two summing to one. It cannot thereby place those labels at the
fixed decoder's required bit words. The revision's own counterexamples make
the failure concrete. On the full depth-two decoder,
`q(00)=1/2, q(01)=0, q(10)=q(11)=1/4` is sampled by the DDG code
`0 -> 00, 10 -> 10, 11 -> 11`, but the original physical depth two mixes a
deterministic parent with a fair parent. On the full depth-three decoder,
uniform mass on `000,010,100,111` is an ordinary four-outcome, two-bit sampler;
its required last physical bit is AND, not a homogeneous linear functional.
The first example fails synchronization; the second passes synchronization
but fails parity consistency. These are deterministic mathematical examples,
not new experimental evidence.

**What must be added to the known ingredients.** Write a finite linear source
as `X=ZG`, with uniform seed `Z`. If column `j` of `G` is outside the span of
the earlier columns, the next coordinate is conditionally fair at every
reachable prefix. Otherwise the column relation expresses that coordinate as
one common homogeneous parity of earlier coordinates. This elementary
column-span argument gives the revision's branching lemma without DDG
optimality theory. Its equivalent recursive representation appends either a
fresh fair bit or a fixed linear functional of the existing prefix.

The genuine extra proof obligation is the inverse completion: do conditions
checked only on active internal prefixes extend to one whole linear source,
and can an arbitrary consistent extension block a later level? At deterministic
level `j`, a solution to `h_j dot p=b(p)` defines the next coordinate on the
whole existing prefix space. Inductively every active tree prefix already has
the required mass. Every reachable prefix at this level outside the active
set extends a leaf that stopped earlier; it cannot be a future internal tree
node because the fixed leaves are prefix-free. Values of `h_j` there are
therefore unconstrained forever. This proves that any solution is safe and
explains the absence of backtracking.

This is an additional lemma relative to the inspected statements, but a short
application of linear extension and the tree's stopping property. It is not a
new general finite-linear-source principle. An exact alternative formulation
is: recognize whether the positive part of the prescribed tree can be obtained
from a distinct-label fair-bit DDG tree by inserting physical levels at which
all live nodes follow a single homogeneous parity of their physical prefixes.
The paper's criterion decides that embedding by linear systems. This
equivalence is derived here; no inspected source is claimed to have stated it.

The numerical minimum `k` has a familiar denominator explanation. Any
deterministic mapping of `s` fair bits assigns probabilities in multiples of
`2^-s`; the event of probability `2^-k` requires `s>=k`. Conversely, unrestricted
sampling of this reciprocal-power law needs only `k` fixed fair bits, by the
DDG tree or a partition of a `2^k`-element seed space. The useful constrained
claim is that, whenever the fixed decoder admits a linear realization, a
linear realization reaches this ordinary lower bound and can additionally
have canonical generators.

The canonical part still needs its own decoder-adapted argument. An ordinary
DDG tree returns a label, and extending that output to its padded original leaf
word does not enforce linearity. For the tree `0,10,110,111`, pointwise padding
maps `010` to `000` and `100` to `100`, but maps their sum `110` to `110`.
The pointwise padding operation is therefore nonlinear. The revision asks for
a different linear map that preserves decoded leaves and agrees with padding
on a suitable basis. DDG leaf-count or expected-bit optimality provides no such
basis or homomorphism. The separate audit of adapted-basis literature remains
necessary for that claim's priority.

**Publication significance, separately from historical novelty.** This
comparison supports a modest, focused source-realization note if the fixed
decoder and free-generator-label model are well motivated. The defensible
content is the explicit compatibility characterization, constructive
no-backtracking completion, and canonical realization at the usual minimum
seed size. Calling it a new entropy-efficient sampler, treating `k` alone as
the main contribution, or presenting dyadic representability as new would
overstate it. The necessary algebra is classical and the additional completion
argument is short; its usefulness and clean problem formulation must carry the
significance claim. No venue-acceptance forecast follows.

Historical equivalence remains unresolved. The original Knuth–Yao text was
not read, and this pass did not exhaust alternate linear-code, decision-tree,
or source-synthesis formulations. The later DDG proofs and formulations
actually inspected leave a precise missing condition, but absence from them
does not establish that the condition was never proved elsewhere. No
experiments, manuscript changes, commits, external posting, or contacts were
performed in this audit.
