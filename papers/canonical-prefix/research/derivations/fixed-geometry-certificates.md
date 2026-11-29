# Fixed-geometry deletion certificates

Alexander Richard Towell. Internal derivation, October 13, 2026. Baseline
`0f02543`; unchanged pinned Ribbon source
`be92fa6f1ea982f0758851e830e3a9aee94ee357`.

## Result and scope

Holding the physical cell count and actual successful seed fixed permits
before/after cancellation in the **decoder indicator coefficients**, before
taking absolute values. This gives a valid coefficient-side certificate for
the error of the uniform-span deletion prediction. A subset-event form is
always at least as tight as its leafwise form. Both are instances of the same
second approach below, using the same Fourier coefficients and parity cache.
These are standard Fourier expansion and triangle inequalities, not a new
general distribution theorem. Useful numerical size and computational advantage
are separate experimental questions.

The study compares the same four long fixtures, requested seeds 42 and 43,
64 indexed original rows of rank-three values, all 64 single indexed deletions,
and the fixed complete MSB-prefix comb `0`, `10`, `110`, `111`. It retains the
same 65,536 two-byte nonmember queries. A deleted training key is not added to
that query population. Default rebuilding changes 192 cells to 189; the control
requests 192 cells through the **genuine unchanged builder**. At 63 surviving
rows, use `epsilon=(192-63+0.5)/63`, so the allocation's truncated product is
robustly 129; inspect the emitted cell count rather than infer it from a float.
The actual returned seed, rather than the requested RNG seed, determines mapper
identity. Record any failed build or changed actual seed explicitly.

This note proves algebra and a zero-free-solution invariant. Its independent
checker uses reduced widths and synthetic coefficient laws. Native findings,
artifact provenance, timing and full-universe validation belong to the separate
experiment; this note does not anticipate their results.

## Common mapper and coefficient data

Fix the finite query law and a successful artifact with physical words `z_j`.
For bandwidth 64 the literal output is

`Y(q)=z_{S(q)} XOR sum_{j=1}^{63} C_j(q) z_{S(q)+j}`.

Write `m=63`; reduced-width checks below substitute smaller `m`. For a fixed
mapper define unconditioned signed masses

`J_s(h)=sum_{q:S(q)=s} Pr(q) (-1)^(h dot C(q))`, `p_s=J_s(0)`.

These are measured from **starts and coefficient tails only**. Computing them
requires neither physical output XOR nor actual output or leaf counts.
At an absent start all `J_s(h)` are zero; no conditional division is needed.
The mapper identity includes the pinned mapper implementation, coefficient
convention, physical cell count and actual successful seed. Identical requested
seed alone does not suffice. Different metadata does not prove different maps,
but sharing a cache then requires an independent equality proof; this study
uses the conservative identity above.

The raw word spans before and after may differ. `U_0` and `U_E` mean uniform
laws on their respective linear spans; they are pushed through the same fixed
decoder. No common basis for the two output spans is required in approach B.
The decoder's distinct prefix leaves form a partition. Repeated semantic labels
do not silently merge leaf identities.

## Approach A: existing raw parity and geometry bounds

For each nonzero functional `a` on the artifact's physical-word span `W`, put

```
h_s(a) = (a(z_{s+1}), ..., a(z_{s+m}))
sigma_s(a) = (-1)^a(z_s)
g(a) = sum_{s:h_s(a)=0} sigma_s(a) p_s
R(a) = sum_{s:h_s(a)!=0} |J_s(h_s(a))|
B(a) = min(1, |g(a)|+R(a)).
```

The exact output character is `b(a)=sum_s sigma_s(a) J_s(h_s(a))`.
Consequently `|b-g|<=R` and `|b|<=B`. Let `Q` be the mixture, weighted by
the actual `p_s`, of uniform laws on the affine window images obtained from
uniform tail bits. If `r=dim W`, the existing certificate is

