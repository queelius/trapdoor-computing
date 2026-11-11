# Construction-aware allocation: independent code and specification review

Date: October 14, 2026. Initial reviewed range: `c5de2dc..3cad3f0`, using
`framework/build/research-allocation-20261014/review-package.diff` and its stat.
Production data inspected under
`research/experiments/construction-aware-allocation/results/`.
This review owns only this report; it changes no implementation or result file.

## Verdict

The core finite experiment implements the specified objective and construction
semantics. No consequential probability, stopping, pair-enumeration, or allocation
selection error was found. The three initial P2 reproducibility/accounting
findings were corrected in `0292b53` and are **closed** after scoped re-review.
Specification compliance and code quality are **accepted for the frozen study**;
the minor limitations below remain explicit. The fixes do not change allocation
or risk mathematics.

The review read the frozen specification, implementation plan (especially Task 2
and Review Focus), experiment progress, README, configuration, Python analysis
and runner, native adapter, preserved evaluator, tests, and selected generated
records. Independent mathematical review and full native raw/risk reproduction
are separate evidence; this review did not claim to rerun those large checks.

## Initial findings, now resolved

### C1 — P2: requested native output can disappear without an error

At the initial native source lines 206–211 and 235–244, `measured()` opens an
optional requested timing file but silently skips writing if opening fails.
The bank's matrix, pair, summary and work streams also lack open/write/close
checks (initial lines 89, 99–100, 147). C++ streams do not throw by default.
Consequently an unwritable output or storage failure can return exit zero.

Targeted reproduction used one valid binary build request and passed an existing
directory as its timing destination. The command returned **0**, emitted 539
bytes of valid scientific JSON, and had empty stderr. No timing file existed.
The documented public runner depends on the native return status and does not
otherwise establish that all requested timing records were saved.

Required resolution: fail on every requested output's open/write/flush/close
failure, with a nonzero native status. Add focused tests for invalid bank and
timing destinations and a write failure where practical. Default omitted timing
output may remain optional.

### C2 — P2: the saved timing ledger omits verification and other pipeline work

In the initial runner, `verify_bank()` is called at line 228 after the native-bank
timer stops and before analysis timing begins. It recomputes **150,016** Python
hash outputs across the four banks and repeats **435,829** training predicates.
Its sample counts are present in `validation`, but its runtime is absent from
all four timing sections. Python summary generation, serialization and other
untimed orchestration also prevent the sum of sections from being a complete
pipeline wall time.

Native training and query preprocessing hash work is combined in
`bank_raw_evaluations` and `bank_hash_primitive_calls`; it can be recovered from
the documented dimensions, but the specification asks for separate charging.
For the initial four-bank study, the combined ledger reports 4,197,376 raw
evaluations, 8,394,752 primitive hash calls, 98,455,552 oracle query predicates,
950,107 ordered pairs and 60,806,848 pair popcounts. These are genuine expensive
preprocessing operations, not artifact-build trials.

Required resolution: explicitly record independent verification timing/work,
split training/query preprocessing counts, and record complete pipeline elapsed
time. Explain section boundaries and shared execution. Method selection timings
are aggregate timings of the comparison pipeline, not isolated baseline runs.

### C3 — P2: copied configuration can describe a different experiment than executed

The initial runner reads and copies `config.json` but hardcodes width/range,
membership prior, replica count, bank/query dimensions, cap, feasibility floor
and useful-effect threshold. It takes streams' length as actual pair count
without checking it against the copied configuration. Changes to these declared
fields therefore need not affect execution or produce an error.

A targeted isolated test substituted a temporary configuration with `cap=7`
and `pairs=1`, retained the original 64-by-2-by-128 streams, and intercepted the
first native launch. The launch was reached and the incompatible configuration
had already been copied into output. No production files were changed.

Required resolution: validate the supported frozen configuration and stream
contract before any outcome, or derive execution from validated structured
inputs and cross-check native capabilities. Generalizing this bounded study is
unnecessary. Reject unsupported deviations rather than recording misleading
provenance; regression tests should cover frozen scalar fields, dimensions and
draw values.

