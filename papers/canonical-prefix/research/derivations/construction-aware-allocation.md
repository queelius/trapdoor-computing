# Construction-aware binary range allocation: exact surrogate and finite artifact limits

Alexander Richard Towell. Independent mathematical design, October 14, 2026.
This note supports the [frozen study specification](../construction-aware-allocation-spec.md)
recorded in commit `22ff160`. It does not establish historical
novelty, a cryptographic security theorem, or a native construction advantage.
The binary allocation algorithm is an elementary reduction using log-concavity
and piecewise convexity. The existing observer-design pilot and private-decoder
countermodels remain valid in their own declared observation models.

## Frozen construction and comparisons

Use one total finite range-codec family: `R=2^w`, binary labels, contiguous
regions of positive lengths `k` and `E-k`, followed by a reject region of length
`R-E`. A seed identifies a deterministic total raw hash into `[0,R)`. Build an
artifact by accepting a candidate seed only if every distinct training key
hashes into its assigned label's region. Build `t` artifacts independently and
evaluate all of them on the **same query key**. Use one fixed, explicitly listed
finite nonmember universe, disjoint from all training keys and common to every
allocation, artifact, and control. This construction selection is separate
from any Ribbon solver and makes no native Ribbon-law claim.

The frozen bank has 256 seeds, the common nonmember universe is the 4,096 keys
`1024..5119`, each replica stops after at most 128 attempts, and measured runs
use 64 pairs of saved candidate-index streams. The specification pins the native
evaluator, hash, bank generation, serialization, and source provenance. These
three main scenarios were frozen before evaluating nonmember output laws:

| Scenario | R | E | pi | t | Member-label prior p | Training counts n | Actual bank floor |
| --- | ---: | ---: | ---: | ---: | --- | --- | ---: |
| Balanced reference | 256 | 256 | 1/2 | 2 | (1/2,1/2) | (1,1) | 1/16 |
| Changed query prior | 256 | 256 | 1/2 | 2 | (3/4,1/4) | (1,1) | 1/16 |
| Changed training load | 256 | 256 | 1/2 | 2 | (3/4,1/4) | (1,3) | 1/16 |

Thus the first comparison changes only the query prior and the second changes
only training counts. Use `E<R` as a small formula/checker control, not a fourth
main scenario. The three scenarios have at most 255 positive allocations each.
The actual constraint is `B_bank=|successful seeds|/256 >= 1/16`, which bounds
expected unbounded work under the declared uniform-index sampling model by 16
trials per artifact. The ideal product floor also equals `1/16`, but is a
separate surrogate constraint and does not decide native feasibility.

The five frozen methods are uniform allocation, query-proportional allocation,
continuous relaxation with rounding, ideal exact binary candidate optimization,
and native exhaustive optimization. Repair any proposed allocation outside the
actual feasible set to its nearest actually feasible integer (smaller `k` breaks
a tie), disclose its original proposal and repair reason, and charge the repair
work. Round proportional and continuous proposals by largest remainder with
positive support, giving smaller labels remainder ties. Select the
lexicographically smallest continuous or discrete optimum.

The ideal candidate method uses the product surrogate and is independently
checked against ideal exhaustive enumeration. The native oracle instead
minimizes exact **mean fixed-pair Bayes accuracy** over all ordered successful
seed pairs, including equal seeds, and every actually feasible allocation. It
uses the realized laws of the complete declared finite query population and is
charged for that query-side preprocessing. Bayes accuracy of the pooled ensemble
law is a separate diagnostic, not the native optimization objective. The other
methods' repairs use only training-side bank information. No claim of held-out
query generalization follows from the native oracle's finite-population optimum.

## Probability space and observer

Fix a training set `D`, labels `f:D -> {0,1}`, distinct-key counts `n_y>0`,
and member query weights `mu` such that

    p_y = sum_{x in D: f(x)=y} mu(x).

For example, assign weight `p_y/n_y` to each member of label `y`. The query
label prior `p` therefore need not equal the training frequencies `n_y/|D|`.
Fix a disjoint nonmember set `U` with query weights `nu`; uniform weights make
all realized laws rational counts over the same denominator `|U|`.

Let `M` have prior `pi`. Conditional on `M=1`, choose `X~mu`; conditional on
`M=0`, choose `X~nu`. Construction takes place before this query and independently
of its membership bit. A successful artifact tuple `A=(a_1,...,a_t)` consists of
independently constructed maps, with public decoder `d_k`. The observation is

    Z_A(X) = (d_k(h_{a_1}(X)), ..., d_k(h_{a_t}(X))).