```
C = min(1-2^(-r),
        (1/2) sqrt(sum_{a!=0} B(a)^2),
        TV(Q,U) + (1/2) sqrt(sum_{a!=0} R(a)^2)).
```

Then `TV(P,U)<=C`, and contraction plus reverse triangle gives

`|TV(dec P_E,dec P_0)-TV(dec U_E,dec U_0)| <= min(1,C_E+C_0)`.

The decoder-indicator refinement may further reduce each separate artifact
certificate; it is still approach A. For each leaf `v`, define the Fourier
coefficient of its indicator restricted to this artifact's span:

`fhat_v(a)=|W|^(-1) sum_{x in W} 1{dec(x)=v} (-1)^a(x)`.

Fourier inversion of that indicator gives

```
dec P(v)-dec U(v) = sum_{a!=0} fhat_v(a) b(a)
D = (1/2) sum_v sum_{a!=0} |fhat_v(a)| B(a)
TV(dec P,dec U) <= min(C,D).
```

The constant coefficient cancels against the uniform reference; triangle
inequality and `|b(a)|<=B(a)` give `D`, while contraction gives `C`.
Thus the transfer certificate can use
`min(1,min(C_0,D_0)+min(C_E,D_E))`. Each artifact uses its own span,
functionals and coefficient law, so unequal spans or mappers cause no problem.
The author checker below covers raw/mixed A but does not compute this decoder
refinement; the [independent mathematical review and checker](../reviews/2026-10-13-fixed-geometry-math-review.md)
explicitly verify it.

All square roots used in a
reported certificate must be rounded upward. Rank zero has empty character
sums and certificate zero. This approach works with unequal mappers using each
artifact's own correctly tagged coefficient data. At rank three, at most seven
distinct nonzero output functionals are required per artifact, each inducing
one tail mask per start. This is **not** a claim that seven tail masks cover an
entire family of windows or rebuilds.

## Approach B: subtract affine prefix indicators first

For artifact `i`, start `s` and leaf `v`, consider the exact indicator as a
function of a freely varying tail vector:

`f_{i,s,v}(C)=1{decode(z_{i,s}+M_{i,s} C)=v}`.

XOR is written as addition here. The prefix bits of leaf `v` give binary linear
constraints `A C=b`: row `k` is the tail mask selecting output prefix bit `k`,
and `b_k` is the required prefix bit XOR that bit of `z_{i,s}`. Solve the
**augmented** system over GF(2).

* An inconsistent system gives `f=0` and every Fourier coefficient zero.
* A consistent system of rank `k` has independent equations
  `r_1 dot C=b_1,...,r_k dot C=b_k`. Its exact expansion is
  `f(C)=2^(-k) sum_{lambda in GF(2)^k}
  (-1)^(lambda dot b) (-1)^((sum lambda_j r_j) dot C)`.
* Thus `c_{i,s,v,h}=2^(-k)(-1)^(lambda dot b)` when
  `h=sum lambda_j r_j`, and zero otherwise. The independent rows make `lambda`
  unique. Empty prefix constraints give `c_0=1` and no other coefficient.

Proof: multiply the `k` factors `(1+(-1)^(r_j dot C+b_j))/2` and expand.
Gaussian reduction preserves the solution set. Zero or duplicate tail masks
must be reduced with their RHS; inconsistent duplicate requirements give zero,
whereas consistent duplicates do not increase the denominator. This avoids
overcounting ambient masks that have identical restrictions. The coefficient
space is the **common tail space**, even when the output spans have different
dimensions or bases. For every start, the partition identity gives

`sum_v c_{i,s,v,h} = 1{h=0}`.

For a common mapper put `d_{s,v,h}=c_{E,s,v,h}-c_{0,s,v,h}`. Subtract the
coefficients **before** taking absolute values. Define

