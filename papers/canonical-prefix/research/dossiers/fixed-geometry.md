# Fixed-geometry Ribbon deletion certificates

Alexander Richard Towell — research dossier, October 13–14, 2026.
Baseline `0f02543`. This follow-up preserves the preceding native-law experiment.

## Result

**Yes for the declared finite family; no measured computational advantage.**
The coupled coefficient-side certificate B proves the predeclared 1/8 prediction
error criterion simultaneously for all 256 fixed-geometry single deletions.
Its worst bound is `8343/131072` (about 0.06365), while the actual maximum is
`365/16384` (about 0.02228). The separate-artifact approach A certifies none of
these 256 controls. No output counts were used to construct either certificate.

Matched evaluation finds B slower than both standard exact Fourier evaluation
and direct native enumeration. It requires the same nonzero parity-mask union
as exact evaluation. The supported contribution is a reviewed finite-family
difference guarantee and construction control, with an explicit reduction to
known tools. Historical novelty and a new efficient algorithm are unestablished.

## Question and contribution gate

Can genuine Ribbon rebuilds with a fixed physical row count and actual query
mapper support a simultaneous decoded-law deletion certificate more cheaply
than evaluating each rebuilt artifact's law? The criterion is prediction error
at most **1/8** for every allowed successful single deletion. A loose certificate
does not establish an actual violation, and an observed guarantee on the frozen
finite query population does not establish a theorem for all keys or builds.

The [plan](../fixed-geometry-plan.md) fixes two approaches before new control
output laws are consulted. Exact signed Fourier evaluation receives the same
coefficient-bank reuse as both certificates. Standard Fourier inequalities,
bit slicing and caching are credited as established methods; a stronger
contribution needs a matched practical or theoretical advantage.

## Frozen model and genuine control

Use exactly four prior long fixtures: diffuse and concentrated layouts at
requested seeds 42 and 43. Each original has 64 indexed logical rows, rank-three
representative values, and the complete MSB-prefix decoder `0,10,110,111`.
Repeated representatives retain separate deletion indices. The query law stays
uniform on the same 65,536 two-byte nonmember keys, disjoint from all original
training keys. Deleted training keys are never added to the universe.

Default epsilon 2 changes the original 192 physical cells to 189 after deletion.
The fixed control uses the unchanged builder with
`epsilon=(192-n+0.5)/n`, placing the intended cell count inside its floor
interval. The emitted row count is checked. Cache identity also includes the
**actual successful seed**, pinned mapper implementation and query-law digest;
equal requested seeds are insufficient. Both regimes share each fixture's
original artifact. Build failures remain recorded rather than silently removed.

An independent build-only probe, executed before new control output enumeration,
reproduces all 260 original/control word vectors with ordinary full-width
Gaussian elimination. All 256 controls emit 192 cells on their first attempt
with the original actual seed. The previous four original artifact hashes
match. This establishes the control's construction provenance, not its law.

## Two coefficient-side certificates

For each actual mapper, compute query starts and tail coefficients once. A
packed bit-plane bank evaluates and caches
`J_s(h)=sum_{q:S(q)=s} Pr(q)(-1)^(h dot C_tail(q))`.
This bank uses no physical output counts. Physical words generate the masks
needed for each artifact. Distinct masks across later rebuilds incur new work;
low output rank does not bound the entire family's mask union by one artifact's
seven characters.

**A: separate-artifact bound.** Reuse the prior raw Fourier energy,
local-geometry-plus-residual and decoder bounds. Sum the original and deletion
certificates using the TV transfer inequality. All terms come from physical
words and coefficient parities. The previous oracle-dependent conditional
output-TV diagnostic is excluded from this prospective calculation.

**B: coupled decoder bound.** Expand each affine prefix indicator in tail
characters, reducing dependent constraints with their right-hand sides. Subtract
the original and rebuilt coefficients before taking absolute values. Aggregate
over decoder events first to retain more cancellation: four distinct leaves
need seven events up to complements. The event bound is always no looser than
the corresponding leafwise bound. A and B are combined by their minimum;
neither is asserted to dominate the other's energy form.

The [derivation](../derivations/fixed-geometry-certificates.md) proves the formulas,
including unequal spans and separately tagged changed mappers. Each certificate
is a bound on the scalar TV prediction error. Capping it at one must not be
misreported as a bound on an intermediate signed-measure norm, which can exceed
one when reference laws differ. Exact signed evaluation of the same coefficient
expansions is the established Fourier baseline.

## Structural result and limitation