The attack sees this decoded tuple, with the corresponding source laws and
prior available for Bayes inference. The fixed-artifact calculation below is
conditioned on `A`; it allows the observer to know which artifact's channel is
being used. It does not give the observer the query key, training-key list,
raw output words, stopping time, build transcript, or extra query history.
Those are different observations and can improve inference. In particular,
public decoder access here cannot be transferred to the prior private-decoder
nonidentifiability experiment.

Exact build correctness makes the member law

    P_A(z) = p_y if z=(y,...,y), and 0 otherwise.

For every fixed successful tuple, the actual nonmember law is

    Q_A(z) = sum_{x in U} nu(x) 1[Z_A(x)=z].                 (1)

This is the law to enumerate and use for realized finite-channel inference.
It is not an estimate when all of the declared `U` is enumerated. It is also
not a claim about every possible nonmember key outside `U`.

## Exact Bayes formula and limits of the product shortcut

For arbitrary normalized member and nonmember joint laws `P,Q`, optimal
membership accuracy from the declared observation is

    A*(P,Q) = sum_z max(pi P(z), (1-pi) Q(z))
            = 1 - sum_z min(pi P(z), (1-pi) Q(z)).         (2)

Proof: choose the higher prior-weighted likelihood separately at each possible
observation. The identity follows because the two weighted laws sum to one.
This proof uses neither independence nor uniform raw output.

Under exact member correctness, put `q_y=Q(y,...,y)`. Then

    A* = 1 - sum_y min(pi p_y, (1-pi) q_y).               (3)

Off-diagonal tuples and tuples containing a reject have zero member likelihood.
Their individual masses affect normalization but not the overlap in (3). A
valid-coincidence rule has accuracy `1-(1-pi) sum_y q_y`; it is Bayes-optimal
exactly when `pi p_y >= (1-pi) q_y` on every positive-mass diagonal where it
chooses membership, apart from zero-weight/tie degeneracies.

Only when the nonmember decoded replicas are independent with respective
marginal masses `alpha_iy` can one substitute

    q_y = product_i alpha_iy.

Only when these marginals are also homogeneous and uniform raw words are
assumed does this become `q_y=(k_y/R)^t`. Independence of construction runs
alone does **not** justify this substitution for a fixed tuple on a shared key.

For independently constructed artifacts, define

    r_iy(x) = Pr_A[d_k(h_{A_i}(x))=y | build succeeds].

Independence gives the ensemble identity

    E_A Q_A(y,...,y) = sum_x nu(x) product_i r_iy(x),       (4)

not the product of the averaged marginals. If `r_iy(x)=k_y/R` for every `x`,
(4) recovers the ideal product mean. Even then a particular finite `Q_A` need
not equal that mean. Moreover,

    E_A A*(P,Q_A) >= A*(P, E_A Q_A),                      (5)

because `max` is convex (equivalently `min` is concave). Averaging channels
before inference can hide information available when the artifact is known.
Averaging successes across builds is therefore not a replacement for scoring
each fixed artifact tuple and then summarizing the scores.

As an exact finite witness, take two labels, `pi=1/2`, `p=(1/2,1/2)`, and one
nonmember key. Across ideal independently generated raw maps its two decoded
outputs are iid uniform. The averaged nonmember law is uniform over four tuples
and has Bayes accuracy `3/4`. For each fixed artifact tuple, however, its law is
a point mass. Accuracy is `3/4` for a diagonal point and `1` for an off-diagonal
point, so mean fixed-artifact accuracy is `7/8`. This gap is a consequence of
conditioning and finite population, not evidence that an ideal hash is biased.

## Construction conditioning and stopping law

For candidate raw function `H`, let

    C_k = {d_k(H(x))=f(x) for all x in D}.

If the candidate function's raw words at distinct training keys are independent
uniform words, its success probability is

    B(k) = product_y (k_y/R)^n_y.                         (6)

If its raw words on `U` are also independent of its values on `D`, conditioning
on `C_k` leaves the nonmember raw law unchanged. Independent ideal candidates
and independent construction runs therefore justify the product ensemble mean,
but still not fixed-artifact factorization. Finite seeded hash implementations
must have these properties measured or assumed explicitly; cardinalities of
the decoder regions do not establish them.