```
G_v = sum_s d_{s,v,0} p_s - (dec U_E(v)-dec U_0(v))
e_v = (dec P_E(v)-dec P_0(v)) - (dec U_E(v)-dec U_0(v)).
```

The exact identity and first certificate are

```
e_v = G_v + sum_{s,h!=0} d_{s,v,h} J_s(h)
B_leaf = (1/2) sum_v (|G_v| + sum_{s,h!=0} |d_{s,v,h}| |J_s(h)|).
```

Indeed, taking the expectation of the indicator expansion gives the exact
decoded mass `sum_s,h c J`. Subtraction yields the identity. Since `sum_v e_v=0`,
its total-variation norm is `||e||_TV=(1/2)sum_v|e_v|`. Therefore

```
|TV(dec P_E,dec P_0)-TV(dec U_E,dec U_0)|
  <= ||e||_TV <= B_leaf.
```

The factor one half is necessary and follows from the TV convention. The final
prediction error can always be capped at one, but the intermediate `||e||_TV`
is a difference of two signed probability differences and should not generally
be claimed bounded by one when the ideal spans differ.

### Sharper partition cancellation within B

For each nonempty proper subset `T` of decoded leaves, aggregate first:

```
G_T = sum_{v in T} G_v
d_{s,T,h} = sum_{v in T} d_{s,v,h}
B_subset = max_T (|G_T| + sum_{s,h!=0} |d_{s,T,h}| |J_s(h)|).
```

The signed measure `e` has total mass zero, so
`||e||_TV=max_T |sum_{v in T}e_v|`. Apply the same identity and triangle
inequality to each event to obtain `||e||_TV<=B_subset`. Complementary events
give equal bounds because both the `G_v` and each vector `d_{s,v,h}` sum to
zero over leaves. Four leaves need only seven events, choosing the nonempty
subsets of any fixed three leaves.

Moreover **`B_subset<=B_leaf` always**. For any zero-sum vector `x_v`,
`|sum_T x_v| <= min(sum_T|x_v|,sum_{T^c}|x_v|)
<= (1/2)sum_v|x_v|`. Apply this separately to `G` and to each coefficient
vector `d_{s,.,h}`. This is a guaranteed sharpening from the same coefficient
data, not another certificate approach or a claim of universal strict gain.
It requires a complete partition; applying it to an incomplete list of leaves
without an explicit complement would be wrong.

The reported deletion certificate may therefore be

`C_delete=min(1,C_0+C_E,B_leaf,B_subset)`.

An absolute coefficient envelope `|J_s(h)|<=eta_s(h)` can replace every
`|J_s(h)|` in A and B. Such an envelope is prospective only for the declared
mapper, query law and covered mask class. Our finite exact coefficient-side
measurements certify the realized artifacts; no unconditional small-bias
theorem for the native mixer is supplied.

### Changed mapper and unequal spans

Unequal raw spans do not invalidate the common-mapper derivation: only the
reference masses change in `G_v`. A changed mapper is different. Tag each
coefficient and `J` by its mapper, use coefficients `+c_E` and `-c_0` in
separate tag blocks, and take the same bounds after subtraction **within tags
only**. The constant term uses each mapper's own `p_s`. This is a valid
generalization but loses the cancellation supplied by equal maps. Alternatively
fall back to approach A. Equal numerical mask and start indices across two
mappers do not identify the underlying random variable.

## Zero-free canonical solutions under deletion

There is a useful structural invariant within this study. It concerns rank
of the **training coefficient matrix**, not rank of the RHS values or physical
word span. Suppose before and after builds use the same mapper and succeed.
Let `U` be the original coefficient-row space and `V` the surviving row space;
then `V` is a subspace of `U` because surviving keys retain identical rows.
Define a pivot column as the first nonzero coordinate of some row-space vector.
Thus `pivots(V)` is a subset of `pivots(U)` directly from inclusion. In an
echelon basis these are precisely its pivot columns. Deleting `t` rows lowers
coefficient rank by at most `t`, so at most `t` pivot columns become free.

