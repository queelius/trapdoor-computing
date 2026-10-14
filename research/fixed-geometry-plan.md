# Fixed-geometry certificate implementation plan

> For agentic workers: use executing-plans and test-driven-development for
> retained code. Parent integrates independent mathematical/code reviews.

**Goal:** Decide whether fixed native query geometry supports reusable,
useful decoder-aware single-deletion certificates at a measured cost advantage.

**Architecture:** A standalone study consumes the four frozen long fixture
configurations from `native-law-deletion`. Genuine native builds supply physical
words. A query-mapper coefficient bank supplies parity statistics independently
of artifact outputs. Certificates are committed in the run before exact native
oracles are consulted. Scientific results and nondeterministic timing records
are separate. Existing study code, results and production sources stay intact.

**Tech stack:** C++23/CMake pinned Ribbon public API, Python 3.10+ exact fractions,
integer bitsets, existing pytest/coverage environment; no new dependency needed.

**Spec:** The user's fixed-geometry `/goal` and the next-goal section of
[native-law dossier](dossiers/native-law-deletion.md). The user explicitly
authorizes autonomous research, parallel reviews and local commits. This plan
records routine design choices within that scope without a new approval gate.

## Frozen model and comparisons

- Baseline `0f02543`. Exactly four long fixtures: diffuse/concentrated, requested
  seeds 42/43, original 64 indexed rows and their fixed rank-three values.
- Common law: all 65,536 two-byte nonmember queries. Fixed MSB comb leaves
  `0,10,110,111`, distinct identities. Every single indexed deletion is retained.
- Baseline builds: epsilon 2 gives 192 original cells and 189 surviving cells.
  Fixed control requests 192 cells using a documented epsilon inside the native
  floor interval, e.g. `(192-n+0.5)/n`; assert emitted size. At n=64 this still
  requests the same native size. Do not modify serialized states to force it.
- Record requested/returned seeds, attempts, failures and member correctness.
  Shared mapper means equal actual seed, physical size, pinned row formula and
  query law. Group changed mappers separately; no cross-mapper cancellation.
- Rebuild original once and compare both regimes to that same baseline. There
  are 4*(1+64+64)=516 requested states if every baseline succeeds.
- The structural target stays 1/8 for decoded TV prediction error simultaneously
  over each fixture/regime's successful single deletions. Record actual target
  violations separately from certificate failure or build failure.
- Do not add families, tune fixtures/thresholds or call cached exact Fourier
  reconstruction a novel theorem. Prior default laws are already known;
  fixed-control output counts are excluded from certificate construction.

## Exactly two certificate approaches

**A: reused per-artifact certificate.** From the previous proof compute g/R/B,
the raw Fourier envelope and exact-geometry-plus-residual bound using
`J_s(h)=N^-1 sum_{q:S(q)=s}(-1)^(h dot C_tail(q))`. Include the existing decoder
indicator bound and before/after triangle transfer. No output-count input.

**B: coupled decoder difference.** Expand each local leaf indicator in tail
characters. Solve its affine binary prefix constraints, including inconsistent
and duplicate constraints. A rank-k consistent system gives coefficients
`c(h)=2^-k*(-1)^(lambda dot b)` on its constraint-row span. Collect equal masks
and subtract before/after coefficients within a shared mapper before taking
absolute values. Bound the difference from the ideal decoded signed measure:

`G_v=sum_s delta_c(s,v,0)*p_s -(U_E(v)-U_0(v))`;
`prediction_error <= min(1, .5*sum_v(|G_v|+sum_{s,h!=0}|delta_c|*|J_s(h)|))`.

Take the minimum with A. Optional subset-of-leaves aggregation is a refinement
within B: aggregate coefficients first for each of seven nontrivial leaf subsets
up to complements and maximize the corresponding event-error bounds. Exact
signed evaluation of these same coefficients is a baseline, not a third method.
Zero queries at a start contribute zero. A changed mapper must be tagged as a
different coordinate group, or explicitly fall back to A without cancellation.

## Task 1: isolated native and coefficient interfaces

Files owned by implementer: new `experiments/fixed-geometry/` only.

- [x] Write failing tests for fixed-192 emitted geometry, correct actual-seed
  feature mapping, query disjointness, invalid geometry/seed inputs and genuine
  native/member correctness. Use unique module names to avoid prior `run` collision.
- [x] Implement genuine build reuse and a strictly parsed research-only native
  feature helper if needed. Use the public pinned builder/lookup; old helper and
  all production files remain unchanged.
- [x] Create a typed mapper identity and coefficient bank. Precompute per-start
  bitplanes once, evaluate required mask parities by XOR/popcount, and cache J
  with keys covering mapper, query law, start and mask. Report work and memory.
- [x] Test cached/uncached parity equality against direct coefficient enumeration,
  zero-weight starts and prevention of cache reuse after mapper/query-law changes.

## Task 2: certificates and exact Fourier baseline

- [x] Write failing independent toy-law tests for A and B, duplicate/inconsistent
  affine constraints, rank-zero laws, arbitrary uint32 bases and unchanged stores.
- [x] Implement A and B without accepting output counts. Keep exact fractions and
  safe upward square-root rounding. Expose provenance and work counters.
- [x] Compare bounds with independent raw-XOR enumeration; test changed-mapper
  fallback and the difference between certificate slack and actual violations.
- [x] Implement standard exact Fourier evaluation with the same bank/cache
  privileges, and a direct native output oracle called only after certificates.

## Task 3: frozen controls and honest benchmarks

- [x] Import frozen configuration fields only, retaining original result digest.
  Run all 516 requested states, record artifacts/configuration and all outcomes.
- [x] Before any artifact output-count oracle, save certificates from its words
  and coefficient bank. Then verify native outputs and exact Fourier equality
  on every declared query, using the unchanged bridge as an independent control.
- [x] Compare P,Q,U, raw/decoded laws, transfer bounds, mask reuse and fixed/default
  changes. Record difference-word rank under fixed mapper as a tested structural
  diagnostic; prove its scope separately before elevating it to a claim.
- [x] Separate deterministic results from timing. Benchmark cold preprocessing,
  certificate-only evaluation, direct native enumeration and shared-bank exact
  Fourier with equal cache opportunities. Record amortization and peak memory;
  include negative speed results and distinguish language/IPC overhead.
- [x] Use bounded repeated timing trials only; no scientific fixture expansion.
  Provide quick CLI integration controls with explicitly different scope.

## Task 4: review, validation and research records

- [x] Fresh matched primary review and independent mathematical review.
- [x] Independent code review, full unit/integration suite, coverage inspection,
  independent native/result reproduction and benchmark sanity checks.
- [x] Update claim/source records, focused dossier, negative findings, progress
  and doctoral prospectus. Preserve previous results and all corpus hashes.
- [x] Save local commits. Conclude with a conditional guarantee/algorithm,
  known-work reduction, actual counterexample or bounded inconclusive outcome.
  Certificate >1/8 alone cannot refute every useful guarantee.