Under a common mapper, surviving coefficient rows span a subspace of the
original coefficient row space. Their leftmost pivot set is nested. The pinned
successful builder emits the unique solution with free cells zero. Deleting
`t` indexed equations frees at most `t` pivots, and every changed physical word
is a binary combination of their original words. Thus the difference-word rank
is at most `t`; unchanged coefficient rank implies identical words. This is
ordinary linear algebra specialized to the builder, not a new general theorem.
Coefficient rank must not be confused with the rank of the stored values.

In the control probe every deletion lowers coefficient rank from 64 to 63;
23 controls leave all words unchanged, and every other difference uses one
nonzero XOR direction. The invariant explains a possible source of B's
cancellation. It supplies no small-probability or decoded-stability guarantee.

An independent synthetic nested-system witness makes that boundary explicit.
With three width-one cells, constraints `z0=1,z1=1` give the zero-free solution
`(1,1,0)`; deleting the first constraint gives `(0,1,0)`. A fixed query mapper
selecting only cell zero changes a decoded point mass completely although both
word spans remain `{0,1}`. Actual TV is one and ideal span-TV is zero. This is
a valid reduced linear-system counterexample, not another native fixture or a
claim that the pinned hash realizes that query law.

## Primary-source comparison

The [focused review](../reviews/2026-10-13-fixed-geometry-prior-art.md) matches
Ribbon and banded retrieval's scalar-product queries; Naor–Naor's parity-to-TV
tools; standard affine-indicator transforms; bit slicing; and signed incremental
aggregation. It records seven sources with precise reading boundaries. Dense
Walsh transforms also require input histograms and manageable union dimension;
their preprocessing and exponential table cannot be omitted. A sparse exact
Fourier evaluator is the relevant baseline when that dimension is large.

No priority claim follows from the absence of an identically named certificate.
The current ingredients and zero-free reduction are established tools or
elementary specializations. Any stronger contribution assessment depends on the
matched native and cost results, recorded separately from these derivations.

## Independent review and falsification

The [independent mathematical review](../reviews/2026-10-13-fixed-geometry-math-review.md)
accepts A, its decoder refinement, both forms of B and the successful-build
zero-free invariant. Its separate truth-table checker tests 788 states and
4,578 pairs, including weighted laws, unequal spans, changed mappers, dependent
and inconsistent prefix constraints. It also checks both implementations of
upward square-root rounding on 1,016 exact rational cases each. The earlier
author checker uses another implementation and includes 600 brute-force
canonical-solution tests. These are independent internal checks, not external
peer review or historical novelty clearance.

The native build probe and synthetic checks answer different questions.
Neither substitutes for enumerating the declared native query universe. Native
control results, matched costs and code-review resolutions follow.

## Native outcomes and certificate tightness

All 516 builds succeed on their first attempt: four originals, 256 default
deletions and 256 fixed192 deletions. There are four actual mapper identities
(two seeds, two sizes); every fixed control shares its original mapper and every
default deletion changes it. Member checks, native/literal lookup, the unchanged
bridge and exact signed Fourier laws agree. One full run checks 33,816,576
artifact-query pairs. All ideal span-law deletion losses are zero.

| Fixture | Default actual maximum | Fixed192 actual maximum | Fixed192 A maximum | Fixed192 B maximum | B passes |
| --- | ---: | ---: | ---: | ---: | ---: |
| Diffuse 42 | 0.01820 | 0.01431 | 0.14295 | 0.06365 | 64/64 |
| Concentrated 42 | 0.25552 | 0.02072 | 0.93851 | 0.04443 | 64/64 |
| Diffuse 43 | 0.02290 | 0.01411 | 0.14617 | 0.06283 | 64/64 |
| Concentrated 43 | 0.24825 | 0.02228 | 0.93730 | 0.04692 | 64/64 |

Every default concentrated deletion actually violates 1/8: 128 comparisons in
total. Default diffuse deletions do not violate it; A certifies 62/64 in each
fixture, retaining the earlier certificate-slack finding. B is inapplicable to
these changed mappers in the implementation, which falls back to A. No mask
cancellation is performed across mapper identities.

The leafwise form of B already meets 1/8 throughout the control (worst bound
about 0.07996). Event-subset aggregation improves it strictly on 214/256 controls.
The 23 unchanged word vectors have zero coupled certificate. This success does
not depend on retuning the decoder, representatives, seeds, threshold or fixtures.