The pinned builder sorts rows by start, eliminates the least set bit, initializes
every solution cell to zero, and writes only pivot cells during descending
back-substitution. Its final verification checks all original constraints,
including dependent ones. Sorting by start ensures elimination cannot introduce
a nonzero column beyond the current row's 64-bit right boundary: an earlier
row starts no later and ends no later. Therefore the band representation does
not change ordinary leftmost-pivot elimination. For a successful build, the
result is the unique solution with free columns zero. Row ordering among equal
starts can change the echelon representation, but not this unique solution.
An inconsistent dependent equation may be noticed only by final verification;
the invariant is restricted to successful builds.

Let `z_0,z_E` be these word-valued solutions and `Delta=z_E XOR z_0`.
Then the surviving matrix annihilates `Delta`. Old free columns remain free
and zero in both solutions. At a newly freed pivot `k`,
`Delta_k=z_{0,k}`, because `z_{E,k}=0`. All remaining coordinates of a
homogeneous solution are binary linear combinations of its free coordinates.
Consequently

`span{Delta_j} subset span{z_{0,k}: k is newly freed}`,

and the physical difference-word rank is at most `t`. For a single deletion,
either no pivot is freed and all words are identical, or exactly one pivot is
freed and every difference word lies in `{0,v}`, where `v` is its old word.
If `v=0`, the artifact words still remain identical despite coefficient-rank
loss. In particular, unchanged **coefficient rank** guarantees identical words;
unchanged **output-span rank** does not.

The query difference consequently has the form `Y_E(q)=Y_0(q) XOR D(q)v`
for a binary function `D` in the one-deletion case. This explains how large
artifact changes can still have restricted word differences and allow decoder
coefficient cancellation. It does not itself guarantee a small change
probability, small decoded TV, or the `1/8` target. This invariant is standard
linear algebra specialized to the pinned zero-free builder; it is not a third
certificate approach, and it fails to apply when geometry or actual seed changes.

The parent's separate [genuine-build probe](../reviews/fixed-geometry-build-probe.json)
checks this invariant on the declared native control. All four original hashes
match the previous study, all 256 single-deletion survivors emit 192 cells on
the first attempt with the original actual seed, and a separate full-width
ordinary Gaussian solver reproduces every native zero-free word vector. Each
survivor has coefficient rank 63 versus original rank 64, loses exactly one
pivot, and has differences in `{0,old_freed_pivot_word}`; 23 survivors have
unchanged word vectors. This probe evaluates no nonmember output law and
therefore supplies native structural evidence, not a deletion-loss measurement.

## Computational accounting and exact-law baseline

For each mapper, evaluate the `N` declared queries' starts and `m` tail bits
once. Cache bit-sliced tail planes restricted to each start. If start `s` has
`N_s` queries, a mask parity requires XOR of its selected planes and one
population count; subtract twice that count from `N_s` and divide by `N` to
obtain signed `J_s(h)`. Cache by `(mapper,s,h)`, sharing entries across all
artifacts using that mapper. Retain `p_s` separately or as the zero-mask entry.
All bit-plane construction, hashing, mask generation, cache misses and storage
must be charged; cache lookup alone is not the cost of a new certificate.

With machine word width `w`, a simple cache miss takes
`O((weight(h)+1) ceil(N_s/w))` bit operations at the word level. Preprocessing
stores `O(mN)` coefficient bits plus indexing and mapper metadata; each cached
signed mass adds an integer and its key. The union of exposed masks can grow
with the number of rebuilt artifacts even at fixed rank. Seven raw functionals
at rank three do not limit the whole union to seven entries. Small start buckets
and Python integer overhead need actual measurement rather than only this model.

