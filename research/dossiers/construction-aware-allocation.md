# Construction-aware finite acceptance allocation

Status: complete, independently reviewed and reproduced; 474 integrated tests pass.
Baseline `c5de2dc`; predeclaration `22ff160`.

## Question and probability contract

Can finite acceptance allocation reduce the Bayes membership accuracy of a
specified decoded-tuple observer while meeting an actual seed-search budget?
The [specification](../construction-aware-allocation-spec.md) fixes one binary
range codec, three scenarios, a 256-seed bank and 4,096 common nonmember queries.
Each build draws bank indices with replacement and stops at correctness or 128
attempts. Positive support and exact member correctness are mandatory.

The native objective averages the optimal accuracy **for each fixed artifact
pair** over every ordered pair of successful seeds. It includes pairs with equal
seeds. The optimum of the pooled channel is a separate hidden-build observation
model. The auditor knows the finite population; the attack sees the decoded tuple
and its calibrated law, not the query key, raw tokens or an adaptive interface.
The public-decoder assumption is explicit and does not resolve private-decoder
recovery or full public-artifact security.

## Construction boundary

The evaluator is the original 2022 `bernoulli::hash_map` template, preserved
byte-for-byte. A new bounded builder follows the historical entropy-map search
architecture; the broken archived builder is not executed or silently repaired.
The hash facade uses pinned FNV/SplitMix code. This noncryptographic finite pilot
does not establish a one-way trapdoor or an independence theorem.

Actual feasibility uses the fraction of successful seeds in the frozen bank,
with floor 1/16. The product of ideal decoder masses is a comparison model.
The finite native oracle uses query-side information and its complete cost must
be charged. It is a baseline for this known population, not a learned rule with
held-out generalization or an efficient large-scale design method.

## Established overlap and surviving test

The [fresh primary review](../reviews/2026-10-14-allocation-prior-art.md) matches
homophonic region allocation, QIF/Bayes vulnerability, constrained channel design,
finite multiple-choice resource allocation, and generic seed-search accounting.
The specialized ideal binary optimizer follows from a log-concave feasibility
interval and a piecewise-convex objective. These are established ingredients;
the exact local specialization does not by itself establish historical novelty.

The [derivation](../derivations/construction-aware-allocation.md) separates the
ideal product law, actual bank feasibility, stopping and successful-build
conditioning. It also identifies same-key heterogeneity and known-versus-hidden
artifact choice as distinct reasons a product or pooled calculation can fail.

## Exact finite outcome

The original native run and independent reproduction agree. Lower Bayes accuracy
means greater membership error for this observer. All methods below use the same
actual build-success floor and 32-byte pair format; the uniform proposal is
repaired when necessary. Scores average over every successful ordered seed pair,
not just the 64 measured pairs.

| Hash mode / scenario | Uniform proposal after repair: k, accuracy | Native optimum: k, accuracy | Gain over uniform | Gain over best other baseline |
| --- | --- | --- | ---: | ---: |
| Unmodified / balanced | 128, .745555 | 182, .706197 | .039358 | .000068 |
| Unmodified / skew query | 128, .748979 | 223, .614177 | .134802 | .000106 |
| Unmodified / reversed training | 128, .743126 | 140, .738411 | .004715 | 0 |
| Biased / balanced | 128, .716710 | 121, .706425 | .010285 | .010285 |
| Biased / skew query | 128, .682965 | 190, .614238 | .068727 | .000484 |
| Biased / reversed training | 82, .752530 | 82, .752530 | 0 | 0 |

Three comparisons meet the predeclared 1/64 effect threshold against uniform.
None meets that margin against the best other baseline. The latter is an
additional competitive comparison, not a replacement for the frozen criterion.
In the two unmodified balanced-training scenarios, the continuous/ideal methods
already achieve almost all the improvement. Under reversed training, simple
projection reaches the native optimum. Under biased reversed training, all five
methods select the same cut after baseline repair. The four non-native proposals
are repaired; the native optimum is already feasible. There is no supported new
superior optimizer.

The term `unbiased` in machine-readable mode names means **no added bias
transform**; it is not a proved uniform-output property. The biased control
changes the optimum and can reverse the ideal recommendation: for balanced p,
the ideal cut 75 scores .742416, worse than the uniform proposal's cut 128
evaluated in that same biased mode (.716710).

