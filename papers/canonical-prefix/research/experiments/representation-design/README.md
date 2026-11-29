# Codec synthesis and representation design

Status: umbrella experiment design. The [codec geometry study](../codec-geometry/README.md)
and [observer allocation study](../observer-design/README.md) implement bounded
pilots. The [fixed-label study](../fixed-label-codecs/README.md) adds exact
representative-policy feasibility and deletion profiles through depth four and
four rows; broader native and quantitative-optimization targets remain open.

The first strand studies attainable decoder laws
under explicit storage constraints. A later strand optimizes representations
for an actual computation and requires a trustworthy observation model and
construction law. Implementations live in the linked study directories; this document retains the broader targets.

## Operational codec synthesis

Specify a complete prefix tree, a target rational law, allowed stored classes,
allowed representatives and a storage budget. Keep canonical representatives,
arbitrary within-class choices and actual native-builder outputs separate.
Start under the declared uniform-span model. Enumerate small feasible stores
and compare their laws with the manuscript's arbitrary-subspace parametrization.
This directly tests which existential witnesses are operationally available.

The completed follow-up shows that supplied-subspace selection is classical
matroid intersection, and full-tail fixed-label feasibility for a promised
realizable law reduces to explicit prefix-rank tests. The onset of any decoded-law
change under deletion is deepest-hit projected cogirth. Those cases are solved
baselines; positive severity under restrictions needs a separate objective.

For robustness, calculate the smallest common deletion set that changes the
whole law by at least a specified total-variation distance. Retain both projected
ranks and labeled class hit conditions. Compare the result with per-projection
cogirth/generalized-weight summaries and look for instances those summaries
cannot distinguish. Under a complete affine partition the distance equals the
baseline mass of newly missed classes; use that identity as an independent
oracle. Do not assume optimal deletion sets are nested.

The [dual criterion](../../theory-notes.md#a-dual-criterion-for-robustness-under-every-representative-choice)
also gives polynomial rank tests for verifying that a given support guarantees
full control under every representative choice. Minimum-support optimization is
a separate covering problem, not yet a new algorithm or complexity result.
Before pursuing a theorem, compare the precise
problem with constrained code enumerators, affine blocking, matrix completion
and matroid interdiction. Record infeasible cases as well as witnesses.

## Observation-aware allocation and granularity

Start with a small correlated input distribution and finite budget. Enumerate
admissible factorized/joint encodings and multiplicity allocations. Compare
uniform allocation, probability-proportional homophones and joint encoding.
Measure total expanded training rows, artifact bytes, correctness, rejection,
posterior guessing and mutual information under the same declared observer.
Include the artifact and reused-query history when those are visible.

Classical allocation `K(x)` proportional to input probability and modern
frequency-smoothing encryption are direct prior art: `homophonic1990` and
`fse2018` in the [catalog](../../sources.json). Flattening the token marginal
does not by itself reduce the observer's posterior knowledge. A public identity
channel with uniform inputs is a required counterexample control.

The candidate contribution is a constrained optimization result combining
representation granularity, real backend restrictions and an explicit inference
objective. First compute exact Pareto sets on tiny instances. Then investigate
whether a scalable algorithm or bound reproduces them under stated assumptions.
If the optimizer only rediscovers proportional allocation for a marginal-entropy
objective, classify the result as a reproduced baseline rather than a new theorem.

Do not optimize an entropy ratio as a confidentiality proxy without establishing
its relation to the chosen observation/secret experiment. Distribution drift,
online learning and adaptive retuning are later extensions requiring history and
estimation models of their own.