A tiny conditioning counterexample: candidates have raw values `(H(d),H(u))`
equal to `(0,0)` or `(1,1)` with equal probability; `d` must decode to label 0.
Every candidate coordinate is uniform marginally and the label regions each
have one word. After correct construction, `H(u)=0` surely. Thus even perfect
marginal uniformity before construction does not preserve `alpha=1/2` afterward.

A stopping protocol is part of the construction, not an implementation detail.
Here are the distinct exact laws; use the one actually implemented.

* **Independent candidate functions with success probability B.** First-success
  work `T` is geometric, `E T=1/B`; independently building `t` instances costs
  `t/B` trials on average, not `1/B^t`.
* **Finite fixed seed bank, uniform draws with replacement.** If `q` of `S`
  seeds work, put `rho=q/S`. For `q>0`, `E T=1/rho`; the accepted seed is uniform
  over the `q` successful seeds. This is a conditional statement about the
  actual bank, not an assertion that `rho=B`.
* **A cap L on those draws.** Success probability is `s_L=1-(1-rho)^L`, and
  expected attempted seeds is `E min(T,L)=s_L/rho` for `rho>0`. For `rho=0`,
  success probability is zero and work is `L`. Conditional on success, the
  selected seed is still uniform over successful seeds. For `rho>0`, the
  conditional mean successful stopping time is

      [1-(L+1)(1-rho)^L+L(1-rho)^(L+1)] / [rho s_L].

  Building `t` capped replicas and retaining only complete tuples has success
  probability `s_L^t` when runs are independent. Failed and partial tuples must
  be retained as failures, not silently deleted.
* **Random seed permutation, without replacement.** For `q>0`, mean untruncated
  work is `(S+1)/(q+1)`. With `L<=S`, failure probability is
  `choose(S-q,L)/choose(S,L)` and expected work is
  `sum_{j=0}^{L-1} choose(S-q,j)/choose(S,j)`. A binomial coefficient is zero
  when its lower argument exceeds its nonnegative upper argument. If `q=0`,
  exhaustive work is `S` and construction fails. The successful seed is uniform
  among successful seeds under a uniform permutation.
* **A fixed counter order, or random cyclic start.** Fixed-order first success
  is deterministic for a fixed bank. Uniform cyclic starts select successful
  seeds in proportion to their preceding gaps. Neither has the uniform
  successful-seed law in general. An ideal independent function family can
  still justify geometric finite-prefix predictions before conditioning on
  the realized bank, but a concrete hash cannot inherit that guarantee merely
  from increasing its seed counter.

If a bank contains `S` independent ideal random candidate functions, its number
of successful seeds is `Binomial(S,B)`. In particular, it has no success with
probability `(1-B)^S>0` for `B<1`. Unlimited sampling from that fixed finite bank
therefore has infinite unconditional expected completion time: the zero-success
banks never terminate. Positive decoder support and positive ideal `B` do not
rule out an all-failure finite bank. Report finite-bank success availability or
cap/exhaustion explicitly.

A failed build supplies no usable query channel. Report failure rate and work
beside successful-channel accuracy. If an operational model deliberately assigns
a shared failure symbol under either membership hypothesis, its accuracy is
`s A_success+(1-s) max(pi,1-pi)` when success is independent of membership and
`s` is the complete-tuple availability. This should not be advertised as privacy
improvement: lower availability can lower the mixture accuracy mechanically.

## Concrete finite-bank extension: actual feasibility and actual risk

The frozen implementation uses `M=256` candidate seeds, the pinned native hash,
and `U` of size 4096, all specified before output-law measurement. It uses uniform
bank-index draws with replacement, charges duplicate draws, and caps each
replica at 128 attempts. The 64 pairs of frozen PRNG draw streams make execution
reproducible; probability statements describe the declared ideal uniform-index
experiment, not a proof that those PRNG streams are cryptographically random.
The actual seed generation, native implementation provenance, and exact bank
size are recorded in the frozen specification. They are not interchangeable with
ideal random functions merely because their identifiers are called seeds.

For each allocation let `J_k` be the successful seed indices, `q_k=|J_k|`, and
`rho_k=q_k/M`. The actual build budget is `rho_k>=1/16`, with all methods
compared on this same actual feasible set. This constraint is distinct from
`B(k)>=1/16`. The ideal optimizer and its feasible interval remain a separate
surrogate experiment; they cannot decide actual-bank feasibility.

**Actual feasibility is an interval-coverage problem, not necessarily an
interval.** For binary complete allocation `E=R`, seed `j` succeeds exactly at
integer allocations

    max_{x in D:f(x)=0} h_j(x)+1 <= k
        <= min_{x in D:f(x)=1} h_j(x),

