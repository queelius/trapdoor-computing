# Independent mathematical review of fixed-geometry certificates

Date: October 13, 2026. Reviewed from research worktree baseline `0f02543`.
This review changes no manuscript, archive, native source, or existing result.

**Verdict: the stated A and B certificates and the successful-build zero-free
deletion invariant are mathematically correct under their declared assumptions.
No blocking mathematical defect was found.** Their numerical usefulness and
runtime advantage remain separate empirical questions. The proofs do not
establish a small-bias property of the native mixer or a `1/8` guarantee for
unmeasured artifacts or query laws.

Reviewed sources: [plan](../fixed-geometry-plan.md),
[derivation](../derivations/fixed-geometry-certificates.md),
[author checker](fixed-geometry-theory-checks.py), its retained JSON,
[certificate implementation](../experiments/fixed-geometry/fgstudy/certificates.py),
and the pinned
[Ribbon header](../../papers/codec-controlled-retrieval/artifact/include/lapidary/retrieval/ribbon_retrieval.hpp).

## A: energy, mixed geometry, and decoder refinement

All outputs lie in the physical-word span `W`. For the normalized density
`f(x)=|W|P(x)-1`, finite-character orthogonality gives
`E_U f^2=sum_{a!=0} b(a)^2`. Therefore
`TV(P,U)=E_U|f|/2 <= sqrt(sum b(a)^2)/2`. Substituting the valid bounds
`|b(a)|<=min(1,|g(a)|+R(a))` proves the energy term. The support ceiling
`1-1/|W|` is valid for every probability law supported on `W`.

The local affine image of uniform tail bits has character coefficient zero
unless the tail functional vanishes, when its coefficient is the forced-head
sign. Consequently the geometry mixture has coefficient exactly `g(a)`.
Applying the same normalized Parseval calculation to `P-Q` proves the residual
term `TV(P,Q)<=sqrt(sum R(a)^2)/2`. The mixed bound then follows from the
ordinary TV triangle inequality. No independence of the native tail bits is
used. The rank-zero convention gives zero correctly.

The decoder-indicator refinement used in the implementation is also valid.
For leaf `v`, define
`fhat_v(a)=|W|^-1 sum_{x in W} 1{dec(x)=v} (-1)^a(x)`.
Then

```
dec P(v)-dec U(v) = sum_{a!=0} fhat_v(a) b(a)
D = (1/2) sum_v sum_{a!=0} |fhat_v(a)| B(a)
TV(dec P,dec U) <= min(C,D).
```

Using that bound separately before and after is sufficient for the stated
reverse-triangle transfer. This remains true for unequal output spans and
unequal mappers, provided each per-artifact bound uses its own span and law.

**Nonblocking coverage gap in the author checker:** it calculates raw/mixed A,
but it does not calculate this decoder-indicator refinement. The independent
checker accompanying this review checks the refinement explicitly. The
derivation initially referenced this as an existing refinement. The author has
since added the formula and proof above, making that note self-contained.

## B: canonical affine coefficients and partition cancellation

For a consistent prefix system `AC=b`, choose any satisfying vector `C*`.
Writing `R=rowspan(A)` gives the basis-independent formula

`c(h)=|R|^-1 (-1)^(h dot C*)` for `h in R`, and zero otherwise.

This equals the note's independent-row expansion: every representation
`h=lambda A` has `h dot C*=lambda dot b`. It also establishes that the answer
does not depend on which independent equations Gaussian reduction retains.
Inconsistent systems contribute zero. Duplicate consistent constraints do not
increase rank, while duplicate inconsistent constraints eliminate the leaf.
The empty prefix contributes only the constant coefficient one. Thus the
canonicalization handles the stated degeneracies correctly.

All these coefficients live in the tail-coordinate space. Different bases or
dimensions of the *output* spans cause no problem. Subtracting corresponding
coefficients gives the displayed exact identity for `e_v`; the leaf bound is
then a direct triangle inequality. A complete leaf partition gives zero sum
for `G` and for every nonconstant coefficient vector across leaves. For any
zero-sum vector `x`,

`|sum_{v in T}x_v| <= min(sum_T|x_v|,sum_{T^c}|x_v|) <= sum_v|x_v|/2`.

Applying this to each term proves `B_subset<=B_leaf`. Taking the maximum over
events bounds the zero-mass signed measure's TV norm. Seven events suffice for
four leaves by complementation; the implementation's choice of representatives
covers all seven complement pairs. The completeness requirement is essential.

For changed mappers, separate tags prevent cancellation between unrelated
random variables. The generalized proof in the note is valid: nonconstant
coefficient vectors sum to zero *within each tag*, and the constant masses use
that tag's own start law. The implementation's explicit fallback to A is a
valid, possibly weaker choice. Actual successful seed, physical size, query
law, and the pinned mapping convention determine permissible reuse; requested
seed equality alone does not.

## Rounding and the meaning of a capped certificate

The exact fraction arithmetic and upward square-root rounding preserve upper
bounds. For input `n/d` and grid scale `S`, the returned integer root is the
least `k` satisfying `k^2 d >= n S^2`, divided by `S`. I extracted each
`sqrt_upper` function using Python's AST and checked that inequality and
minimality for 1,016 exact rational cases per implementation, including zero,
perfect grid squares, and values immediately above and below grid squares.
Both passed. The retained runner compares fractions with `1/8` and serializes
fractions as numerator/denominator strings, preserving the direction of the
bound.

