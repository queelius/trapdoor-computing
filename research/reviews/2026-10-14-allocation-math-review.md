# Independent allocation mathematics review

Reviewer: independent research-review agent. Date: October 14, 2026.
Status: mathematical/specification pass complete; native result pass pending.

## Scope and decision

Reviewed the frozen `construction-aware-allocation-spec.md`, implementation plan,
`derivations/construction-aware-allocation.md`, and the first author's
`reviews/allocation-theory-check.py`. This review did not import that checker or
any experiment implementation. It owns only this report and the independent
checker/results alongside it.

**No blocking mathematical defect found.** The proposed outcome is supportable
as a finite construction study and specialization of established optimization
and Bayes-risk ingredients. This review does not establish historical novelty,
cryptographic confidentiality, a scalable native optimizer, or an empirical
advantage before the native result pass.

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

**Low severity, reporting ambiguity:** The initial derivation paragraph said
that “the optimizer” uses only the ideal surrogate, whereas its subsequent
native oracle necessarily inspects the frozen query population. Distinguish
“ideal optimizer” from “native exhaustive oracle” consistently. Root confirmed
that the theory author is making this correction.

**Low severity, baseline ambiguity:** “Continuous balanced-prior relaxation”
could be read as imposing uniform member-label prior even in skew-query cases.
Root clarified that balanced refers to membership prior `pi=1/2` and that the
relaxation uses each scenario's actual member-label prior `p`. State this in the
specification and output metadata. The continuous result must remain a
surrogate bound, with rounding and actual-bank repair disclosed.

**Native pass remains necessary:** At this review checkpoint the experiment
package/results were not yet present. This report therefore does not validate
native hash parity, pinned snapshots, serialized bytes, builder attempt
records, oracle multiplicities, all-allocation optimum claims, timings, or
baseline repairs. The result pass should inspect those consequential records,
verify selected exact means independently, and confirm that any `>=1/64`
improvement claim uses the declared exact mean and repaired uniform comparator.

## Claim limits to carry into the final dossier

The strongest currently justified statement is that the proposed probability
model and bounded optimization reductions are internally consistent and pass
independent finite checks. Any native advantage remains conditional on the
frozen bank/universe and calibrated decoded-tuple observer. A practical claim
must include the query-law preprocessing cost, cap failures, actual storage,
and the fact that the oracle uses the evaluation population. No mathematical
finding here requires manufacturing a positive novelty conclusion.
