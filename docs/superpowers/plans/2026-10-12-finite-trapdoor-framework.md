# Finite Trapdoor Framework Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox syntax for tracking.

**Goal:** Deliver an executable finite computation framework with truthful
representation, composition, correctness and observation contracts.

**Architecture:** One finite semantic graph drives reference evaluation and
backend construction. Codebooks and recovery stay trusted; public artifacts
expose typed byte ports. PHF and native ribbon adapters supply real executions;
exact finite ensembles test claims without assuming independent errors.

**Tech Stack:** Python 3.11+, standard-library core, pytest/Hypothesis/coverage,
optional phobic 0.4.x, CMake and C++23 for pinned lapidary.

**Spec:** `docs/superpowers/specs/2026-10-12-finite-trapdoor-framework-design.md`

## Global Constraints

- Python 3.11+; package lives only in `framework/`, import `trapdoor_framework`.
- Core uses only the standard library; optional PHF dependency `phobic>=0.4,<0.5`.
- Do not edit the nested Python repository, archived sources, or pinned artifact headers.
- Public artifacts contain no codebooks, latent function tables, or recovery secrets.
- Names label objects; UUID nominal identities establish type/space compatibility.
- Structured dataclasses/protocols/enums drive behavior; no regex parsing or backend-name dispatch tables.
- Statistical privacy is never inferred from totality, uniform marginals, or host type safety.
- New behavior requires meaningful tests written and run before implementation.
- Author metadata: Alexander Richard Towell <lex@metafunctor.com>.

## Review Focus

- Mutable caller data cannot invalidate a frozen object after construction (Task 1).
- Zero-argument nodes and multiple public outputs obey the same contracts (Tasks 1, 3).
- Representation expansion and exact enumeration reject excessive work before allocation (Tasks 1, 3).
- Masked output widths above SHA-256's digest size are preserved (Task 2).
- Public observations do not accidentally include private intermediate recovery (Task 3).

## Execution authorization

The user requested autonomous work while away, with review afterward. Proceed
through design and plan gates without further approval. Use sequential scoped
implementers and independent task reviews, then whole-branch review. Preserve
the work on `codex/finite-trapdoor-framework` in the managed worktree; no merge or
publication is required.

### Task 1: Finite semantics and representation contracts

**Files:** Create `framework/pyproject.toml`, `framework/.gitignore`,
`framework/src/trapdoor_framework/{__init__,semantics,representations,contracts,training}.py`,
and `framework/tests/test_{semantics,representations,training}.py`.

**Interfaces:** Produces `FiniteType(name, cardinality)`,
`FiniteFunction(name, inputs, output, table)` plus `from_callable`,
`InputRef`, `NodeRef`, `Node`, `Program`, `Space`, `Codebook`, `Port`, `PortForm`,
`Evidence`, `EvidenceKind`, `Artifact`, `TrustedRecovery`, `BuiltMap`, `Backend`.
Expose `training_rows(function, input_codebooks, output_codebook,
max_rows=100_000)` and `frame_inputs(tuple[bytes,...])`.
Runtime semantics and invariants are defined in the spec. Choose precise Python
method signatures consistent with its names; document those in the report for
downstream tasks. Immutable inputs are normalized to tuples, not retained lists.

- [x] Write meaningful failing tests for nominal identity, ordered multi-input
  function tables, constants, shared-node evaluation, invalid DAG references and
  type mismatches. For four-element x and parity then NOT, expect `(1,)` at x=0
  and `(0,)` at x=1. Check invalid indices including bool, negative and too large.
- [x] Add failing representation tests: duplicate words across classes fail;
  a 64-byte word retains 64 bytes; unknown same-width word returns `None`;
  caller mutation after construction cannot modify the codebook or program.
- [x] Add training/framing tests: `(b'a',b'bc')` and `(b'ab',b'c')` frame
  differently; all representatives produce rows; cap rejects before huge product
  allocation; mismatched nominal domains fail; constant yields one empty key tuple.
- [x] Run tests RED, implement the standard-library core, then run GREEN.
  Package optional extras `phf` and `dev`; dev includes pytest, hypothesis,
  pytest-cov, and build. Configure branch coverage but no numerical threshold.
- [x] Run the whole new suite; self-review; commit only Task 1 files.

Verification: `.venv/bin/python -m pytest tests -q` from `framework/`.
Expected: all Task 1 tests pass without phobic or native imports at core import.

### Task 2: Reference, PHF and native GF(2) backends

**Files:** Create `framework/src/trapdoor_framework/backends/`
(`__init__.py`, `reference.py`, `phf.py`, `ribbon.py`, `gf2.py`),
`framework/native/{CMakeLists.txt,ribbon_bridge.cpp}`,
`framework/tests/test_{reference,phf,gf2,ribbon}.py` and test helpers if needed.

**Interfaces:** Consumes all Task 1 contracts and training/frame utilities.
Produces `ReferenceBackend`, `PhfBackend(masked=False)` (caller chooses masking),
`RibbonBackend(executable: Path)`, each implementing `Backend.build`.
Each backend also accepts a positive construction row cap, default 100,000.
Ribbon supports four-byte output words and returns a TOKEN port. Produce a GF2
basis/rank utility and `idealized_output_law(stored_words, codebook,
max_words=65_536)` with exact `Fraction` masses and model-conditional evidence.
No registry or string-dispatch mechanism is needed. Read Task 1's report for
concrete signatures before implementation.