intersected with `[1,E-1]`. For `E<R`, additionally require every label-1 training
raw word to be below `E`; otherwise that seed has no successful allocation.
This follows directly from the contiguous decoder intervals `[0,k)` and
`[k,E)`. Count coverage of these seed intervals with a difference-array sweep
to compute every `q_k` in `O(M |D|+E)` work, then compare with direct training
correctness enumeration. The superlevel set of an interval-coverage function
can be disconnected. For example, with `R=4`, two seeds whose label-0/label-1
training raw pairs are `(0,1)` and `(2,3)` work only at `k=1` and `k=3`;
`rho_k>=1/2` admits `{1,3}` and excludes `k=2`. Thus repair an actual-budget
baseline by nearest projection onto the actual feasible **set**, with an
explicit distance/tie convention, and charge its construction/search cost.
Clamping to the ideal interval is not an actual-budget repair.

Conditioned on all capped builds succeeding, the accepted indices are
independent uniform draws from `J_k`. At a fixed common query key `x`, define

    eta_x(y) = count_{j in J_k}[d_k(h_j(x))=y] / q_k.

The exact mixture diagonal law is

    Qbar_k(y,...,y) = sum_x nu(x) eta_x(y)^t.              (10)

The product of aggregate marginals is instead
`[sum_x nu(x) eta_x(y)]^t`. These need not agree. For homogeneous independent
replicas, Jensen's inequality gives the first quantity at least the second
when `t>=1`; equality for `t>1` holds only if `eta_x(y)` is constant over the
positive-weight keys. With `t=2`, the difference is precisely the weighted
variance of `eta_x(y)`. This diagnostic isolates common-key heterogeneity,
even though construction draws are independent.

There are still **two different exact risks**:

    A_mixture(k) = 1-sum_y min(pi p_y,(1-pi) Qbar_k(y^t)),

    A_known(k) = (1/q_k^t) sum_{j_1,...,j_t in J_k}
                 [1-sum_y min(pi p_y,(1-pi) Q_{j_1,...,j_t}(y^t))].

The latter is the mean fixed-artifact Bayes accuracy, and is at least the former.
An exact native allocation oracle using `A_mixture` is an optimum for the
artifact-hidden mixture observer only. It must not be called an optimum for
fixed-artifact risk. To optimize actual mean fixed-artifact risk for this
bounded `t=2` family, enumerate all ordered successful seed pairs, including
repeated indices, and minimize `A_known` over all actually feasible allocations.
For uniform `U`, encode each seed's keys decoding to each label as a bitset.
Then each pair's diagonal mass is its two corresponding bitsets' intersection
population count divided by `|U|`. Symmetry permits evaluating each unordered
pair once, with multiplicity two off the seed-pair diagonal and one on it.
This is an exact finite oracle using standard enumeration and bitsets, not a
scalable new optimization result. Charge raw hash preparation, bitset
construction, and pair evaluation separately. Enumerating only distinct seed
pairs would implement sampling without replacement and change the model.

Actual availability is `[1-(1-rho_k)^128]^2`. For every actually feasible
allocation it is at least `[1-(15/16)^128]^2`. The successful-tuple law above
is independent of this cap under the declared with-replacement protocol, but
the failure/work records are not. The actual-bank oracle uses training and
nonmember laws for the complete frozen family, so any benefit applies to this
known finite population; it is not held-out generalization. Keep the ideal
allocation method blind to those realized laws and label this extra information
available to the exact actual-bank comparator.

## Exact binary oracle with at most six candidates

Let `N=n_0+n_1`, `beta=E/R`, and `b=1-pi`. Choose an integer
`k in {1,...,E-1}`, setting the two region lengths to `(k,E-k)`. Minimize Bayes
accuracy, equivalently maximize overlap

    S(k) = min(pi p_0, b (k/R)^t)
         + min(pi p_1, b ((E-k)/R)^t).                    (7)

With rational ideal build floor `B_min`, feasibility is exactly

    k^n_0 (E-k)^n_1 >= ceil(B_min R^N).                  (8)

No floating logarithm or rounded probability is needed. We require positive
training counts, positive region lengths, integer `t>=1`, and `2<=E<=R`.
Endpoint membership priors are allowed and give constant objective cases.

**Feasible-interval lemma.** The feasible integers in (8) are empty or one
contiguous interval `[L,H]`.

