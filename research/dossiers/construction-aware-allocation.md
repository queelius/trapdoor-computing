# Construction-aware finite acceptance allocation

Status: active frozen study; native results and independent review pending.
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

The experiment must compare repaired uniform, probability-proportional,
continuous, ideal discrete and exact native allocations under the same actual
build constraint and storage. Biased-output and reused-artifact controls are
falsifiers. A finite measured improvement, a reduction to known optimization,
and a bounded failure are all valid outcomes. Results will be added after the
frozen native run and independent audit.
