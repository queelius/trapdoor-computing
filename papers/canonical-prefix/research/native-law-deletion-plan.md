# Native query-law deletion implementation plan

> For agentic workers: execute task by task with failing behavioral tests before
> retained implementation, then independent mathematical and code review.

**Goal:** Determine whether actual low-rank Ribbon laws admit a useful
deletion-uniform certificate, or preserve a bounded native mismatch.

**Architecture:** A standalone study under `experiments/native-law-deletion/`
uses the unchanged pinned C++ implementation through a small diagnostic helper.
Python computes exact finite laws and structural bounds. Existing framework,
manuscripts and native artifact sources remain unchanged.

**Tech stack:** C++23, CMake, Python exact fractions and structured binary/JSON
data; existing pytest/coverage environment and unchanged native bridge.

**Spec:** The user's native-law `/goal`, following `c61df92`, the
[deletion dossier](dossiers/deletion-design.md) and
[native audit](reviews/2026-10-13-deletion-native-mapping.md).
The user explicitly authorizes autonomous implementation, local commits and
parallel investigation; routine research decisions need no additional approval.

## Model and predeclared decision criteria

- Fixed decoder and logical RHS words before deletion; repeated words retain
  separate indices. Training keys are distinct nonempty byte strings.
- Common query universe: all 65,536 two-byte strings, uniformly weighted.
  Training keys use a longer tagged encoding, so no original member is queried.
  The same universe and distribution applies to every deletion of a given store.
- Raw span rank is at most three. Use an explicit complete prefix decoder on
  the leading output coordinates, retaining leaf identity. Report raw and decoded
  differences; a raw bound transfers by contraction.
- Record fixed artifacts separately. Deterministic key/seed configurations are
  fixtures; identical rebuilds are not independent samples or evidence of a
  construction-average guarantee.
- Compare raw certificates against the support-only ceiling `1-2^(-rank W)`,
  not merely against 1; compare transfer uncertainty against the smaller of 1
  and the sum of the two support ceilings. This refinement was made during
  proof review, before native results, to avoid calling the trivial rank cap
  a useful certificate. Predeclare a stricter target: transfer uncertainty at most
  `1/8` across all declared successful deletions. This is a research threshold,
  not an application-derived risk tolerance.
- Empty rebuilds and failures are recorded outside successful-artifact bounds;
  do not silently delete them from an unconditional guarantee.

## Exactly two construction families

1. **Short builds:** low row counts leaving one-row survivors. In particular,
   use two repeated rank-one RHS values with keys whose one-row rebuild pivots
   occupy opposite starts. This tests a genuine builder-emitted mismatch at
   unchanged logical span. Additional rank-two short controls may be included
   only to test the same mechanism. Exhaust deletion budgets up to two.
2. **Long layout contrast:** 64 rows, epsilon 2, hence 192 initial cells. Use
   the same balanced rank-three RHS sequence, with deterministic training keys
   spread over possible starts or concentrated in starts 0–31 under the first
   construction seed. Test every single-row deletion and rebuild. Intended
   concentration is asserted only for first-attempt builds and must be recomputed
   after deletion because row count and start modulus change. Use at most two
   requested-seed fixtures, chosen before inspecting query-loss results.

These questions distinguish boundary pivot effects, forced zero windows and
low-dimensional coefficient mixing. Do not add a third family or widen searches
unless the new measurement answers a specific unresolved discriminating question.

## Review focus

1. Requested RNG seed differs from successful query seed; recover and report
   the actual attempt index from the native RNG sequence.
2. Start and coefficients share a hash word. Fair independent tail coefficients
   are a comparison law, not a native assumption.
3. Every deletion changes the linear system and potentially geometry/seed;
   surviving physical cells are not obtained by deleting corresponding cells.
4. Conditional parity/TV statistics must use actual start weights, not uniform
   starts substituted without measurement. Zero-weight starts contribute zero.
5. Record exact finite-domain laws and their scope; no conclusion for all keys,
   adaptive queries or random builds follows from this universe alone.

## Task 1: native diagnostics with provenance

Files: `experiments/native-law-deletion/CMakeLists.txt`, `native_probe.cpp`,
`native.py`, `test_native_law_deletion.py`.

- [x] Implement a research-only helper using public native builder, seed, row
  count, serialization and lookup APIs. Copy only the literal deterministic
  start/coefficient calculation; call the upstream fingerprint function.
- [x] Add a typed Python adapter and strict binary parsing. Validate distinct
  nonempty keys, finite nonnegative epsilon, bounded attempt cap and artifact
  layout. Record success/failure, attempts, requested/successful seed and artifact.
- [x] Test diagnostic XOR against actual native lookup and the unchanged bridge,
  including nondefault seed/epsilon, malformed layout and empty/failed builds.
  Preserve meaningful failing tests before implementation.

## Task 2: exact law and certificate computations

Files: `experiments/native-law-deletion/laws.py`, relevant tests.

- [x] From physical words and per-start native output counts compute P, the
  actual-start-weighted fair-tail coset mixture Q, and Uniform(W).
- [x] Compute exact TV, local conditional discrepancy, weighted tail-rank bound,
  forced-zero-window mass and finite support/divisibility controls.
- [x] Implement the reviewed functional/parity refinement only after its exact
  definition is supplied by the theory investigation. Retain signed cancellation
  as well as absolute-value upper bounds; no floating rounding may lower a bound.
- [x] Test exact toy laws, zero rank, unequal/zero start weights, cancellation,
  full-tail rank and coefficient-biased cases with independent XOR enumeration.

## Task 3: discriminating experiments and raw evidence

Files: `experiments/native-law-deletion/run.py`, `README.md`, results/configuration
records and raw per-start counts or deterministic compressed equivalents.

- [x] Generate the two declared fixture families using bounded deterministic
  key selection. Preserve selection rules, initial keys/values and all deletions.
- [x] Exhaust the common query universe for each successful build. Compare
  native observations, local-window reference and global reference before/after.
- [x] Report worst deviations and certificate uncertainty over all declared
  deletions; separate ideal span loss from native law change, failed builds and
  the unsupported all-deleted case.
- [x] Retain artifact/source hashes, exact counts, theorem witnesses and negative
  findings. Include a small CLI regression and independently reproduce full data.

## Task 4: review and research integration

- [x] Complete fresh matched primary review and independent mathematical/code
  review. Resolve findings before freezing implementation and result hashes.
- [x] Run full unit/native integration suite, inspect coverage and independently
  reproduce consequential exact results.
- [x] Update the claim/source ledgers, focused dossier, progress and doctoral
  prospectus. Verify all preserved source hashes and original Git status.
- [x] Save local commits. Finish with a supported conditional result, matched
  known-work reduction or bounded mismatch, honest novelty scope and next goal.