Proof: on `(0,E)`, the log product is
`n_0 log k+n_1 log(E-k)`, with negative second derivative and its unique
continuous maximum at `E n_0/N`. It increases before and decreases after that
point. An integer maximum lies at its floor or ceiling (clipped to `[1,E-1]`).
Check these at most two points to decide emptiness. Binary search on either
side of an integer maximum finds the first and last feasible integers. Products
are exact integer powers, including threshold equality.

**Candidate lemma.** A maximizer of (7) over `[L,H]` occurs among at most six
integers: `L`, `H`, and the integers immediately on either side of each of the
two saturation transitions.

Proof: the only real transitions occur where

    b (k/R)^t = pi p_0,
    b ((E-k)/R)^t = pi p_1.

Between transitions, each term is either constant or a nonnegative multiple of
a convex power of an affine function (`t>=1`). Their sum is convex on that
interval. A convex function on a consecutive finite set is maximized at one of
its endpoints. Every such endpoint is either `L/H` or adjacent to a transition.
It is enough to binary-search the first integer with the first displayed
left side at least its right side, and the first integer with the second left
side at most its right side; test each result and its predecessor, discarding
points outside `[L,H]`. Equality is handled exactly by rational cross-products.
For a transition outside the interval, the search sentinel adds no extra point.

This proves exact optimal objective value, with `O(log E)` big-integer
comparisons for interval/transition searches and at most six objective
evaluations. It is not a constant-bit-complexity theorem: exponents and input
rational lengths control arithmetic costs. If every tied allocation is needed,
return full flat maximizing intervals or enumerate the feasible set; the six
points guarantee at least one optimum, not an exhaustive tie list. For example,
`t=1` or endpoint priors can make every feasible allocation optimal.

This is a standard special-case solution, not evidence for a new general
knapsack algorithm. For three or more labels a constructive exact baseline is
Pareto dynamic programming on `(used_count, integer_product, overlap)`, retaining
nondominated product/overlap pairs after every label. Higher product and higher
overlap dominate because every future extension multiplies the former by a
positive factor and adds to the latter. This gives an exact finite DP, but its
frontier can grow exponentially; no polynomial bound follows. It is unnecessary
for the frozen binary study.

## Continuous relaxation, rounding, and feasibility repair

For a baseline, relax positive support to `0<=x<=beta`, set region masses to
`(x,beta-x)`, and temporarily omit the product floor. The continuous objective is

    S_c(x) = min(pi p_0,b x^t)+min(pi p_1,b(beta-x)^t).

The same piecewise-convex argument makes it sufficient to inspect `0`, `beta`,
and any saturation points `(pi p_0/b)^(1/t)` and
`beta-(pi p_1/b)^(1/t)` that lie in `[0,beta]` (handle `b=0` separately). The
minimum accuracy from these points is a relaxation lower bound for the exact
integer constrained optimum. This mathematical bound uses the real roots;
a floating rendering of it is only a numerical approximation unless enclosed
with certified root bounds. For the frozen balanced scenario the bound is
`1/sqrt(2)`, with either reflected allocation.

Choose one real relaxed optimizer `x*` by a fixed tie convention. For binary
allocation, round `R x*` to a nearest integer with a fixed tie convention,
clamp to `[1,E-1]` for support, then project onto the exact feasible interval
`[L,H]`. Projection is simply another clamp and is the closest feasible integer
to `R x*`. Empty feasible sets stay infeasible. Record the original target,
rounded vector, repair displacement, and repaired exact `B` and objective.
The exact interval search is charged to this baseline. Rounding a relaxed
optimum is not by itself a feasibility or optimality guarantee.