## Specification compliance and consequential code paths

- **Failure and stopping:** `construct()` reevaluates each draw, increments
  attempts before testing, stops at the first fully correct candidate, and
  retains all 128 attempts on failure. No bank-query cache participates in the
  real builder. Verification is a separate full member pass. Summaries include
  failed builds in total and unconditional mean work; successful conditional
  means and complete-pair risks have explicit denominators.
- **Input semantics:** native pair lookup evaluates both replicas at the same
  key. Oracle bitsets use the same query coordinates. The ordered nested pair
  loops include equal seeds and retain pair-specific diagonals. Python sums the
  fixed-pair Bayes score before averaging; the pooled-law observer is separate.
- **Matched constraints:** native and repaired baselines use the actual bank
  floor and 32-byte successful pair storage. Repair minimizes distance over the
  actual feasible set, which need not be an interval, with lower-cut ties.
  Raw proposals and infeasibility are retained. Native selection minimizes exact
  rational mean accuracy with lexicographic ties. Transfer controls do not
  repair the unbiased choices in the biased mode.
- **Oracle costs and reuse:** raw matrix preprocessing is charged; query cut
  predicates and ordered-pair popcounts are counted. Identical banks and build
  batches are shared explicitly, including aliases and saved build counts.
  Shared-artifact controls reuse only the first artifact, report 16-byte cost
  and one lookup per key, and are not equal-cost main competitors. Their
  first-build cost attribution overlaps the main pair by design; do not sum both
  attributed construction totals as separately executed work.
- **Provenance and observer:** the snapshots have the declared hashes and the
  evaluator really is invoked. The facade and bounded builder are new research
  code. FNV/SplitMix is correctly identified as noncryptographic. Public metadata,
  build failure, raw output and query identity are excluded from the calibrated
  tuple observer. Neither preservation of the evaluator nor a risk reduction
  establishes confidentiality against a richer observer.
- **Ideal optimizer:** logarithmic searches locate the ideal product-feasible
  integer interval, then at most six crossing/endpoint candidates are evaluated.
  Actual native feasibility is not incorrectly treated as log-concave. The
  runner also executes exhaustive and repeated validation calculations; its
  reduced-method comparison counts are algorithmic per-pass quantities, not a
  claim that the whole selection pipeline performed only that many operations.

## Claim boundary: the strongest baseline matters

Recomputed from the saved exact fractions, the native oracle's accuracy reduction
relative to repaired uniform and to the best other matched method is:

| Mode | Scenario | Versus uniform | Versus best non-native method |
| --- | --- | ---: | ---: |
| unbiased | balanced | 0.039357739 | 0.000067509 |
| unbiased | skew-query | 0.134802113 | 0.000105929 |
| unbiased | reversed-training | 0.004714675 | 0 |
| biased | balanced | 0.010284519 | 0.010284519 |
| biased | skew-query | 0.068727300 | 0.000484255 |
| biased | reversed-training | 0 | 0 |

The predeclared uniform-relative threshold 1/64 is met in three of six cases.
No case meets that threshold relative to the strongest other matched method.
This supports a finite allocation effect and a useful limitation of the ideal
surrogate. It does not establish a practically superior native optimizer.

Every bank is fully prepared, including query-side oracle data, before the
runner selects any method. The baseline selection logic requires training-side
feasibility only, but a separate cheap baseline-only implementation was not
timed. Neither per-selection timing nor shared preparation can support such a
speed comparison. The same limitation applies to comparisons between native
and Python work.

## Minor limitations and follow-ups

1. The historical evaluator stores its seed in `size_t`. Exact 64-bit seed
   semantics require a platform with at least 64-bit `size_t`; the portable
   README should state this or the adapter should enforce it at compile time.
2. Public helper input validation is deliberately narrower than a reusable
   library: `likelihood_accuracy` does not validate dimensions/probabilities,
   and `bayes_accuracy` does not validate membership prior bounds. The frozen
   runner passes valid fixed inputs. Do not market these as general validated
   probability APIs without additional contracts.
