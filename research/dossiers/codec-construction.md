# Direction 1: constrained decoder laws and deletion severity

Status: reviewed conditional feasibility, exact fixed-subspace deletion design
at bounded rank, coding reductions and finite pilots. The latest focused
[native-law dossier](native-law-deletion.md) records actual rebuilds and conditional
probability certificates; the [deletion-design dossier](deletion-design.md) retains
the abstract optimizer results and limits.
The fixed-label follow-up resolves part of the proposed question using established
matroid theory. Historical priority for the prefix specializations remains
unestablished; no foundational novelty or native-construction guarantee is claimed.

## Precise questions and what is now solved

A complete binary prefix codec assigns a distinct label to every leaf. Logical
stored rows must respect prescribed labels and permitted within-class words.
The decoded law is always conditional on uniform sampling from their span.

Three requests need separate answers:

1. **Supplied subspace:** choose one representative per row slot whose span is
   exactly the required `U`. This is classical Rado–Perfect selection / matroid
   intersection, provided every obligatory allowed fiber is nonempty.
2. **Known realizable target law:** permit any span with that law. With full
   prefix classes, positivity, the sharp minimum row count and one rank test per
   stored depth decide prescribed-label feasibility.
3. **Arbitrary proposed law or robust design:** deciding inverse realizability,
constructing a witness without one, and obtaining useful structural or scalable
positive-severity algorithms beyond the new finite DP remain separate targets.

The first two are no longer unsolved novelty targets. A native Ribbon build's
physical words and actual query distribution remain a different experiment.

## Closest work under matched assumptions

[Welsh (1969), Section 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf/transversal-theory-and-matroids.pdf)
explicitly gives the Perfect-attributed partial-transversal extension of Rado's
theorem. Linear independence plus per-row selection is established matroid
intersection. Affine fibers compress to polynomially many actual spanning points;
this preserves all union ranks needed for feasibility. It does not preserve
optimal deletion robustness.

