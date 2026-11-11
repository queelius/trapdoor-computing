# Independent allocation mathematics review

Reviewer: independent research-review agent. Date: October 14, 2026.
Status: mathematical/specification and bounded native-result passes complete.

## Scope and decision

Reviewed the frozen `construction-aware-allocation-spec.md`, implementation plan,
`derivations/construction-aware-allocation.md`, and the first author's
`reviews/allocation-theory-check.py`. This review did not import that checker or
any experiment implementation. It owns only this report and the independent
checker/results alongside it.

**No blocking mathematical defect found.** The proposed outcome is supportable
as a finite construction study and specialization of established optimization
and Bayes-risk ingredients. This review does not establish historical novelty,
cryptographic confidentiality, a scalable native optimizer, or a practical efficiency advantage.

## Accepted claims and their precise scope

1. **Ideal binary optimizer.** For positive training counts, positive integer
   region lengths, and integer `t>=1`, ideal product feasibility is a contiguous
   interval. The two saturation transitions partition the objective into convex
   pieces; a piece's integer maximum occurs at an endpoint. The stated interval
   endpoints and crossing-adjacent integers therefore contain an optimum and
   number at most six. This guarantees the optimal value and at least one
   minimizer, not the full tie set. Exact rational comparisons are necessary at
   floor/saturation equality. Arithmetic complexity is not constant merely
   because the number of objective evaluations is bounded.
2. **Actual bank feasibility.** Every seed contributes exactly its training-
   correctness interval. With `E<R`, any label-1 training raw value at least
   `E` makes that seed's interval empty. Counting interval coverage is correct;
   imposing a coverage floor need not produce an interval. Nearest actual-set
   repair cannot be replaced by clamping to the ideal interval.
3. **Stopping and failure.** The geometric/capped work and success-conditioned
   stopping means are correct for iid uniform with-replacement index draws.
   Conditional on success before the cap, accepted seeds are uniform on the
   successful bank subset. Independent build streams remain independent after
   conditioning on their individual successes. Hence cap size changes
   availability and work but not the conditional pair law. Deterministic saved
   PRNG streams reproduce an experiment; they do not prove independence.
4. **Same query key.** Independent artifact selection yields the exact ensemble
   law `mean_x eta_x(y)^2`, not the square of the aggregate marginal. Their gap
   is the across-query variance. Enumerating a pair on the common universe is
   the correct fixed-pair law; multiplying empirical marginal histograms is
   not an equivalent procedure.
5. **Bayes objective.** The complete likelihood-table sum and diagonal-overlap
   formula agree, including rejection outputs. Mean Bayes accuracy calibrated
   separately per pair is at least Bayes accuracy of the averaged law. They
   describe different observations and cannot be interchanged during allocation
   optimization. All ordered successful pairs, including self-pairs, belong in
   the with-replacement expectation; unordered evaluation must apply weights
   one to self-pairs and two to other pairs.
6. **Bounded interpretation.** The exact native mean is a population quantity for
   the frozen seed bank and nonmember universe. The 64 empirical pairs check
   execution and illustrate sampling; they are neither required to estimate
   that already-enumerated mean nor a replacement for it. Oracle knowledge of
   this same universe is not held-out performance. Failed or partial builds
   have no successful channel and must retain their work records separately.

For `B_bank>=1/16`, exact complete-pair availability is at least
`[1-(15/16)^128]^2 = 0.9994832300443723...`; this does not guarantee zero failures
in any fixed 64-pair schedule. It also does not justify discarding failures.

## Independent executed checks

Command from the research worktree root:

```text
python3 research/reviews/allocation-independent-check.py
```

Results are saved in `allocation-independent-check-results.json`.

- Exhaustively enumerated every capped draw stream in **56** bank-size,
  successful-count and cap models (bank sizes 1 through 4, caps 1 through 4),
  including zero/all-success banks. Checked success probability, total mean
  work, conditional successful work and uniform accepted-seed counts.
- Exhaustively checked **19,683** tiny-bank/allocation cases using all two-seed
  banks of raw functions on two training and two query keys at raw range 3.
  Included complete ranges and a rejection region. **6,561** cases had successful
  seeds. Verified interval-coverage counts, exact common-key diagonals, variance
  identity, and likelihood versus overlap Bayes formulas at three prior pairs.
  Found **660** strict known-pair versus pooled-risk inequalities; no inequality
  failures.
