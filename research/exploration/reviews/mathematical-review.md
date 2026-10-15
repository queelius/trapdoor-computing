# Independent review of exact inverse synthesis and constrained approximation

Review date: 2026-10-15. Reviewer: the composition-literature branch, reviewing
the prefix-literature branch's and parent investigation's derivations and code.
The reviewer did not derive or implement the submitted inverse solver or biased
nearest-codeword embedding. The review independently reconstructed the proofs,
examined the implementation, and built separate finite oracles.

**Disposition: the exact inverse theorem, arbitrary-extension argument, minimum
rank conclusion, and graph-constrained NP-completeness reduction are sound in
the stated model. No blocking mathematical or implementation defect was found.**
This accepts the scoped results, not historical novelty, a tight Python runtime
bound, unconstrained approximation hardness, or a native retrieval guarantee.

Reviewed artifacts:

- [Prefix derivation and source comparison](../prefix-prior-art.md).
- [Inverse implementation](../../experiments/inverse-prefix/inverse.py) and
  [approximation embedding](../../experiments/inverse-prefix/approximate.py).
- The relevant type, affine-fiber and canonicalization routines in
  [codec geometry](../../experiments/codec-geometry/run.py), together with the
  [existing canonical proof](../../derivations/canonical-realizability.md).
- The revised paper's inverse, canonicalization, cost and hardness sections in
  [paper.tex](../../papers/canonical-prefix/revision-2026-10-15/paper.tex).

The saved [independent check script](mathematical-review-checks.py) and
[machine-readable output](mathematical-review-checks.json) record reviewed file
hashes. The evolving manuscript may subsequently differ from that snapshot.
No production or other investigator's files were edited by this review.

## Findings and resolutions

| Severity | Finding | Disposition |
| --- | --- | --- |
| Low, clarified in paper | A claim that a certificate `h` has polynomial length needs the explicit input to bound `k`. A binary ambient width alone need not do so when all leaves stop much earlier. | The revised theorem requires maximum tree depth **exactly `k+1`**. Hence `k` is bounded by the explicit tree size, and the NP certificate argument is valid. All nonempty reduction instances satisfy this restriction. |
| Low, resolved | `O(Mk)` trie size omits the admitted `k=0` boundary. | The paper and synchronized prefix dossier now use `O(M(k+1))` nodes and `O(M(k+1)^2)` leaf-string symbols; synchronization was checked during final integration review. |
| Informational, already delimited | The scalar elimination bound is not a tight bound for the supplied Python API and CLI. | The paper now states binary field-operation cost plus polynomial bit arithmetic and charges padded output. Preserve that distinction; details below explain the implementation overhead. |

No high- or medium-severity finding remains. In particular, no hidden need for
backtracking or exponential enumeration was found in exact synthesis.

## Independent proof audit: inverse criterion

For each depth `j`, the projection `W_j -> W_(j-1)` of a binary linear space
is onto with kernel of dimension zero or one. Its fibers have equal sizes.
In the one-dimensional case, every reachable prefix has both possible next
bits with equal conditional probability. In the zero-dimensional case,
`W_j` is a graph of a linear functional on `W_(j-1)`. Extending that functional
to the ambient prefix space gives exactly the stated equations on active
parents. Thus the layer synchronization and ambient linear consistency tests
are necessary. A marginal fair split at one node cannot justify a fresh bit
at another deterministic node at that same depth.

For sufficiency, construct the projection spaces directly. A fair step takes
the product with one independent uniform bit. A deterministic step appends
any ambient functional satisfying the active equations. The inductive invariant
is the **unconditional** probability of each still-present tree prefix, including
zero-mass prefixes. Its child probabilities are preserved exactly; stopped
leaves retain their assigned mass. Complete prefix-freeness prevents a
continuation of a stopped leaf from becoming an active node elsewhere.

This proves why arbitrary extensions are safe. Their freedom is on prefixes
that either remain unreachable or have already stopped. They cannot alter
the positive active-prefix events at the next layer. Also, every relation among
active prefix vectors is an ambient linear relation; its consistency does not
depend on a temporary choice of seed coordinates or a previously chosen basis.
There is no untested relation created later by completing a stopped branch.

The implementation reflects this construction: a fresh step adds a unit row
at a previously unused coordinate, and a deterministic step appends the parity
to every existing row. The first operation raises rank by exactly one; the
second preserves it. `_linear_solution` solves ambient equations in ascending
pivot order after elimination, and its negative certificate XORs to `0=1`.
The all-zero prefix constraint correctly excludes affine shifts pretending to
be linear sources.

Zero-mass subtrees, a root-only tree, and unreachable deep tails are covered by
the proof. After the deepest positive leaf, zero padding is sufficient; no
additional random coordinates are needed. The source remains a uniform linear
space, not a mixture of independently chosen local branch models.

## Rank and canonical realization

If `r_j` is the number of fair levels through depth `j`, every positive tree
node at that depth has mass `2^-r_j`. A deepest positive leaf has depth `m`
and mass `2^-r_m`; no shallower leaf has smaller mass. The construction has
dimension `r_m`. Conversely, every positive event under a uniform source of
dimension `s` has probability at least `2^-s`, so the smallest target mass
forces `s >= r_m`. This proves minimum rank, rather than merely finding some
feasible space.

