# Independent mathematical and significance review

Reviewed on 15 October 2026 against baseline `9186ad6`, in the existing
`codex/finite-trapdoor-framework` worktree. This review owns only this file and
the supporting files in `reviews/math/`. It does not review or certify the new
experiment implementation. The reviewed-file hashes are in
[reviewed-files.json](math/reviewed-files.json).

**Verdict.** The two family characterizations and the general explicit-tree
NP-completeness claim are mathematically sound under the stated homogeneous,
uniform binary-source model. I found no high- or medium-severity defect. In
particular, the higher-rank escape in Family A is closed, and the signed
spectrum in Family B is complete. The contribution is a useful complexity
boundary and illustration, with limited independent novelty established by
this investigation.

| Finding | Severity and disposition | Exact correction |
| --- | --- | --- |
| The original `model.md` described a denominator `2^D` as having at most `D` ordinary binary bits. It has `D+1`, including when `D=0`. | Low; reported to the coordinator and corrected during this review. The complexity result was never affected. | `model.md`, certificate paragraph: use “at most D+1 ordinary binary denominator bits.” The reviewed final text does so. |
| Consequential mathematical defects | None found. | No further proof correction required. |

**Model and certificate audit.** The source reduction from width `L` to width
`D` is valid because every fiber of a linear projection has the same size.
It preserves uniformity on the image, the grouped law, and the dimension
upper bound. Zero extension proves the converse. Consequently an at most
`D`-vector basis of `D`-bit words is a sufficient certificate even if `L` is
encoded in binary. Explicitly printing its zero tails would incur the
separately acknowledged `O(Lr)` output cost.

For a leaf word `v` of length `d`, a basis matrix gives a linear system for
the seed coefficients whose right side is `v`. If inconsistent, its mass is
zero; otherwise its mass is `2^(-rank(pi_d U))`. The consistency test is
essential: membership of zero in every source does not imply membership of
every prefix cylinder. Conversely a cylinder containing only the source's
zero word still has positive mass. A common denominator `2^D` converts every
leaf contribution to an integer. Their grouped sum is at most `2^D`.
Comparison with an input rational `a/b` can therefore use cross products with
`O(D + bitlength(a) + bitlength(b))` bits. Gaussian elimination, certificate
length, and exact arithmetic are polynomial in the explicit input. The same
argument verifies an upper bound on dimension; it does not claim that a
candidate is globally optimal.

The root-only tree, rank zero, non-dyadic targets, and constant laws are handled
correctly. At an endpoint only `p=f(0)` is possible, and it has optimum zero.
For `0<p<1`, a reduced denominator `2^k` forces rank at least `k`, but no
stronger generic minimum-rank formula follows. In the distinct-leaf
reformulation the conditions must include an entire probability law and the
existing inverse criterion, not merely reciprocal-power leaf masses. The
reference to that criterion makes the current formulation sound. The existing
canonical linear map preserves each leaf, hence preserves its grouping; its
application to a minimum grouped witness justifies canonical-span enumeration.

**Family A audit.** With zero label on `{0} union E`, any rank-`r` realization
of `1-2^-k` has

`|E intersect U| = 2^(r-k)-1`.

The denominator bound gives `r>=k`. For `h=r-k>0`, a uniformly random linear
map `A:U -> F_2^h` annihilates each fixed nonzero vector with probability
`2^-h`. Thus the expected number of forbidden points in its kernel is
`(2^h-1)2^-h<1`. An integer-valued nonnegative count with expectation below
one must be zero for some map. The kernel's dimension is at least `k`, even
when the map is singular. Taking any `k`-subspace of that kernel proves the
required implication. Independence of the forbidden-point events and
surjectivity of `A` are unnecessary. The `h=0` case is immediate. This checks
the precise issue that a prescribed-rank reduction alone would leave open.