- Independently checked the geometric candidate characterization against full
  allocation enumeration in **31,680** nonempty ideal problems (range sizes 2
  through 13; differing region budgets/counts; exact attainable and unattainable
  thresholds; zero and one priors; repetition counts 1, 2 and 5). No discrepancy;
  every candidate set had at most six points. This uses cap-status runs rather
  than importing the first author's binary-search implementation. It validates
  the candidate theorem, not that implementation's runtime.
- Reproduced the one-query witness: mean known-pair accuracy `7/8` versus pooled
  accuracy `3/4`. A deterministic two-successful-seed witness yields `7/8` when
  self-pairs are retained but `1` when only distinct seed pairs are counted.
  Thus accidentally excluding repeated accepted seeds can alter the objective,
  even when every construction is correct.

All checks passed. These small exact controls are adversarial mathematics
checks, not extra empirical scenarios or an enlargement of the frozen study.

## Findings and correction requests

**Low severity, reporting ambiguity — resolved:** The initial derivation paragraph said
that “the optimizer” uses only the ideal surrogate, whereas its subsequent
native oracle necessarily inspects the frozen query population. Distinguish
“ideal optimizer” from “native exhaustive oracle” consistently. The final derivation now explicitly distinguishes the two methods and their
information requirements; verified resolved in the native-result pass.

**Low severity, baseline ambiguity — resolved:** “Continuous balanced-prior relaxation”
could be read as imposing uniform member-label prior even in skew-query cases.
Root clarified that balanced refers to membership prior `pi=1/2` and that the
relaxation uses each scenario's actual member-label prior `p`. State this in the
specification and output metadata. The final specification explicitly states
`pi=1/2` with the scenario member-label prior retained; verified resolved. The
continuous result must remain a
surrogate bound, with rounding and actual-bank repair disclosed.

**Native pass complete:** The independently reproduced experiment and both initial
and reviewed native results are now present. The bounded result checks below
close the outcome-review dependency. This review relies on the separate full
native reproduction for source/hash parity and all-allocation reconstruction;
it independently recomputes selected channels and audits the consequential
claims without repeating that full workload.

## Claim limits to carry into the final dossier

The probability model, bounded optimization reductions and native finite
outcomes are supported by independent checks. Any native advantage remains
conditional on the
frozen bank/universe and calibrated decoded-tuple observer. A practical claim
must include the query-law preprocessing cost, cap failures, actual storage,
and the fact that the oracle uses the evaluation population. No mathematical
finding here requires manufacturing a positive novelty conclusion.


## Bounded native-result pass

Read `dossiers/construction-aware-allocation.md`, the full independent native
reproduction report, both result directories' study records, scenario allocation
records, raw matrices, and measured build records. Extended the independent
checker with an optional result-directory argument; no experiment or other
checker implementation is imported. Executed successfully against both:

```text
python3 research/reviews/allocation-independent-check.py research/experiments/construction-aware-allocation/results
python3 research/reviews/allocation-independent-check.py research/experiments/construction-aware-allocation/results-reviewed
```

The two checks returned identical scientific summaries with no discrepancies:

- Recomputed the full four-cell joint law and likelihood-table Bayes accuracy
  for **5,573 ordered pairs** across the six selected native optima, starting
  directly from the native raw matrices. Re-derived successful seed sets from
  training cells. All six exact mean fixed-pair scores and pooled scores match.
  This is an independent arithmetic check conditional on the supplied raw
  matrices; the separate full reproduction independently establishes those
  matrices' hash provenance and values.
- Checked all 1,530 saved allocation rows for the known-pair/pooled inequality
  where successful channels exist, and recovered each native minimum with its
  lexicographic tie-break from the actual feasible rows. This scalar scan is
  not a fresh reconstruction of all pair laws.
- Verified all **30** main selections against nearest actual-feasible-set
  projection and their recorded displacement, build floor and 32-byte pair
  format. Four baseline proposals in biased/reversed-training repair to 82;
  native-exact directly selects feasible 82 with zero repair displacement.
- Counted **2,560** unique measured builds, **42,568** attempted candidates and
  **41** failures. Every failed build retains 128 attempts and a null main
  pair law. Failures are 20 at biased `(n0,n1)=(1,3), k=128`, 20 at the same
  counts with `k=140`, and one at feasible `k=82`. The first two are unrepaired
  transfer controls outside the main feasibility budget.