## Construction costs and failures

At native optima, exact unbounded expected iid bank trials per artifact are respectively
6.4, 11.6364, 16, 5.22449, 10.6667 and 16. The actual 128-build batch averages
are 7.25, 11.7656, 14.1328, 5.25781, 12.5938 and 18.2344. These are different
quantities: the former follows from the finite bank and declared sampling law;
the latter is work on the saved pseudorandom streams, including capped failures.
The cap-conditioned and truncated expectations are retained separately.

Twenty unique batches execute 2,560 artifact builds, with aliases recorded for
identical method/scenario requests. There are 41 failures: one in the feasible
biased reversed-training batch and 20 in each of two unrepaired transfer
batches. The transferred cuts 128 and 140 each have actual success probability
1/64 in the biased reversed-training bank, violating the 1/16 floor. Their
failures are retained; omitting them would hide a real construction mismatch.
Every emitted artifact has exact member correctness.

The native oracle prepares 4,197,376 raw words across four training/mode banks
and 950,107 ordered seed-pair query tables. Reusing the two-label-count bank for
both priors gives 1,530 scenario/allocation scores and 1,790,419 scored ordered
pairs. This preprocessing is additional work, not a free input to a practical
optimizer. Shared-bank preprocessing uses 8,394,752 primitive hash calls,
435,829 training predicates, 98,455,552 query predicates and 60,806,848 pair
popcounts. The independent in-run verifier adds 300,032 Python hash calls and
repeats those training predicates. The experiment always prepares the full oracle for validation;
baseline selection needs only training-side feasibility, but no independently
timed standalone baseline pipeline is claimed. The reviewed full pipeline took
3.052 seconds on the recorded machine, including 0.602 seconds of independent
verification; it excludes compilation and writing its own final timing file.
This single-run observation is not a language-normalized speed comparison.
The [complete work records](../experiments/construction-aware-allocation/results-reviewed/)
and [validation](../ALLOCATION-VALIDATION.md) retain costs and timing boundaries.

## What the counterchecks establish

All raw bank words and pair diagonals match an independently written Python
implementation. Successful-build conditioning and common-key dependence are
measured rather than assumed. The exact same-key ensemble excess diagonal is
the across-key variance of successful-seed output probabilities. The score of
the pooled channel can be smaller than the mean fixed-artifact score; only the
latter drives the native allocation objective.

Reusing the first artifact in both tuple positions provides a concrete
dependence control. In the unmodified balanced uniform batch, mean accuracy
drops from about .73797 for sampled independent builds to .50220 for reuse.
That control uses one build/16 bytes and is explicitly excluded from the
equal-cost main comparison. It falsifies the product-output approximation;
it does not establish security against richer observations.

## Contribution and practical limits

This is a supported finite construction/risk tradeoff with explicit failure and
conditioning records, plus an exact special-case reduction to known optimization.
It does not establish historical novelty, a practical cryptographic construction,
an advantage reaching 1/64 over the strongest other matched baseline, or a
practical efficiency advantage. Smaller positive native advantages do occur.
The tiny public seed bank, noncryptographic hash, known finite query population,
two/four-key training sets and calibrated tuple observer are material limits.
The study deliberately does not claim held-out performance, adaptive-query
protection or optimal compressed seed storage.

If further research is commissioned, the remaining compiler-contract direction
should test whether transported representation laws and inactive-arm obligations
add a useful capability to standard representation-assignment planning. A broader
allocation study needs a concrete application and a richer validated observer;
enlarging this oracle alone would not resolve the novelty gap. The user's later
clarification instead prioritizes [one peer-reviewed side-project paper](../publication-triage.md)
from existing results; the compiler remains optional backlog.

## Review and reproduction

The [mathematical review](../reviews/2026-10-14-allocation-math-review.md),
[code review](../reviews/2026-10-14-allocation-code-review.md) and
[independent native reproduction](../reviews/2026-10-14-allocation-reproduction.md)
support the stated finite result. All three consequential code-review findings
were fixed; original results remain intact beside the reviewed rerun. Independent
arithmetic reproduction is separate from observational timing. See
[validation commands and coverage limits](../ALLOCATION-VALIDATION.md) and the
[experiment README](../experiments/construction-aware-allocation/README.md).