The critical-number statement also survives nonspanning sets. If
`V=span(E)`, an avoiding subspace in `V` can be extended by a complement of
`V`. In the reverse direction, intersecting any ambient avoiding subspace
with `V` cannot increase its codimension. Hence the two minimum codimensions
coincide. The empty set has value zero under the explicitly stated convention.
For `E` equal to all nonzero words the positive targets fail, as they should.
No affine flat is substituted for a subspace through zero.

The explicit trie retains the paths of `{0} union E` and terminates each
missing sibling with label one. This gives exactly the stated labeling and
a complete tree of `O(D(|E|+1))` nodes; it neither enumerates the whole ambient
cube nor relies on a membership circuit. Storing leaf prefixes separately
has the stated conservative `O(D^2(|E|+1))` bit bound. The target fraction has
ordinary binary length `O(k)`. The zero path ensures the claimed maximum
depth even for `E` empty.

For the graph specialization, assigning the four elements of `F_2^2` as
colors gives a linear map whose kernel avoids every edge vector. Its kernel
may be larger than `D-2`, which is harmless because a subspace of that exact
dimension can be selected. Conversely the quotient by an avoiding
`(D-2)`-space has four elements and gives a proper vertex coloring. The
universal-vertex reduction from 3-colorability to 4-colorability is valid;
adding isolated vertices handles `D>=3`. Together with the certificate audit,
this proves unrestricted feasibility and dimension-bounded decision
NP-complete in the stated explicit-tree model.

The limitations in `family-a.md` are correct and necessary. The reduction
does not establish hardness for a globally fixed tree, for an exact target
fixed independently of the instance, for a promise of feasible inputs, or for
approximation. Here “fixed tree/grouping” means supplied in the input and held
fixed while choosing the source. Computing an optimum with an infeasibility
outcome is NP-hard; the feasible instances produced by this particular
reduction all have known optimum `k`.

**Family B audit.** Restriction along a linear basis remains quadratic with
zero constant term. For its alternating polar form of rank `2s`, let `R` be
the radical and `S=sum_x (-1)^Q(x)`. Expanding `S^2` by the difference
`a=x+y` gives

`S^2 = sum_a (-1)^Q(a) sum_x (-1)^B(x,a)`.

The inner sum is `2^r` exactly on `R` and zero elsewhere. Since `Q|R` is
linear, its sign sum is zero when nonzero and `|R|` when zero. This proves
balance or bias of magnitude `2^-s` and therefore the stated probability
law. If `s=0`, zero constant term permits the constant zero function and
nonzero linear functions, but not the constant one function. For a
nonconstant unbalanced law, polar rank gives the claimed lower bound `2s`.

The signed embeddings are correct. A direct sum of `s` coordinate pairs has
bias `2^-s` and dimension `2s`. The stated two vectors in four coordinates
are independent and all three nonzero vectors in their plane have quadratic
value one. Its bias is `-1/2`. The additional `s-1` pairs are disjoint and
polar-orthogonal to that plane, giving dimension `2s` and bias `-2^-s`.
They use `s+1` ambient pairs, exactly accounting for `s<m`. When `s=m`, any
source with the required polar rank would be the entire `2m`-dimensional
space, whose bias is positive; the upper branch is impossible. Projection
rules out an escape using unused coordinates beyond depth `D`.

These arguments establish all rows, including `m=0`, balanced minimum rank
one for `m>=1`, and the absence of `p=1`. For the whole-space lower branch,
the reduced numerator `2^m-1` is odd, so the denominator exponent is `m+1`
while the optimum is `2m`. The unbounded additive gap and limiting ratio two
are valid. No general factor-two theorem follows. The full-depth tree has
`2^(2m)` leaves; the dossier correctly avoids treating the quadratic formula
as a succinct input representation.

**Small independent arithmetic check.**
[spot_checks.py](math/spot_checks.py) imports no project or oracle module.
It directly counts whole-space weights for `m=0,1,2,3`, checks the stated
four-point plane, and examines all fifteen rank-three subspaces of `F_2^4`
as kernels of the fifteen nonzero linear functionals. Results, recorded in
[spot-checks.json](math/spot-checks.json), are whole-space weights
`0,1,6,28`, plane density `3/4`, and hyperplane weights two on nine spaces
and four on six spaces. Thus none has the three ones needed for `3/8`.
This is a tiny falsification check separate from the analytical proof and
does not replace the coordinator's declared experiment or code review.