| Mode / scenario | Native cut | Exact mean fixed-pair accuracy | Gap above pooled accuracy | Exact expected unbounded trials |
| --- | ---: | --- | --- | --- |
| Unmodified / balanced | 182 | 2314067/3276800 | 2173/3276800 | 32/5 |
| Unmodified / skew query | 223 | 76099/123904 | 233/1982464 | 128/11 |
| Unmodified / reversed training | 140 | 96785/131072 | 207/32768 | 16 |
| Biased / balanced | 121 | 13894677/19668992 | 5669/9834496 | 256/49 |
| Biased / skew query | 190 | 2898337/4718592 | 3/32768 | 32/3 |
| Biased / reversed training | 82 | 1578169/2097152 | 0 | 16 |

**Outcome decision:** Exactly three of six comparisons meet the frozen `1/64`
improvement threshold over repaired uniform. Exactly zero meet it over the best
other matched baseline. These are exact finite-population comparisons, not
claims based on noisy averages of 64 pairs. There is no need for sampling error
bars around the enumerated population means. The measured means are different
quantities, and the dossier correctly keeps their work and risk interpretation
separate.

The known-versus-pooled distinction is numerically consequential even at an
optimum: unmodified/reversed-training differs by `207/32768`, about 0.006317.
A nonzero gap need not occur everywhere; the biased/reversed-training optimum
has zero gap. Neither equality in a particular case nor small marginal bias
permits substituting the pooled objective generally.

**Low severity, outcome wording — resolved:** The initial dossier said all five
biased/reversed-training proposals “repair” to one cut. More precisely four
baseline proposals repair, while the native oracle directly chooses that cut.
Requested wording: “all five methods select the same cut after baseline repair.”

**Medium severity, overly categorical absence-of-advantage claim — resolved:** The dossier's
initial conclusion said it does not establish “a native optimizer advantage over
the strongest matched simple baseline.” Positive exact advantages do exist in
four cases; the largest is about 0.010284519, below the chosen 1/64 threshold.
The supported statement is **no advantage meeting the predeclared effect
threshold over the strongest other matched baseline, and no demonstrated
practical efficiency advantage**. The broad negative sentence must not erase
those smaller exact gains. This is a reporting correction, not a failed
experiment or a change to its frozen decision criterion. Both wording requests
were communicated to the root author before finalization.

The query-law preprocessing charge, 256 public seeds, noncryptographic hash,
known query population, very small training sets and decoded-tuple observer are
all explicit in the dossier. Baselines' information eligibility is established,
but an independently timed standalone baseline pipeline was not run. Therefore
no timing speedup, scaling claim or practical optimizer superiority follows.
The finite tradeoff and reduction-to-known-work conclusion is supported; the
study need not be enlarged to manufacture a novelty claim.


## Final synthesis review and closure

Reviewed the updated construction-aware allocation dossier, allocation-related
passages of `doctoral-prospectus.md`, the six new claims in `program.json`, and
the `finite-acceptance-design` reclassification. No computation was repeated in
this final editorial pass.

Both native-pass wording findings are **closed**. The dossier now distinguishes
the four repaired baseline proposals from the already-feasible native choice,
and explicitly acknowledges smaller positive native gains while limiting the
negative conclusion to the `1/64` threshold and absent demonstrated practical
efficiency advantage.

The six new claim records accurately preserve the mathematical boundaries:
ideal six-candidate optimization versus actual feasibility; capped
with-replacement work and successful-pair conditioning; common-key and pooled
law obstructions; the three-of-six primary effect result; the zero-of-six
additional competitive threshold result; and the unrepaired transfer-budget
counterexample. Their assumptions prevent extending these findings to a
cryptographic, adaptive-observer or held-out-population guarantee. The
`finite-acceptance-design` reclassification applies to the generic ideal
optimization core and explicitly leaves broader native variants unresolved;
it does not turn a local lack of threshold improvement into a general
impossibility theorem.

The prospectus carries the same bounded result and treats contract-sensitive
compilation as a next research question, not an established capability. The
complete claim package is mathematically consistent with the audited outputs.
No unresolved consequential mathematical or scope finding remains. The
reported 474-test integrated validation, fresh native reproduction and parent
66-file scientific rerun are separate validation evidence supplied by their
owners; this final pass does not claim to have rerun those checks.
