# Observer-aware finite acceptance design

This standalone study compares valid-coincidence membership decisions with the
Bayes decision for the complete decoded tuple. It then enumerates finite
acceptance regions under an exact construction-success constraint. A separate
experiment records private-decoder nonidentifiability witnesses. No manuscript
or production framework interface is changed.

## Membership observation model

Let `pi` be the membership prior and `p[y]` the output distribution conditional
on membership. A member gives the same correctly decoded label in all `t`
instances. Nonmembers give independent outputs across instances; instance `i`
accepts label `y` with probability `alpha[i][y]`, and rejects with the remaining
probability. Reject is JSON `null` / Python `None`.

These `alpha` values describe the nonmember decoded-output source law. For a
generic channel they do not measure decoder-class cardinalities, and no uniform
raw-output assumption is needed for the likelihood calculation.

The observer knows the decoded labels and channel parameters and sees only that
tuple. Additional public artifacts, raw representations, correlated queries, or
other side information could improve the observer's inference. Repeated
instances mean independent maps for nonmembers; repeating a query against one
fixed map does not justify this product model.

Writing `q[y] = product_i alpha[i][y]`, the two exact accuracies are

```text
coincidence: 1 - (1 - pi) * sum_y q[y]
Bayes:       1 - sum_y min(pi * p[y], (1 - pi) * q[y])
```

The coincidence rule always declares membership on a valid diagonal tuple. The
Bayes rule compares the prior-weighted likelihoods on each observation. Reject
and off-diagonal tuples have zero member likelihood. Zero-probability rows stay
in the table and have an undefined posterior, represented by `null`.

`joint_likelihoods` constructs the source laws separately from the closed-form
calculation. The report checks **6,124 channels and 100,608 observation rows**,
including heterogeneous nonmember marginals, binary/ternary alphabets, endpoint
priors, rejects, and one to three repetitions. There are zero formula or
normalization mismatches. Of these boundary checks, 5,221 fail the support
condition needed when nonmember raw outputs are uniform on the entire finite
decoder range; 903 pass that support check. This is not a generic realization
test. `uniform_raw_output_support_gaps` names the positive member labels whose
decoded nonmember mass is zero in some instance. Outside the uniform raw-output
model, those labels can still have nonempty decoder classes. All 477
positive allocations in the design experiments also receive likelihood checks.
The tests include an additional independently written likelihood enumeration.

The width-ten counterexample has `p=(99/100,1/100)` and
`alpha=(1/1024,1023/1024)` in two instances. Coincidence accuracy is
`525311/1048576` (about 0.50098), but Bayes accuracy is
`52166631/52428800` (about 0.995). A defense optimized against the designated
rule can therefore perform poorly against the best tuple-based decision.

The report also executes an exact counterexample to interpreting zero
nonmember probability as absence of a representation. Both total maps on keys
`{0,1,2,3}` have table `(0,1,0,0)`, and the public decoder is identity on raw
tokens `{0,1}`. Stored keys `0` and `1` have latent labels `0` and `1` and decode
exactly; both decoder classes are nonempty. Uniform member queries give
`p=(1/2,1/2)`. Uniform nonmember **input keys** `{2,3}` give raw output `0`
deterministically, so both decoded nonmember marginals are `(1,0)`. Their
deterministic joint is conditionally independent. Coincidence accuracy is `1/2`
and Bayes accuracy is `3/4`. Thus zero decoded mass at label `1` comes from the
nonuniform raw **output** law, despite an available correct representation.
Uniform raw output tokens would instead decode as `(1/2,1/2)`.

## Finite allocation and construction constraint

The allocation search uses homogeneous instances and chooses positive integers
`k[y]` with `sum(k)=E <= 2**width`. This model additionally assumes nonmember
raw outputs are uniform on the entire width-bit decoder range. Under that
assumption, `alpha[y]=k[y]/2**width` and reject mass is `1-E/2**width`.
A disjoint partition into blocks of these cardinalities
realizes every enumerated acceptance vector. These are arbitrary finite
regions, not necessarily one prefix per label. In particular, a complete
binary two-label single-prefix codec only permits probabilities `(1/2,1/2)`;
it cannot realize the width-eight optimum below.

Stored-label counts `n[y]` are separate from the query law `p[y]`. Under an
ideal seed model with independent uniform candidate outputs for the stored
keys, one candidate seed succeeds with probability

```text
B(k) = product_y (k[y] / 2**width) ** n[y].
```

A vector is feasible exactly when `B(k) >= minimum_build_success`. All input
probabilities, products, comparisons, ties, and finite objective values use
`Fraction`; floats and booleans are rejected as probability inputs. The tests
distinguish a threshold exactly equal to `3/16` from one larger by `10**-30`.
Every member label needs both positive acceptance and a positive stored-key
count: a label absent among stored keys cannot have positive probability
conditional on querying one of those keys. The probabilities need not be
proportional to those counts because query frequencies can differ by key.

`1/B` is the expected number of trials **for one construction**, assuming
independent successive candidate seeds. `-log2(B)`, its per-stored-item average,
and the query-weighted `-sum_y p[y]*log2(alpha[y])` are labeled surrogates. They
are not measured storage, measured construction cost, or universal retrieval
lower bounds. The repeated-instance count does not exponentiate this one-seed
constraint: independently building `t` instances would have total expected
trials `t/B`. No seed-search implementation is exercised here.

The search retains every minimizing allocation, the optimum with and without
the build floor, the rule-specific optimum, and the maximum-success baseline.
The Pareto frontier minimizes Bayes accuracy and maximizes `B` across all
positive allocations; exact metric ties remain on the frontier. Each record
also states whether it satisfies the selected build floor.

