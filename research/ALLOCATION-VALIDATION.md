# Construction-aware allocation validation

Date: October 14, 2026. Baseline `c5de2dc`; predeclaration `22ff160`; frozen
inputs `41498cc`; reviewed implementation `0292b53`; native evidence `780ab34`.
The [structured record](allocation-validation.json) records counts, commands,
coverage, provenance and preservation. This is internal independent agent review,
not external peer review or novelty certification.

## Result and reproduction

The frozen study has six scenario/mode cases, 1,530 allocation scores, four
shared native banks and 20 measured build batches. Independent reproduction
matches all 4,197,376 raw bank words, 950,107 stored ordered-pair diagonals,
30 method selections, 15 transfers, 2,560 builds, 2,519 emitted artifacts and
1,241 complete pair laws. All 41 failures and 42,568 candidate attempts remain
visible. The finite-risk comparison meets 1/64 against repaired uniform in
three cases and against the best other baseline in zero cases.

The author derivation checker covers 12,100 ideal problems, 594,060 allocations
and 768 finite-bank cases. A separate mathematical checker covers 56 capped
sampling models, 19,683 finite-bank cases and 31,680 nonempty ideal optimization
problems. Both have zero discrepancies, including empty feasibility, reject
regions, exact threshold ties, conditioning and fixed/pooled observer witnesses.
Parent reruns reproduce their saved structured outputs exactly. A further
[direct native math check](reviews/allocation-native-math-checks.json) recomputes
5,573 selected pair laws and all failure/selection summaries.

A fresh full native execution under Python coverage matches **66 scientific
files** in `results-reviewed/`, with no differences or extras. The 21 observational
timing files and the executable-hash field are excluded as declared; all source
hashes are checked. The [comparison](allocation-parent-reproduction.json) lists
every scientific file and checksum. The separately written
[native checker](reviews/allocation-native-reproduction.json) also recomputes
all scoped data before comparison. It does not execute the C++ binary or
independently repeat wall-time measurements.

Initial `results/` are preserved. The reviewed rerun changes accounting and
provenance metadata; all 60 unchanged scientific files and every previous
scientific field agree. Its [comparison](experiments/construction-aware-allocation/production-comparison.json)
retains the exact differences rather than overwriting the initial run.

## Tests and coverage

The integrated framework and nine-study suite passes **474 tests in 240.17 s**.
The new study separately passes 22 focused tests and eight native coverage tests.
Meaningful new checks exercise actual capped construction, repeated draws,
member correctness, same-key joint inference, zero-success cuts, positive
rounding, native feasibility repair, exact candidate/exhaustive agreement,
serializer/hash agreement and two complete deterministic executions. Review
regressions reject changed frozen inputs and detect native output-open/write/
close failures, including buffered `/dev/full` failure.

| Scope | Executable lines | Line coverage | Combined line/branch coverage |
| --- | ---: | ---: | ---: |
| Existing framework | 877 / 904 | 97.01% | 95.95% |
| New allocation production Python | 373 / 377 | 98.94% | 98.37% |
| All included production Python | 3,820 / 3,978 | 96.03% | 94.49% |
| New native source | 232 / 235 | 98.72% | Not comparable to Python branch semantics |

Both pinned headers have all 14 executable lines covered. Native gcov's 363/598
taken branches include exception/unwind/library paths; they are not semantic
decision coverage. New Python gaps are big-endian byte swapping, all-infeasible
main-run branches and the CLI import-only guard. The frozen main cases all have
feasible cuts; zero-success cuts and ideal empty feasibility are tested. Helpers
and native CLI are research interfaces, not fully validated general libraries.
The retained evaluator requires at least 64-bit `size_t` for these seed values.
Unchanged historical CLI entry points were not repeated solely to raise coverage.
Detailed [Python coverage](allocation-python-coverage.json),
[native coverage](experiments/construction-aware-allocation/native-coverage.json)
and [gap notes](experiments/construction-aware-allocation/coverage.md) are retained.

## Review, timing and preservation

[Mathematical review](reviews/2026-10-14-allocation-math-review.md) and
[code/specification review](reviews/2026-10-14-allocation-code-review.md) accept
the frozen result and final claim scope. Three P2 code findings were fixed and
rechecked: output stream failures, incomplete work/timing accounting, and copied
configuration diverging from actual execution. Final reporting corrections keep
small positive native gains explicit and distinguish repaired proposals from
the directly chosen optimum.

The recorded complete pipeline took 3.052 s, including independent verification,
but excluding native compilation and writing its own final timing file. All
methods in this pipeline share full oracle preparation. No standalone cheaper
baseline timing, cross-language speed advantage or repeatable timing benchmark
is claimed. Build-level primitive work is independently reproduced; aggregate
timer boundaries are code-reviewed, not independently timed.

All **1,344** inventoried historical/source files match their hashes. The original
AGENTS.md and original checkout's 118 pre-existing status entries match the
preservation checkpoint. No shared framework, manuscript or archive source was
edited. Every reviewed native source-manifest hash and all 93 claim source/
evidence references validate. There are 94 scholarly source records and 50
focused reading records. No publishing, pushing, contact or spending occurred.

## Reproduction commands

Run in the preserved research worktree. Use a fresh output directory.
CMake 3.20+, C++23 on a 64-bit platform and Python 3 are sufficient for the native
study; pytest and coverage are already in `framework/.venv` for these checks.

```bash
cmake -S research/experiments/construction-aware-allocation \
  -B research/experiments/construction-aware-allocation/build -DCMAKE_BUILD_TYPE=Release
cmake --build research/experiments/construction-aware-allocation/build -j2
framework/.venv/bin/python research/experiments/construction-aware-allocation/run.py \
  --output /tmp/allocation-new-run
framework/.venv/bin/python -m pytest \
  research/experiments/construction-aware-allocation/tests -q
python3 research/reviews/allocation-theory-check.py
python3 research/reviews/allocation-independent-check.py
python3 research/reviews/allocation-independent-check.py \
  research/experiments/construction-aware-allocation/results-reviewed
python3 research/reviews/allocation-native-reproduce.py \
  --results research/experiments/construction-aware-allocation/results-reviewed \
  --output /tmp/allocation-independent-new.json
TRAPDOOR_RIBBON_BRIDGE="$PWD/research/experiments/fixed-geometry/build/framework_native/ribbon_bridge" \
  framework/.venv/bin/python -m coverage run --rcfile=research/allocation-coverage.ini \
  -m pytest framework/tests research/experiments -q
```

The full-suite command uses the existing pinned native bridge. Its prior build
instructions remain in [fixed-geometry validation](FIXED-GEOMETRY-VALIDATION.md).
The [dossier](dossiers/construction-aware-allocation.md) states observer limits
and why correctness, practical usefulness and historical novelty are separate.