The additional canonical-generator assertion legitimately uses the previous
pointwise theorem. Its adapted basis is chosen from actual fiber points, so
each vector retains every coordinate before its own stopping depth. For any
input vector, the relevant basis expansion preserves its whole reached prefix.
The image of a uniform law under a linear map is uniform. Applying this to a
minimum-rank witness cannot reduce the rank further, by the same mass lower
bound. An independent subset of the canonical image therefore has exactly
`k` nonzero generators. No fixed-label or forbidden-representative constraint
can be inferred from this free-generator construction.

## Approximation reduction and hardness

The source family is exact: a `k`-dimensional linear space whose first `k`
coordinates project onto the full `F_2^k` has a bijective projection. Its last
coordinate is therefore a linear function of the prefix. These, and only
these, are the graphs `U_h` used in the reduction.

Let `a=2^-k`. For each distinct context `p`, the target children have total
mass `a`. Under `U_h`, all that mass goes to child `h dot p`. Its contribution
to TV is the mass of the target's opposite child:

`a (1 - (-1)^(h dot p) D_p/W) / 2`.

Expanding the signed multiplicity sum gives
`sum_p (-1)^(h dot p) D_p = M - 2 d_H(hG,b)`. The claimed affine identity
then follows, including its additive offset and positive slope. A zero column
has forced output zero; its errors remain a constant contribution. Repeated
columns and tied target counts are retained in `D_p` and the offset. Neither
case can be silently deleted, and neither breaks the displayed identity.

The least power of two `W >= M` has `O(log(M+1))` bits. Target masses and the
threshold have ordinary binary encodings of polynomial length. A context trie
avoids listing all `2^k` prefixes; each missing sibling is a single side leaf
whose fair-prefix mass already matches. For `M>0`, at least one context is
split, so the constructed tree has maximum depth exactly `k+1` as required by
the revised theorem. Empty source instances can be decided separately.

The conversion from syndrome input is also correct: solve for one representative
`b`, compute a basis `G` for the nullspace, and write all solutions as `b+hG`.
An inconsistent syndrome maps to a fixed no-instance. The inspected primary
Xu–Hassibi PDF's Section IV, p.5, gives the incidence-matrix reduction used as
the source of worst-case decoding hardness; both columns of that page were
read, including its continuation. No claim about average-case or efficient
expander decoding is needed. The original 1978 proof was not independently
retrieved in this review.

For the revised input model, a certificate has `k` bits with `k` bounded by the
explicit tree depth. Given `h`, leaf masses and TV are exactly computable in
polynomial time. The reduction and membership proof establish NP-completeness
for this graph family. They establish neither approximation-ratio hardness
nor hardness when rank or the decoder can change. The manuscript's explicit
full-space counterexample correctly demonstrates why removing the restriction
would invalidate this reduction.

## Cost and implementation caveats

The mathematical polynomial bound is defensible. Positive feasible masses are
reciprocal powers of two with exponent at most leaf depth. This can be checked
before aggregation, including unreduced input fractions by comparing shifted
integers. Subsequent subtree sums use at most `O(D)`-bit common-denominator
counts. At most `n-1` deterministic rows have width at most `D`, so ordinary
elimination uses `O(nD^2)` binary field operations. Basis construction has at
most `D` rows. Compact provenance on the independent rows suffices to recover
an inconsistent XOR without requiring a quadratic all-row certificate matrix.

The current Python code first normalizes and sums `Fraction` values, constructs
prefix masses along every leaf path, and reuses a codec validator with pairwise
prefix checks. Its conflict masks index original equations, and the legacy
word validator forms `1 << width`. These are polynomial for explicit width,
but they do not implement a tight scalar-bit bound or a binary-width implicit
padding interface. The paper's field-operation and output-size qualifications
avoid claiming otherwise. A future performance claim must account for parsing,
validation, certificates and output, not just the elimination loop.

## Independent finite checks

The saved script uses closure under adding a vector to enumerate subspaces;
it does not import the geometry module's subspace/tree enumerators, decoder,
rank law, or counting law. It compares literal prefix events and exact rational
counts. The geometry codec constructor supplies only the required input type.

| Check | Result |
| --- | --- |
| All target candidates from zero or reciprocal-power leaf masses, all complete trees through width three | 6,938 candidates, 278 feasible; exact agreement with independently enumerated spaces and their minimum ranks. |
| Every ambient-functional extension choice for those feasible cases | 514 resulting witnesses; every law and minimum rank correct. |
| All partial Boolean truth-table equation systems through three variables | 6,654 systems; solver agrees with brute force, and every returned contradiction XORs to `0=1`. |
| Seeded graph embeddings at input widths zero through five, with 1–12 columns | 240 instances; 2,520 exact objective identities and 3,818 strict/non-strict threshold comparisons pass. |

The checks include repeated and zero contexts, ties, zero rank and stopped
branches. They are finite falsification attempts, not a proof or performance
comparison. The saved script completed successfully under Python 3.10.20.
After the parent's additional CLI validation cases, the focused suite passed
all **36 tests in 7.23 seconds**. The reviewed source hashes still matched after
both runs. Reproduction commands from the repository root are:

```sh
python3 research/exploration/reviews/mathematical-review-checks.py
python3 -m pytest -q research/experiments/inverse-prefix/test_inverse.py
```