The note correctly distinguishes `||e||_TV` from the scalar error
`|TV(P_E,P_0)-TV(U_E,U_0)|`. Only the latter is always at most one.
The implementation caps its `leaf_bound` and `subset_bound` fields at one;
these are therefore scalar prediction-error certificates. They must not be
read as universal upper bounds on the separately reported `signed_error_TV`.
Capping each event before taking its maximum is valid for this scalar purpose,
since `max_T min(1,b_T)=min(1,max_T b_T)`.

An exact same-mapper witness confirms the distinction. With one tail bit,
words `(2,2,1)` before and `(0,2,0)` after, a query always at start zero with
tail zero, and the complete two-bit comb `0,10,11`, the signed-error norm is
`5/4`, actual decoded TV is `1`, ideal decoded TV is `1/4`, and scalar error is
`3/4`. This is a synthetic unequal-span example, not a claimed native
single-deletion fixture.

## Native zero-free invariant

The relevant header behavior is explicit: the mapper forces the head bit
(lines 79–88), rows are sorted by start (232–233), elimination uses the least
set bit (243–254), solution cells start at zero and only pivots are assigned
(261–277), and the final check validates every original equation (280–285).

The band representation implements ordinary leftmost-pivot elimination here.
Every previously processed row begins no later than the current row, so its
rightmost possible nonzero column is no later than the current row's right
boundary. The same property holds inductively for the stored pivot rows.
Their left shifts therefore do not discard a significant coefficient. On a
successful build, dependent constraints are satisfied as well, even though an
inconsistent zero residual is only detected by final verification.

For nested row spaces `V subset U`, every leading position occurring in `V`
also occurs in `U`. Hence old free columns remain free. The canonical solution
with those free columns zero is unique, independently of tied row ordering.
Deleting `t` equations frees at most `t` old pivots. The difference of the two
solutions satisfies the surviving homogeneous system and is determined by its
values at newly free pivots; at such a pivot `k`, that value is `z_0,k`.
Every other difference word is therefore a binary linear combination of the
old words at those pivots. This proves the claimed difference-span inclusion
and rank bound.

For one deletion, this can be expressed more explicitly as an outer product:
`Delta_j=n_j v`, where `n` is the surviving system's null vector having its
newly free coordinate one and old free coordinates zero, and `v` is the old
word at that coordinate. This also proves unchanged words when `v=0` or when
coefficient rank is unchanged. The argument concerns coefficient rank, not
output-span rank, and requires the same mapper and successful canonical builds.

**Independent stronger falsifier of an overclaim:** take two training
equations `z_0=1,z_1=1` on three cells. Their zero-free solution is `(1,1,0)`.
Delete the first equation; the new zero-free solution is `(0,1,0)`. Fix the
nonmember law to a distinct query whose mapped row always selects cell zero
(one-tail-bit notation: start zero, tail zero). Both output spans are `{0,1}`;
the mapper and geometry agree; exactly one pivot is freed; difference rank is
one. Nonetheless actual binary decoded TV is one while ideal span-TV is zero.
This is a nested successful linear-system deletion, strengthening a witness
based only on unrelated layouts. It does not assert that these row assignments
are emitted by the pinned native hash, nor add a native experimental fixture.
It refutes a universal small-loss claim based only on the structural invariant.

## Independent evidence and limitations

[Independent checker](fixed-geometry-independent-math.py) and
[exact results](fixed-geometry-independent-math.json) use no author-checker or
study-helper imports. Local coefficients are obtained from complete truth-table
Walsh sums and independently compared with the affine-coset formula. Output
functionals are obtained by deduplicating ambient character restrictions,
rather than using the author's span-coordinate construction. The tests use
nonuniform rational query weights, varying complete prefix partitions, and up
to four output bits.

The run passed for 788 states and 4,578 pairs, including 240 changed-mapper
pairs, 2,560 unequal-span pairs, 343 absent start occurrences, and rank zero.
It checked 5,774 affine indicators, including 1,448 consistent dependent and
2,320 inconsistent systems. Subset B strictly improved leaf B on 2,180 pairs.
There were 22 cases whose signed-error norm exceeded one. The explicit nested
deletion and unequal-span witnesses above are retained in the JSON.

Reproduction:

```bash
python3 research/reviews/fixed-geometry-independent-math.py \
  --output research/reviews/fixed-geometry-independent-math.json
```

An isolated branch-coverage run executed 209 of 210 statements and reported
99% combined coverage. The unexecuted statement stops random prefix splitting
after all possible leaves have been exposed; these four-bit tests request at
most six leaves. The other partial branch is the import guard. This is
coverage of this independent algebra checker, not native or production-code
coverage. The standalone checker passes; this reviewer did not rerun the full
native experiment or independently validate its timing measurements.

The native header SHA-256 reviewed was
`6798934d3e6f0cb8932ee7db4536e7908332aefd960e79abb9a731cb19c1efcf`.
The separate genuine-build probe reports four originals and 256 fixed-geometry
survivors matching a full-width solver, including 23 unchanged vectors. I
inspected that report and the relevant header logic; the probe's numerical
result is supporting evidence from the parent run, not a new independent
native reproduction by this reviewer.

Finite-group Fourier inversion, Parseval/Cauchy–Schwarz, affine-subspace
indicators, TV contraction, and canonical Gaussian-solution updates are known
algebraic tools. The specialized combination and measured reuse may be useful
engineering or research contributions, but these proofs alone do not establish
novelty. Exact signed evaluation on the same parity bank recovers the actual
law and is an appropriate baseline. A measured envelope over a realized union
of masks certifies that covered family; a guarantee for future artifacts needs
coverage of their exposed masks and the same declared query law. Neither fixed
geometry nor the difference-rank invariant supplies that missing quantitative
condition by itself.