[Generalized weights](https://arxiv.org/pdf/2406.13658) and
[matroid rank reduction](https://arxiv.org/pdf/1211.4853) already describe deletion
thresholds for rank loss. Prefix projection profiles and partition-intersection
counts also overlap [ordered codes](https://arxiv.org/pdf/cs/0702033) and
[partition enumerators](https://arxiv.org/pdf/1304.1207).
The [focused comparison](../reviews/2026-10-13-fixed-label-prior-art.md) records
exact theorem matches and limits, including inaccessible original papers.

## Reviewed derivations

The earlier [canonical-realization lemma](../derivations/canonical-realizability.md)
shows that freely selected canonical generators realize every complete-prefix
subspace law. A witness can be reduced to dimension
`k=max(-log2(q_y))` over positive masses. This never authorized preserving a
particular training-label multiset during arbitrary canonicalization.

The new [fixed-label derivation](../derivations/fixed-label-feasibility.md)
uses nested prefix kernels to specialize Rado–Perfect. For a supplied `U`,
require all stored leaves to be hit, `m>=dim U`, and at each stored depth `ell`:

`number of shorter rows + rank(longer/equal row prefixes truncated to ell)`
`>= rank(prefix projection of U at ell)`.

For a promised realizable target law, replace the dimension by `k` and the
right side by `-log2(q_y)` at any stored leaf of that depth. This is independent
of which minimum-rank witness realizes the law. It does not apply unchanged to
canonical or restricted-tail representatives, or establish the realizability
promise. The bounded implementation checks that promise against all subspace laws.

For nested spans, total variation is the original mass of newly missed affine
leaves. **Exact preservation** requires only the projection at the deepest
originally hit leaf to retain rank. Its first positive-loss deletion threshold
is therefore ordinary projected code distance/cogirth. This closes another
potential overstatement of a new whole-law robustness result.

Positive loss magnitude retains more information. On leaves `0,10,110,111`, a
single store can retain words with identical complete prefix-rank profiles yet
incur TV `1/4` or `3/8`. A four-row, repeated-label example also shows affine
candidate compression worsening optimal one-deletion loss from `0` to `1/4`,
while preserving the same span, labels and baseline law. A sharp odd/even
single-erasure redundancy bound supplies a solved binary-circuit control.

These statements have an [independent mathematical review](../reviews/2026-10-13-fixed-label-math-review.md)
and separately implemented finite checks. They are elementary specializations
and counterexamples, not certified historical firsts.

## Reproducible finite evidence

The [fixed-label study](../experiments/fixed-label-codecs/README.md) checks all
complete codecs through ambient width four and all indexed-word multisets with
at most four rows: **3,293,320 codec/store pairs** across ambient widths and
**42,107,579** fixed-label/catalog-law feasibility comparisons, with zero
criterion mismatches. Row order is deduplicated; repeated instances are retained.

At width four, 675,999 feasible label/law groups lack a canonical realization;
104,208 lack a realization when only the first tail bit may vary. These gaps
concern those representative restrictions, not unrestricted fixed-label feasibility.

The study computes exact worst-deletion-TV profiles for all budgets. One group
under the one-free-tail-bit policy has crossing Pareto profiles: better loss at
one deletion requires worse loss at two. That comparison holds labels and law
fixed but permits different realizing spans. Other saved witnesses hold the span
fixed and still show different robustness. These feasible sets must not be pooled.
No unrestricted-policy crossing occurred within this finite box; that is not a
general theorem. Validation and limitations are in
[the follow-up validation record](../FIXED-LABEL-VALIDATION.md).

## Deletion-design follow-up and falsifiers

Start with **fixed-subspace severity design**: an explicit `U`, a distinct-leaf
unequal-depth codec, prescribed labels, affine representative restrictions and a
deletion budget `t`. Require the chosen rows to span that same `U`, and minimize
worst-case positive TV. The broader law-only variant may choose another span and
needs separate reporting.

A credible contribution would be a tractable family, a matched complexity
reduction, or an algorithm with a demonstrable advantage over coding/flat-based
baselines. Feasibility alone and the onset of any loss already have the reductions
above. Falsify a design by an illegal row, a wrong baseline law, an omitted worst
deletion set, or an advantage that disappears under an equivalent known method.

That bounded investigation is now recorded in the [focused dossier](deletion-design.md).
Worst indexed-deletion loss equals maximum missed-leaf mass over subspaces with
at most t selected positions outside. Maximal bad subspaces give exact threshold
cuts; a capped-multiplicity DP is FPT in required rank and budget for explicit
affine slots. It is a finite exact algorithm with large rank dependence, not a
general scaling result. Two families reduce to generalized weights. Singleton
restrictions give a matched binary minimum-distance hardness reduction for
zero-loss verification, not hardness of unrestricted representative choice.

The 124-case study finds equal rank-loss curves with unequal decoded severity,
but no strict advantage over the best TV attained among all maximum-distance
stores within its bounds. The [fresh prior-art comparison](../reviews/2026-10-13-deletion-design-prior-art.md)
includes Bentert and selectively traced references and subsequent work.
Historical priority remains unresolved.

The native follow-up now measures 266 successful artifacts and 260 deletion
comparisons on one fixed 65,536-key nonmember universe. Genuine rebuilds can
change decoded laws by about 0.417 with zero ideal span loss. The two diffuse
fixtures have exact simultaneous transfer uncertainty below 0.056, while reviewed
structural certificates narrowly miss 1/8 on two deletions each. The latter is
bound slack, not actual failure of the finite diffuse laws. Local-window laws
explain the native observations within 0.009 across the complete study.

The [native-law dossier](native-law-deletion.md) distinguishes established
Fourier tools, actual measured masks, unsupported empty rebuilds and unresolved
priority. The [fixed-geometry follow-up](fixed-geometry.md) now closes the declared
control: all 256 genuine fixed192 deletions are certified within 1/8 by coupled
B, while A certifies none. Concentrated biased laws remain stable rather than
becoming uniform. A zero-free deletion invariant and a nested-system TV=1
counterexample delimit the generalization.

Matched exact Fourier evaluation and native enumeration beat the implemented
certificate, and all methods use the same nonzero parity-mask union. This is a
useful finite-family difference contract, with standard underlying algebra;
no broader native-hash theorem or new efficient algorithm is established. Further
work needs a specific structural mechanism beyond shared exact evaluation. The
next bounded execution priority is the other developed pilot: construction-aware
observer allocation, as described in the [prospectus](../doctoral-prospectus.md).