For any two allocations on this continuous line,

    |S_c(x)-S_c(x')| <= 2 (1-pi) t |x-x'|,               (9)

since each cap is nonexpansive and powers on `[0,1]` are `t`-Lipschitz. This
bounds objective degradation by the recorded total rounding/repair displacement.
If the starting point were a *globally optimized constrained continuous*
solution and feasible integers exist, nearest feasible rounding is within
`1/R` in mass and loses at most `2(1-pi)t/R` in overlap. For the suggested
unconstrained baseline the projection can move much farther, so that small
rounding guarantee does not apply. No constrained continuous global solver is
needed for the bounded baseline.

The interval projection above describes the ideal product-feasible model only.
In the frozen native comparison, round the uniform, query-proportional, and
continuous nominal allocations according to the specified largest-remainder
rule and repair them onto the actual feasible set. Preserve both the unprojected
and repaired records; otherwise repair can make distinct baselines coincide
without revealing why.

## Analytic controls and countermodels

The frozen native experiment uses the specification's biased-output transform
and repeated-artifact dependence control. The following small analytic models
explain those checks and the inference boundary; they are not additional main
scenarios or an expansion of the frozen native experiment.

1. **Independent ideal table control.** A complete random raw-output table over
   `D union U`, freshly independently generated per candidate, gives an exact
   ideal construction model (subject to the PRNG experiment interpretation).
   Conditioning affects only training entries. Compare its ensemble diagonal
   means with `(k_y/R)^t`, while scoring each realized tuple separately. This
   control distinguishes finite-universe fluctuations and the Jensen gap from
   deviations particular to the concrete seeded hash.
2. **Shared-instance dependence control.** Repeat one successful artifact `t`
   times. Then `q_y` is its one-map empirical decoded mass, not that mass to
   power `t`. For a balanced two-label law at `pi=1/2`, shared outputs can have
   Bayes accuracy `1/2`, whereas independent uniform two-replica outputs have
   `3/4`. Repeated querying of one fixed map is this control, not a fresh map.
3. **Common-key bias/conditioning control.** Assign half of nonmember keys a
   deterministic output in class 0 and the other half a deterministic output
   in class 1, independent of seed; leave training-key randomness available for
   successful construction. Artifact seeds can be independently built and
   every empirical marginal can be balanced, yet same-key tuples are always
   diagonal. Equation (4) predicts this exactly. Separately the two-candidate
   `(0,0)/(1,1)` witness above isolates bias caused by construction conditioning.

These controls can be exact tiny tables; they need not trigger another large
benchmark family. All are total maps with nonempty representation classes.
The seed-independent key-stratum control deliberately violates the random-function
ideal and is a diagnostic countermodel, not a claim about a cryptographic hash.

## Measurements and independent verification

For each planned allocation and construction repetition, save the requested
seed schedule/domain, actual accepted seed, attempted candidates, training raw
hash evaluations, success/failure and cap, artifact and decoder storage bytes,
construction time, and query-evaluation cost. Save actual serialized sizes:
`-log2 B`, training cross entropy, and query cross entropy are surrogates, not
measured storage. Record the declared raw-hash implementation and all domain
separation inputs. Do not identify artifacts solely by requested initial seed;
the successful seed determines the evaluated function, as the fixed-geometry
study already demonstrates.

For each complete tuple, enumerate the same `U` and save the full decoded joint
count table (including zero-support rows), marginals, diagonal masses, and
Bayes accuracy from (2). Independently recompute it by summing (3). Compare
actual diagonals with both the product of realized marginals and the cardinality
prediction `(k_y/R)^t`; those are distinct diagnostics. Report per-tuple scores,
not only a pooled histogram, and distinguish finite-universe exactness from
uncertainty across construction repetitions.

The independent checker `research/reviews/allocation-theory-check.py` imports
no study implementation. Its executed exhaustive comparison covers **12,100
binary problems and 594,060 positive allocations**, widths 1 through 8, several
reject budgets, priors, positive count pairs, repetitions 1 through 3, empty
feasible sets, exact thresholds, endpoint priors, and a threshold `10^-30` above
an attainable product. All candidate optimum values match exhaustive search;
all feasible sets match the interval lemma. At most six candidates are used.

It independently verifies the finite one-key Jensen witness, the shared-output
counterexample, construction-conditioning bias, and capped no-replacement work
by enumerating all seed permutations for a four-seed bank. An additional **768
finite bank/allocation cases** verify the training interval-coverage count, exact
mixture diagonal formula, variance identity, and known-artifact/mixture risk
inequality with no mismatches, including a disconnected actual feasible set.
Its frozen-scenario surrogate oracle gives:

| Scenario | Feasible vectors | Exact minimizing region lengths | Ideal Bayes accuracy | Ideal one-trial B |
| --- | ---: | --- | ---: | ---: |
| Balanced reference | 221 | (75,181), (181,75) | 46343/65536 | 13575/65536 |
| Changed query prior | 221 | (222,34) | 20191/32768 | 1887/16384 |
| Changed training load | 108 | (128,128) | 3/4 | 1/16 |

These are predictions for the surrogate, not newly measured seeded-artifact
outcomes. A disagreement between actual artifact law and the product formula
invalidates that shortcut for the artifact, not the exact joint-law Bayes
formula. A failure of the concrete seed family to meet its ideal work prediction
invalidates that cost surrogate, not the correctness of a successfully built
range codec. A practical benefit and any novelty claim remain separate gates.