Once `J` is available, retaining every sign in `sum c J` computes each decoded
law exactly. This is **standard exact Fourier evaluation** and must be compared
with direct raw-XOR/native enumeration under identical inputs. A cached exact
law is not a prospective certificate or new predictive theorem. A and B discard
selected signs to provide upper bounds; both may cost approximately as much as
signed evaluation on the same cache. Any claimed speed advantage must state its
amortization, family size, cold and warm costs, union growth, and which quantities
were precomputed. Low rank or a reuse opportunity alone proves no advantage.

## Falsifiers and independent checks

The following stronger conjectures remain false and are not rescued by fixed
geometry alone:

* Equal span rank and geometry imply a stable law. With one tail bit, words
  `(0,1)` versus `(1,0)`, and a common tail always zero, the two raw laws are
  opposite point masses despite the same rank-one span. This is a synthetic
  algebra witness, not an assertion that these two layouts are nested emitted
  Ribbon rebuilds. The actual native fixed-family threshold needs native evidence.
* Equal physical words permit reuse across changed mappers. Keep words `(0,1)`
  and change the tail law from always zero to always one: actual TV is one,
  ideal loss zero, yet subtracting coefficient arrays while wrongly treating
  the maps as identical would give zero. Mapper tags prevent this error.
* The same-mapper difference rank at most one implies small deletion loss.
  A binary toggling direction can move all mass; bounding its rank alone does
  not bound its frequency or decoded effect. The
  [independent review](../reviews/2026-10-13-fixed-geometry-math-review.md)
  gives a nested zero-free example: on three cells, training equations
  `z_0=1,z_1=1` produce `(1,1,0)`; deleting the first produces `(0,1,0)`.
  Keep the query mapper and geometry fixed, with a distinct nonmember query
  selecting cell zero (one-tail-bit notation: start zero, tail zero).
  Both output spans are `{0,1}`, exactly one pivot is freed, and difference
  rank is one, yet actual binary decoded TV is one and ideal span-TV is zero.
  These are successful nested linear systems with canonical zero-free
  solutions. The witness is synthetic and does not assert those row
  assignments occur under the pinned native hash or add a native fixture.
* A certificate exceeding `1/8` establishes a threshold violation. It only
  establishes failure of that certificate. An actual native same-mapper loss
  exceeding the criterion is required to refute it for the declared family.

The standalone checker imports no study helpers and uses raw integer XOR,
exact fractions, direct finite counting and an independent Walsh transform.
It checks empty, dependent and inconsistent prefix equations, absent starts,
zero rank, restricted coordinates, partition identities, unequal output spans,
changed mapper tags, raw/mixed A, both B forms, signed exact reconstruction and
the two counterexamples above. Its zero-free tests determine pivots by enumerating
the coefficient row space and determine canonical solutions by **brute-force
bit-plane solving**, not by the builder's elimination algorithm.

Reproduce from the research worktree:

```bash
python3 research/reviews/fixed-geometry-theory-checks.py \
  --output research/reviews/fixed-geometry-theory-checks.json
```

The retained JSON reports 585 prefix systems, 12,288 exhaustive shared-mapper
layout pairs, 400 random rank-at-most-three shared-mapper pairs (240 with
unequal span ranks), and 400 separately tagged changed-mapper pairs. Subset B
strictly improves leafwise B on 1,656 exhaustive pairs. Another 600 brute-force
zero-free system checks include 429 dependent consistent originals, 431 single
deletions, 286 unchanged-rank cases, and 20 single deletions freeing a zero word.
A coverage run executed 270 of 271 checker statements (99% combined statement
and branch report); the unexecuted statement rejects an incomplete decoder,
which is outside the complete-decoder test inputs. The other partial branch is
the script's import guard. This is checker coverage, not native-code coverage.
These checks
test algebra independently of the experiment, not native hash distribution,
all native branches, production security, or a theorem about untested query
laws. Any native conclusion must additionally verify the emitted geometry,
actual seeds, member correctness and oracle laws on the full declared universe.