**Stable bias is the key distinction.** Concentrated fixed controls remain about
0.435–0.455 from the global uniform-span law in raw TV. Their small deletion
change comes from retaining similar biased laws, not making those laws uniform.
Across all 516 states, raw native-to-local-window TV is at most
`2277/262144` (about 0.00869). The worst fixed-control local-window decoded change
is `2975/131072` (about 0.02270); actual and local-window deletion TV differ by
at most `153/32768` (about 0.00467) within the fixed controls. Geometry drift
explains the large default concentrated changes, while native parity bias and
the triangle bounds explain additional residuals and slack. Pivot changes remain
possible at fixed geometry; their restricted XOR direction does not force zero
law change.

## Matched computational comparison

The table uses the same two fixed192 mappers. Original-state preparation is
charged once; warm passes evaluate the same 256 deletion keys and reuse original
reference data equally. Each algorithm has independent cold parity banks.

| Method | Bank preprocessing | First artifact pass, originals charged | Warm 256-deletion pass | Final bank storage estimate |
| --- | ---: | ---: | ---: | ---: |
| A | 1.70 s | 7.54 s | 10.01 s | 32,586,564 bytes |
| B | 3.08 s | 19.42 s | 14.55 s | 32,586,564 bytes |
| Exact Fourier | 1.73 s | 5.27 s | 4.77 s | 32,636,100 bytes |
| Direct native lookup + aggregation | None | 0.874 s | 0.861 s | No coefficient bank |

First-pass times exclude the separately listed bank preprocessing; B's baseline
prefix preparation is included in its first deletion uses. A/exact first passes
evaluate four originals and 256 controls. Native process/serialization time,
amortized over its two timed trials, is about 5.71 s for the 256 deletions;
the smaller native numbers above are actual C++ lookup and aggregation time.
Build costs and scientific logging are recorded separately from evaluator costs.

The stronger deterministic comparison is exact set equality: **all three methods
require the same 57,781 nonzero `(mapper,start,mask)` keys**, with 918,559 bit-plane
XORs. Exact Fourier additionally caches 258 zero-mask entries, requiring no such
XOR work. B's additional coefficient/event processing gives no measured savings.
The [coefficient audit](../experiments/fixed-geometry/coefficient-reuse-audit.json)
records set hashes and the calculation. An independent reviewer reconstructed
the sets and every fixed-control B bound from the saved snapshot.

Warm passes have zero new parity-cache misses because this is the already
covered family. They are not a promise about unseen artifacts; a complete
artifact-result cache would trivialize repeated evaluation for every method and
is not the measured task. With the observed per-pass costs, B has no native or
exact-Fourier amortization crossover. This is an implementation result, not a
lower bound against all possible certificates.

Timings are limited passes on a shared host with background CPU activity.
Python exact fractions versus C++ and different aggregation implementations
prevent a language-independent claim. Variation even changes which warm pass
is faster than its cold pass. Peak Python process RSS is 936,480 KiB, including
retained scientific records and temporary serialization; it is not bank storage
alone. Native-child and compiler peaks are unmeasured. Comparing B's two banks
against A/exact's four-bank totals would falsely suggest a memory advantage.

## Practical limits, novelty and next goal

Fixed rebuilding costs three additional physical 32-bit words per surviving
artifact here. It is a genuine builder policy, with no physical zeroing or
compaction. Actual successful-seed equality remains a requirement: a retry can
change the query mapper. Unsupported empty builds are outside this nonempty
single-deletion study, not silently assumed to work.

The guarantee concerns changes of the decoded law on one fixed uniform finite
query population. It does not establish baseline calibration, confidentiality,
membership privacy, adaptive-query behavior, all-key uniformity or build-average
behavior. Preserving a biased baseline may be undesirable for applications
that need the intended class probabilities themselves. Future artifacts can
expose new masks, and different query distributions need new coefficient data.

The completed control therefore supports a useful **difference contract** even
when closeness to a uniform law is a poor individual-artifact contract. The
bound and evaluator remain reductions to standard Fourier and linear-algebra
tools. No measured algorithmic advantage or foundational novelty was established.
Failure of this efficiency comparison does not rule out other useful guarantees.

The next bounded priority is to connect the observer-aware allocation pilot to
one concrete finite range-codec construction, measuring exact Bayes risk and
build/space costs under matched constraints. This tests another substantive
claim rather than enlarging the present frozen search. Revisit Ribbon certificate
optimization only with a specific structural mechanism likely to reduce work
beyond shared exact evaluation. See the [prospectus](../doctoral-prospectus.md)
and [next-goal draft](../next-goal.md).

Reproduction commands, test/coverage results, source hashes, independent reviews
and preservation checks are consolidated in
[validation](../FIXED-GEOMETRY-VALIDATION.md) and its structured record.
