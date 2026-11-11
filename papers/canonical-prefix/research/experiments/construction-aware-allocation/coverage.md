# Verification and coverage evidence

Final experiment-focused verification on the reviewed sources:

- Release CMake build with GCC 13.3.0: passed.
- Focused pytest: 22 passed (9.63 seconds without tracing).
- Branch-coverage pytest: 22 passed (27.83 seconds with tracing).
- Native gcov build (`--coverage -O0`) focused native tests: 8 passed.
- Deterministic integration executes two complete studies and compares all
  scientific bytes; the second run also exercises the CLI under Python tracing.
- Initial versus reviewed production comparison: all 1,530 allocation records,
  four raw/pair channels and all 20 measured batches unchanged. Only additive
  accounting and source/executable provenance differ.

`python-coverage.json` preserves covered/missing lines and branches. Analysis
math has 100% coverage; runner has 98%; CLI has 91% including its main guard.
Overall is 99% including tests. Remaining production gaps are big-endian host
byte swapping and skip branches for empty feasibility in frozen main scenarios.
Empty feasibility itself is covered analytically; unsupported inputs fail before
main execution. The CLI's import-only main-guard exit is not exercised.

`native-coverage.json` preserves gcov details for owned source/snapshots. The
adapter/builder/oracle has 232/235 executable lines covered (98.72%). Both pinned
headers have all 14 executable lines covered. Untaken native lines are a compiler
closing-brace/unwind path, the impossible verification-failure throw for this pure
evaluator, and the generic usage-error branch. Gcov reports 363/598 branches
once taken; this includes compiler exception and library/unwind paths and is not
an estimate of semantic decision coverage.

Meaningful regressions cover exact member verification, correct capped failures,
repeated-candidate work, zero-success bank, unsupported/invalid ranges and inputs,
rejection queries, shared-key joint inference, likelihood/diagonal agreement,
exact threshold/plateau feasibility, candidate/exhaustive agreement, native/Python
hash and artifact agreement, positive/tie rounding and repairs, frozen config/
stream deviations, stream-open errors, buffered /dev/full write/close failures,
complete work accounting, all-allocation saved-pair cross-checks, and deterministic
full integration. Parent owns integrated repository tests and independent review.

Coverage runs set `COVERAGE_FILE` within this experiment, and native generated
coverage/build data remain under ignored `build/`. Timing is observational and
excluded from scientific byte comparison.