- [x] Write failing tests for exact member evaluation, deterministic full-width
  fallback, all input representations, constant functions and wrong input shapes.
- [x] Test real phobic roundtrips. Masked mode must require the returned trusted
  recovery and keep its secret outside the public artifact. Cover outputs of
  16, 32, 48 and 64 bytes, with fixed slot-array size and no empty output.
  Changing input tuple boundaries must change mask context. Verify every member.
- [x] Test GF2 rank and conditional laws on tiny enumerated examples: stored
  `[0,2]` with 2-bit words has span `{0,2}`; decoder masses sum to one, including
  any rejection mass; excessive span enumeration is rejected before allocation.
- [x] Implement a checked binary bridge for the actual pinned
  `ribbon_retrieval<32>` using length-delimited records. Add real native integration
  tests for build/apply, malformed/truncated/trailing requests, duplicate inputs,
  wrong output width and member correctness. No generated lookup substitute.
- [x] Run RED/GREEN cycles; build helper with
  `cmake -S native -B build/native && cmake --build build/native -j 4`.
  Optional integration tests may skip only when the dependency is unavailable;
  the final validation environment must supply both dependencies and run them.
- [x] Run the whole new suite with `TRAPDOOR_RIBBON_BRIDGE` set to the built
  helper, self-review and commit only Task 2 files.

Verification: `TRAPDOOR_RIBBON_BRIDGE=build/native/ribbon_bridge .venv/bin/python -m pytest tests -q`.
Expected: all tests pass, native/PHF integrations run rather than skip.

### Task 3: Execution plans, exact observations, demo and documentation

**Files:** Create `framework/src/trapdoor_framework/{execution,analysis,demo}.py`,
`framework/tests/test_{execution,analysis,demo}.py`, `framework/README.md`,
`framework/Makefile`; update package exports and add CLI entry point if useful.

**Interfaces:** Consumes Task 1 semantic graph and contracts plus Task 2 backends.
Produces `ExecutionMode`, `compile_program(program, input_codebooks,
node_codebooks, backends, mode)`, `ExecutionPlan.run(encoded_inputs)` returning
token outputs and public trace events. Produces exact analysis of a normalized
`Fraction` joint input law, with finite enumeration limits and per-input and
aggregate error. Finite-channel analysis returns exact prior/posterior Bayes
guessing probabilities and mutual information bits. Report the chosen exact
signatures and types for downstream users in README examples.

- [x] Write failing public/trusted composition tests: Reference/PHF TOKEN/Ribbon
  parity-then-NOT agree with semantic reference for every x and representation;
  masked PHF is rejected by PUBLIC_ONLY and succeeds under ALLOW_TRUSTED.
  Verify wrong-space/same-width ports rejected and forward refs cannot execute.
- [x] Test a shared graph input and repeated node with a correlated input law;
  exact enumeration preserves correlation and runs each node once. Test constants,
  multiple outputs and malformed backend response widths at runtime.
- [x] Add exact counterexample tests: downstream constant-zero function fails
  only at value zero in a 100-element domain (uniform error 1/100); predecessor
  always yields zero, so composite error is one. A uniform 8-symbol public
  identity channel has prior guessing 1/8, posterior guessing 1 and MI=3 bits.
  A constant observation has unchanged guessing probability and MI=0.
- [x] Test observer projection includes masked bytes before recovery but no
  private recovered token unless it enters a later public call. Reject negative,
  unnormalized or wrong-domain probability masses and excessive enumeration.
- [x] Implement core analysis and execution, run RED/GREEN cycles. Use actual
  graph propagation; do not substitute marginal error formulas or implicit
  independent draws for shared values. Exact probabilities remain Fractions.
- [x] Add `python -m trapdoor_framework.demo` producing structured JSON for the
  four-element/two-stage example, running installed backends and explicitly
  reporting availability. With both dependencies available it must exercise
  reference, token PHF, masked PHF with recovery, and actual ribbon. Report the
  public-only masking rejection and the idealized-law assumption.
- [x] README documents setup, runnable example, trust boundaries, exact-model
  limitations, backend capabilities and native pin/provenance. Add practical
  `make test`, `make native`, `make coverage`, `make demo` targets.
- [x] Run full suite with both optional integrations, branch coverage and demo;
  build wheel and smoke-test it from a directory outside source. Self-review and
  commit Task 3 files. Leave validation output available for controller review.

Verification: full pytest suite with coverage; native helper build; demo JSON;
`python -m build`; isolated wheel install/import and demo smoke test.
Expected: no failures or unexpected skips; quantitative limits reported without
privacy claims beyond the specified finite observation model.

## Final review and delivery

- [ ] Independently review the whole branch against this spec and review focus.
- [ ] Fix confirmed important findings with regression tests and rerun affected
  checks plus the full new suite. Verify existing baseline suites remain green.
- [ ] Write `framework/VALIDATION.md` with exact commands, counts, coverage gaps,
  limitations and substantive autonomous decisions. Record commit IDs in the
  final handoff. Keep the branch/worktree for the user's later review.
