# Execution evidence

Owned implementation path: `research/experiments/native-law-deletion/`.
Read approved `research/native-law-deletion-plan.md`, progress, root guidance,
executing-plans and test-driven-development skills. Parent owns global ledgers,
review dispatch and commits; no commits or production changes by this worker.

- Initial behavioral tests failed because typed native adapter/law API absent.
- Native helper, typed adapter and exact law computations: 21 tests green.
- Fixture and quick CLI tests failed before runner, then 25 tests green.
- Support cap / mixed geometry fields failed before implementation.
- Zero-member artifact rejection failed (DID NOT RAISE), then strict parity
  with the unchanged framework bridge implemented in both languages.
- Key-selection exhaustion failed (empty max and absent explicit record),
  then unsuccessful selections retained with no successful-build claims.
- Decoder indicator-bound tests failed (missing fields), then exact structured
  Fourier leaf coefficients implemented.
- Local-coset consistency failed (DID NOT RAISE), then counts validated.
- Genuine distinct-key cap 1 failure / cap 5 attempt 2 success tested at seed 42,
  recovered seed 11788048577503494824 and all member lookups verified.
- 37 tests pass. Coverage run: laws 100%, native 99%, runner 90%; overall 98%
  including tests. The later integrated branch-coverage run is authoritative: its one missing
  adapter statement rejects invalid seed/attempt-cap arguments; remaining partial
  branches include malformed responses. The covered full CLI subsequently covers
  every runner statement. See the final validation for exact branch counts.

Ruling: retained one indexed repeat-rank-one short family with seeds 42,43 and
rank-three long layout pair; no optional rank-two family or wider query search.
The retry fixture tests an adapter failure path rather than adding scientific
construction evidence.

Ruling: dual tail-parity is recovered from exact per-start/output counts. This
retains the needed parity information without bulk 63-bit coefficient records;
full-output conditional TV and per-functional signed/absolute cancellations
remain exactly reproducible.

Ruling: source compiler metadata comes from CMake configured compiler JSON,
not shell `c++` assumption. All result fractions and upward sqrt bounds are
rational; no time metadata is retained.

Ruling: decoder bound is derived from Fourier indicator coefficients on actual
W, equivalent to affine-leaf annihilator calculation and robust to arbitrary
rank-three subspaces, rather than a hand-maintained prefix mapping table.

Full result and independent reproduction/review evidence is reported to parent
after freezing source hashes.

## Integrated import isolation correction

Parent integrated suite exposed four failures because native-law tests imported
`run` after another experiment had loaded observer-design/run.py under that
generic module name. Reproduced with observer-design+native-law tests while
preloading observer-design's `run`: 4 failed, 102 passed. A simple combined run
without preloading had passed 106 tests, showing why isolated validation missed
this collision.

Tests now load this runner using `importlib.util.spec_from_file_location` with
unique name `research_native_law_deletion_runner`. They neither delete nor
replace another study's module. The same preloaded combined suite passes106
tests and asserts that `sys.modules['run']` retains its original object. Only
test imports and this execution record changed; scientific source/results
remain frozen.
