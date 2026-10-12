# Finite-world Ensembles Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement task-by-task. Steps use checkbox syntax for tracking.

**Goal:** Analyze exact finite mixtures of possible keys/codebooks and make
key reuse observable in reproducible, narrowly stated experiments.

**Architecture:** Immutable weighted worlds reuse shared single-world
preparation/execution helpers. Their joint laws are mixed before channel metrics
are computed. Explicit public views carry declared metadata and public events.

**Tech Stack:** Python 3.11+, standard library; existing pytest/Hypothesis,
coverage, PHF and native ribbon integration environments.

**Spec:** `docs/superpowers/specs/2026-10-12-finite-world-ensembles-design.md`

## Global Constraints

- Python 3.11+; standard-library production code only; no new dependencies.
- Preserve the existing `analyze_program` signature and default results.
- Code and tests live in `framework/`; do not edit legacy libraries, papers, archives, or pinned native headers.
- All probability masses and guessing probabilities remain exact `Fraction` values; only mutual information uses floating point.
- World identities, trusted codebooks, latent inputs, and recovery secrets are never implicitly supplied to observers.
- Public metadata is explicit; results describe the declared finite experiment, not hidden-key cryptographic security.
- Construction/execution use objects and typed records, not string dispatch registries.
- Author metadata: Alexander Richard Towell <lex@metafunctor.com>.

## Review Focus

- An invalid later world or cumulative cap breach must execute no earlier worlds.
- Zero-world mass does not suppress validation or trigger callbacks/enumeration.
- Mixture metrics and per-input error require probability-weighted joint masses, not averages of conditional metrics.
- Default public views preserve nominal port metadata; custom projections explicitly choose their observation scope.
- Copying probability maps and world collections must prevent caller mutation from changing a declared experiment.

## Authorization and execution

Continue the user's approved autonomous workflow in the existing clean managed
worktree and branch. Use two sequential implementers, independent task reviews,
and a final whole-change review. Keep results local for later user review.

### Task 1: Weighted worlds and exact joint analysis

**Files:** Create `framework/src/trapdoor_framework/ensembles.py` and
`framework/tests/test_ensembles.py`; modify `analysis.py`, package `__init__.py`,
and existing `tests/test_analysis.py` only where a regression requires it.

**Interfaces:** Implement `AnalysisWorld`, `PublicView`, `EnsembleAnalysis`, and
`analyze_ensemble` with the exact signatures in the spec, exported at package
root. Reuse `Program`, `ExecutionPlan`, `Codebook`, `ExactAnalysis`, and
`ChannelAnalysis`; extract private shared analysis preparation/execution helpers.
Choose private names and report their responsibilities; do not create a second
enumeration loop. `per_world` is an ordered tuple with `None` for zero mass.

- [ ] Write tests before implementation. `test_hidden_bit_mixture_is_not_average_conditional_leakage`
  builds two reference identity worlds of probability `Fraction(1,2)`, with
  `x XOR k` input/output codebooks, uniform bit inputs, and ciphertext-only
  projection: assert 4 cases, error 0, prior=posterior=`1/2`, MI approximately 0,
  while both conditional channels have posterior 1 and MI approximately 1.
- [ ] `test_revealed_key_context_restores_information` uses the same worlds
  with key context included by the observer: posterior 1 and MI approximately 1.
  `test_single_world_matches_existing_analysis` compares joint outputs,
  per-input/aggregate errors, and channel laws under equivalent projections.
- [ ] Test unequal world weights `3/4,1/4`: hidden-bit posterior `3/4` and
  MI `1 - h2(1/4)`. Test dependent input/world laws whose constant observation
  leaves guessing unchanged. Test one incorrect world: probabilities `1/4,3/4`,
  conditional errors 1 and 0, aggregate error `1/4`, and hand-derived
  conditional errors `1/2` for input zero and `0` for input one: the incorrect
  world always receives zero, and the correct world receives zero/one with
  probabilities `1/3,2/3`.