3. Empty actual feasibility is handled in `choose_methods()` but not the full
   initial runner's uniform/native comparison and aliases. The frozen four
   banks have feasible cuts; extension to an all-infeasible study would need
   end-to-end handling. Zero-success individual cuts and cap failures are
   retained correctly in the current scope.
4. Native CLI integer parsing uses `stoul/stoull` followed by conversions, which
   accepts numeric prefixes and can narrow oversized values. Valid frozen
   requests are unaffected. A generalized public CLI should enforce full-token
   parsing and checked ranges.

## Fix verification

Reviewed the complete `0292b53` fix package in
`framework/build/research-allocation-20261014/review-fixes.diff`.

- **C1 closed:** checked native streams enable failure exceptions and explicitly
  close before returning; scientific stdout is flushed and checked. Tests cover
  invalid destinations for every bank file and the timing file, plus buffered
  write failure using Linux `/dev/full`. The optional omitted timing path stays
  optional. No successful normal-path semantics changed.
- **C2 closed:** native bank work now splits training/query evaluations and hash
  calls; independent Python verification has its own hash-call and timing
  records. A pipeline timer surrounds validation through scientific result
  serialization. The README explicitly excludes writing the timing file itself,
  describes shared preparation, and disclaims standalone baseline timing.
  This reviewer inspected `results-reviewed/`: all four verification timing
  entries exist, split hash totals reconcile, and verification primitive counts
  equal twice the independently checked raw outputs.
- **C3 closed:** the runner checks canonical structured config/stream hashes
  before creating output or launching native work. This reviewer independently
  recomputed both hashes from commit `41498cc`; both match the guard constants.
  Every semantic input deviation is rejected while whitespace changes remain
  harmless. This is appropriate for an intentionally frozen, nongeneralized
  experiment.

Direct reviewer verification: four targeted existing semantic tests passed
(same-key likelihood, builder success/failure, feasible projection, logarithmic
interval), then three final focused regression tests passed (unwritable sinks,
frozen inputs, buffered write failure). The implementer separately reports all
22 focused tests passing, including complete deterministic study executions;
parent owns the integrated coverage run. The reviewer did not duplicate the
large independent raw/risk reproduction. No new consequential defect was found
in the scoped fixes.

## Final synthesis review

Reviewed the updated allocation dossier, doctoral prospectus, contribution
ledger, six new `program.json` claims, the `finite-acceptance-design`
reclassification and its retained classification history, and `next-goal.md`
against implementation `0292b53` and evidence checkpoint `780ab34`.
Parent-reported final validation is 474 integrated passing tests, a covered CLI
reproduction matching 66 scientific files with explicit timing/toolchain-hash
exclusions, and fresh independent native reproduction. This pass did not rerun
code tests or broaden earlier completed reviews.

**Final synthesis verdict: accepted; no consequential unsupported comparative,
novelty, observer, cost, reclassification or completion claim found.**

The dossier and prospectus clearly distinguish the three threshold successes
against repaired uniform from zero threshold successes against the strongest
other baseline, while retaining smaller positive gains. They state the new
builder/old evaluator boundary, actual finite-bank feasibility, calibrated
fixed-artifact tuple observer, known finite population, failure accounting,
noncryptographic hash and lack of held-out or richer-observer conclusions.
The cost discussion includes query-side preparation and independent verification
and does not present aggregate pipeline timings as standalone baseline timings.

The prior-art reclassification is restricted to the generic ideal optimization
core; it preserves the earlier broad candidate in structured history and does
not claim that every native construction-specific variant is settled. The six
new records retain hypotheses and evidence rather than turning this finite
finding into a foundational or practical-efficiency contribution. Completion
applies to the bounded study, not a completed dissertation or established
historical novelty. The next compiler-contract goal is explicitly proposed and
inactive, with matched information and legality constraints required of its
baseline.

The minor wording refinement is **resolved**: the dossier now labels its 1/B
predictions as “exact unbounded expected iid bank trials per artifact,”
distinguishing them immediately from the implemented 128-trial cap. Truncated
and success-conditioned expectations remain separately identified. No finding
from this final synthesis pass remains open.