**Prior-art audit.** The source comparisons support the modest scope used
in the family files. I independently checked the following decisive passages:

- Geelen--Nelson's introduction gives the disjoint-flat critical number and
  the graphic chromatic-number relation. These directly support the claimed
  match; the density theorems are irrelevant here.
  [Author version](https://www.math.uwaterloo.ca/~apnelson/trianglethreshold.pdf).
- Carlet's Proposition 55 and its preceding proof give the classical
  quadratic-weight law; the subsequent Dickson discussion uses affine
  equivalence. The family proof correctly performs its own origin-preserving
  embeddings. The relevant proposition was also inspected visually.
  [Author monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf).
- The original GJS scan, printed pp. 248--249, contains Theorem 2.1 and the
  3-SAT to graph-3-colorability proof. I visually checked that proof, including
  the clause gadget and both coloring directions. The 4-color bridge is the
  dossier's elementary deduction, not a misattributed GJS statement.
  [Original article scan](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/JohnsonDavid2.pdf).
- Gluesing-Luerssen's equation (2.12), Theorem 2.4 and proof concern enumerator
  transformation for a supplied code. Rameshwar--Kashyap's Theorem III.1 and
  proof give the stated Fourier identity for arbitrary accepting sets; their
  following paragraph explicitly recognizes possible code-design uses. The
  dossier acknowledges that qualification and does not falsely claim that
  these authors studied only evaluation.
- The sampling comparison's essential distinctions agree with the sampled
  original passages: JKM's optimum binary-expansion refinement and restart
  construction; da Rocha--Massey's corrected overhead proof; the Devroye DDG
  recurrence; FLDR's repeated leaf labels; and the pinned entropy-map source's
  multiple prefixes and asserted Shannon equality. The `3/4` depth-two example
  separating free refinement optimization from fixed-tree realization is
  correct. The linear-homophonic affine-coset observation is elementary and
  must remain separate from the source's cryptographic conclusions.

All local path/hash pairs found in the three source catalogs matched their
files: 39 in sampling, 6 in codes, and 1 in hardness. These include repeated
records and supporting artifacts, not 46 distinct papers. The catalogs
appropriately distinguish downloaded versions, internal dates, selected
reading, and access gaps. I did not redo the entire sampling investigation,
audit unrelated source theorems, or recover the original Crapo--Rota or
Knuth--Yao texts. Nothing here establishes first historical priority for the
stopped-tree reduction. No absence-of-search-result argument is justified.

**Scientific significance and investment recommendation.** The strongest
finding is the precise contrast within the same explicit input model:
prescribing distinct leaf masses admits the previous polynomial inverse
criterion, while specifying only their two grouped totals is NP-complete.
The reduction genuinely handles unrestricted source rank and polynomial tree
encoding. Those are meaningful details, not a superficial change of notation.
The `3/8` example then explains concretely why the scalar denominator ceases
to determine minimum dimension.

Nevertheless, the forbidden-point family is exactly critical-number avoidance,
the hardness comes from standard coloring, and the quadratic spectrum is an
elementary specialization of classical weights. The extra arguments are short
and natural once those matches are identified. The present evidence supports
a useful theorem/proposition and example in the existing finite-source note,
not a demonstrated new matroid algorithm, new quadratic theorem, native
retrieval result, or security consequence.

For a peripheral project, I recommend at most one bounded integration revision
after the declared checks and code review finish: add the explicit-tree
complexity boundary, the rank-gap example, and the accurate prior-art framing
to the existing note, then reassess the whole note. This dossier by itself
does not justify a separate long paper or an expanded experimental program.
Completing the reviewed characterization and stopping is a successful research
outcome. This recommendation concerns scientific value; it is independent of
the favorable correctness verdict.