- [ ] Test all malformed masses (non-Fraction, negative, totals !=1), wrong
  nominal books/spaces, wrong latent tuples (including invalid zero-mass rows),
  unhashable public context/projections, and world collection/law mutation.
- [ ] Prove preflight with counted real artifact calls and observer/secret
  callbacks: two valid 2-case worlds exceed `max_cases=3` before any execution;
  an invalid later world also executes none. A zero-probability world validates
  but never runs, never invokes callbacks, and yields `per_world[index] is None`.
  Test a large representation product rejected before expansion.
- [ ] Test public views contain no implicit world index, books, latent input,
  private outputs or recovery. Existing masked recovery is exercised with real
  PHF when installed. Default view includes nominal metadata; an explicit byte
  projection can coarsen it. Every positive world uses the same semantic graph.
  This is a common reference, not an internal-plan graph equality constraint;
  pin compatibility with an equivalent plan using a different internal graph.
- [ ] Run focused tests RED, implement shared machinery/ensemble logic, and run
  the full suite GREEN with `TRAPDOOR_RIBBON_BRIDGE=build/native/ribbon_bridge`.
  Self-review, record concrete signatures and exact commands/results, commit
  only owned files. Reports remain ignored workflow scratch.

Verification from `framework/`: `.venv/bin/python -m pytest tests/test_ensembles.py tests/test_analysis.py -q`,
then the full configured-native suite. Existing 188 cases remain green.

### Task 2: Key-reuse experiments and user-facing evidence

**Files:** Create `framework/src/trapdoor_framework/ensemble_demo.py` and
`framework/tests/test_ensemble_demo.py`; modify `framework/README.md` and
`framework/Makefile`. Parent owns `framework/VALIDATION.md` and final plan status.

**Interfaces:** Consume Task 1 public APIs. Produce `run_demo() -> dict` and
`main()` for `python -m trapdoor_framework.ensemble_demo`, plus `make ensemble-demo`.
No optional dependency is required by this new demo. Existing demo remains valid.

- [ ] Write failing tests for the four spec experiments with reference-backed
  graphs: `(worlds,cases,prior,posterior,MI)` exactly `(2,4,1/2,1/2,0)`,
  `(2,4,1/2,1,1)`, `(2,8,1/4,1/2,1)`, and `(4,16,1/4,1/4,0)`.
  Every error is zero. Verify the reused-key observed equality equals input
  equality from the exact channel, rather than merely emitting a prose claim.
- [ ] Check JSON includes all assumptions and observer scope: ciphertext input
  bytes plus explicit public context; no assertion of hidden artifact state or
  general cryptographic security. Assert exact rational values serialize
  without decimal loss. Use the real reference backend, no synthetic channel
  table presented as program execution. CLI stdout is valid JSON; stderr empty.
- [ ] Implement reusable structured example-building functions deriving key
  combinations with Cartesian products, not manually maintained lookup tables.
  Run RED/GREEN, preserve lazy imports and standard-library-only operation.
- [ ] Add README API example and explain mixture-before-metrics, world-dependent
  input laws, zero-world/cap behavior, metadata and observer responsibility,
  shared nominal spaces across alternatives, and remaining finite-model limits.
  Update existing README statements about fixed-only ensembles to remain accurate.
- [ ] Run full configured-native tests with split statement/branch coverage,
  both demos and make target. Build a fresh wheel; install outside source and
  smoke the new module demo without optional dependencies. Record final outputs
  and known gaps in the report. Self-review and commit only owned files.

Verification: full pytest/coverage, both module demos, `make ensemble-demo`,
`.venv/bin/python -m build`, clean external venv wheel installation/module run.

## Final acceptance

- [ ] Review the complete change since `198bb83`, including mathematics and
  interactions with the existing analyzer; resolve confirmed findings.
- [ ] Verify the complete configured-native suite, optional-native absence,
  installed-wheel demonstration, and code scope/provenance.
- [ ] Extend VALIDATION with results, limits, reviews, autonomous decisions;
  preserve the clean local branch/worktree for user review.