| Case | Positive vectors | Build-feasible vectors | Positive optimum Bayes accuracy | Constrained optimum Bayes accuracy |
|---|---:|---:|---:|---:|
| Binary uniform, width 8 | 255 | 51 | `46343/65536` | `48527/65536` |
| Binary skew query, balanced training, width 5 | 31 | 25 | `543/1024` | `1959/3200` |
| Same skew query, reversed training, width 5 | 31 | 15 | `543/1024` | `45319/51200` |
| Ternary uniform, width 4 | 105 | 33 | `197/256` | `203/256` |
| Ternary with reject and asymmetric membership prior | 55 | 25 | `8737/10240` | `943/1024` |

For binary uniform member outputs, width 8, total acceptance count `E=256`,
membership prior `pi=1/2`, stored counts `n=(1,1)`, and `t=2`, the optimum is
`(75,181)` or its reversal, with accuracy about 0.70714. Its one-seed success is
`13575/65536`. Requiring `B >= 6/25` changes the optimum to `(103,153)` or its
reversal, with accuracy about 0.74046.
The known continuous balanced baseline is `1/sqrt(2)` at acceptance
`(1/sqrt(2),1-1/sqrt(2))`.

The two skew-query cases use different exact build floors (`1/10` and `1/1000`)
and training counts, so their constrained difference is not a controlled effect
of training counts alone. The tests separately hold the allocation and query
law fixed while changing only training counts: the Bayes accuracy stays fixed
while construction success changes from `27/256` to `3/256`.

For the uniform ternary case, the best positive vector is a permutation of
`(1,6,9)`. If zero regions are permitted solely as a relaxation, `(0,7,9)`
achieves `191/256`; enforcing support costs `3/128` in accuracy before applying
any build floor. Such a zero region cannot represent a full-support member
law. The zero-support relaxation deliberately omits the build constraint.
The continuous balanced baseline also omits both support and build constraints;
its floating roots never decide finite feasibility. It is omitted for the
asymmetric-prior case.

## Separate private-decoder witnesses

Here the observer sees the public maps and raw input/output tokens, with private
decoders and private latent functions. This is a different observation model
from public-codec membership inference.

* **Canonical labels:** identical public artifacts and observations admit latent
  joint laws `(.4,.1,.1,.4)` and `(.1,.4,.4,.1)` under a private column-label
  swap. Their TV distance is `3/5`; any estimator of the named latent joint has
  worst-case expected TV error at least `3/10`. This does not obstruct recovery
  modulo permutations or of permutation-invariant quantities.
* **Private partitions:** both public maps are identity on four uniform tokens.
  The first decoder reads the first bit. The second reads either the first or
  the second bit. Public observations are identical, while the latent joint is
  diagonal or independent uniform. TV is `1/2`, mutual information is 1 or 0
  bits, and the named-joint minimax TV floor is `1/4`.

Equality of the raw one-query law and public maps extends to every iid history
length in these constructed worlds. The corresponding private latent functions
change with the decoders. These abstract finite countermodels establish an
identifiability obstruction under that model; they are not realizations of a
one-way hash construction and do not resolve more restrictive identifiable
codec families or a fixed public latent function.

## Reproduce

Run from the repository root with the existing framework environment:

```bash
observer_tmp="$(mktemp -d)"
framework/.venv/bin/python research/experiments/observer-design/run.py > "$observer_tmp/results.json"
framework/.venv/bin/python research/experiments/observer-design/run.py > "$observer_tmp/results.repeat.json"
cmp "$observer_tmp/results.json" "$observer_tmp/results.repeat.json"
cmp research/experiments/observer-design/results.json "$observer_tmp/results.json"
framework/.venv/bin/python -m pytest research/experiments/observer-design/test_observer_design.py -q
COVERAGE_FILE="$observer_tmp/.coverage" framework/.venv/bin/python -m coverage run --branch --source=research/experiments/observer-design --omit='*/test_*.py' -m pytest research/experiments/observer-design/test_observer_design.py -q
COVERAGE_FILE="$observer_tmp/.coverage" framework/.venv/bin/python -m coverage run --append --branch --source=research/experiments/observer-design --omit='*/test_*.py' research/experiments/observer-design/run.py > "$observer_tmp/results.coverage.json"
COVERAGE_FILE="$observer_tmp/.coverage" framework/.venv/bin/python -m coverage report -m
```

`run.py` needs only the Python standard library. The JSON has no timestamps,
randomness, filesystem paths, or timing data. Exact quantities are rational
strings; descriptive logarithms/roots are JSON numbers. The subprocess test
compares the generated report to the checked-in JSON. Floating descriptions may
vary in their final digits across different Python/libm platforms; exact
quantities and decisions do not use them. Repeat output and coverage data stay in
the temporary directory. TDD and validation records are in `PROGRESS.md`.
Schema version 2 scopes the support diagnostics to uniform raw outputs and adds
the finite-map counterexample; allocation results are unchanged.

## Interpretation and limits

Finite likelihood inference, the balanced capped-majorization relaxation, and
generic constrained allocation are established elementary tools. This search
does not supply a scalable constrained algorithm or demonstrate novelty. Its
integer-budget constraint and multiplicative seed-success constraint suggest
comparison with separable nonlinear knapsack and channel-design methods before
a broader contribution is claimed. Exhaustive complexity grows as
`binomial(E-1,m-1)`; these grids contain only two or three labels.

The study preserves failed candidates explicitly: minimizing coincidence can
leak strongly to Bayes inference; a zero-region continuous/finite relaxation can
violate correctness; and an unconstrained membership optimum can violate a
construction budget. These are finite findings within the declared model.
Dependence between nonmember maps, real seed-search correlations, actual storage
costs, richer observations, adaptation, and historical priority require
separate analysis. Independent mathematical and code review belongs to the
parent prospectus assessment.
