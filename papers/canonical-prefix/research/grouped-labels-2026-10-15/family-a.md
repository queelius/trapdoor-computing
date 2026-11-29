# Family A: sparse forbidden points and the critical number

Status at derivation: proof proposed; independent review and exact checks
pending. This is a reduction to an established problem, not a new matroid
algorithm. The final decision and validation records supersede this dated
working status without changing the proof below.

## Fixed family and exact characterization

Fix D>=1 and an explicitly listed set E of distinct nonzero words in F_2^D.
The fixed decoder label is f(x)=0 precisely on {0} union E, and 1 elsewhere.
Encode this by the trie of those forbidden words: keep their paths to depth D
and make every missing sibling a leaf labeled 1. All forbidden leaves have
depth D and label 0. This is a complete prefix tree with at most
1+D(|E|+1) internal-node candidates, O(D(|E|+1)) total nodes and
O(D^2(|E|+1)) bits if every leaf stores its word separately.

For 1<=k<=D, set p=1−2^(-k). The following are equivalent:

1. Some uniform linear subspace, of any dimension, realizes p.
2. A k-dimensional linear subspace W has W intersect E empty.
3. The binary-matroid critical number of E is at most D−k.

Whenever feasible, the minimum source dimension is exactly k.

Here the critical number is minimum codimension of an avoiding linear
subspace. The usual definition uses the span of E as its ambient space;
extending by a direct complement shows that minimum codimension is unchanged
if E does not span F_2^D. This includes E empty, with critical number zero.
Geelen–Nelson's introduction gives the classical definition and its graphic
specialization, with earlier credit to Crapo–Rota.

## Round 1: remove the higher-rank escape

An avoiding k-space has exactly one zero-labeled word, the origin, and hence
realizes p. Conversely suppose U of dimension r realizes p. Counting gives

    1 + |E intersect U| = 2^(r−k).

The left side is positive, so r>=k. Put h=r−k. If h=0, U already avoids E.
If h>0, take a uniformly random linear map A:U -> F_2^h. Each nonzero
e in E intersect U satisfies Pr[Ae=0]=2^(-h), irrespective of correlations.
Thus

    Pr[ker A meets E intersect U] <= (2^h−1) 2^(-h) < 1.

Some kernel avoids E and has dimension at least r−h=k; choose any k-space
within it. The argument is existential and does not claim that sampling A
finds it with a polynomial expected number of trials: this lower bound on
success probability is only 2^(-h). It supplies the converse needed for
unrestricted feasibility. The ordinary denominator lower bound proves
minimum rank k.

The direct method is therefore exactly subspace avoidance. In the refinement
method a k-dimensional witness puts mass 2^(-k) on the forbidden leaf 0,
zero on all other forbidden leaves, and the remaining mass on the complement
leaves according to its projections. Finding that feasible refinement encodes
the same avoiding subspace. The existing leaf checker does not bypass it.

## Graph specialization and polynomial reduction

Let G be a simple graph on D vertices, D>=3, and

    E_G = {e_i + e_j : ij is an edge of G},    k = D−2.

A proper coloring by the four vectors of F_2^2 defines a linear map
A:F_2^D -> F_2^2 by its values on the standard basis. No edge vector lies
in its kernel; the kernel has dimension at least D−2 and contains an
avoiding k-space. Conversely an avoiding k-space W has a two-dimensional
quotient F_2^D/W. Giving vertex i the image of e_i is a proper four-coloring.
Combining this with the extraction proof gives

    grouped feasibility for (T_G,g_G,1−2^(-(D−2))) <=> G is 4-colorable.

The [checked original hardness premise](literature/hardness.md) supplies
NP-completeness of 3-colorability and the elementary universal-vertex bridge
to 4-colorability. D is polynomial in graph size; the trie has O(D(|E_G|+1))
nodes, and the target numerator/denominator have O(D) ordinary binary bits.
There is no exponential truth-table expansion, succinct-circuit input,
rank-profile promise, or change to the fixed grouping.

The basis verifier in [model.md](model.md) is polynomial. Thus the general
two-label exact problem is NP-complete, already in this explicit-trie family.
The dimension-bounded decision problem is NP-complete as well, by asking for
rank at most k in the same instances. Computing the minimum rank with an
infeasibility outcome is NP-hard. This does **not** prove hardness of computing
minimum rank under a promise that every input is feasible; the feasible
instances of this particular family all have optimum k.

## Round 2: falsification and stop condition

The named vulnerabilities are (i) higher-rank witnesses escaping subspace
avoidance, (ii) bit-order or trie mistakes, and (iii) accidental affine-source
or succinct-input substitution. The declared finite checks compare the full
law spectrum with avoidance for all E through width three, and all five-vertex
graphs at target 7/8 with an independent four-coloring oracle. A direct
refinement check on full-depth small instances tests the old oracle separately.
Proof review must check the strict union bound and the explicit encoding costs.

If these survive, stop: the result is an exact translation of critical-number
structure and ordinary coloring hardness. It explains a real complexity
boundary from the distinct-leaf problem, but supplies no faster algorithm,
new matroid theorem, approximation hardness, or native retrieval guarantee.
