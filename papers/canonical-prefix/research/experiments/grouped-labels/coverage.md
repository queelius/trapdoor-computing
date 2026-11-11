# Validation and inspected coverage

Validation on 15 October 2026 used `framework/.venv/bin/python` from the
repository root. The new grouped-label suite has **59 passing tests**.
Running it together with the unchanged `inverse-prefix` and `codec-geometry`
suites gives **122 passing tests**. No test failures were observed after GREEN.

The full configured study was then executed under coverage, including all
1024 graphs and all 5040 quadratic obstruction refinements. It completed with
zero mismatches. All four source digests in `results.json` were independently
checked against the files after final regeneration.

Coverage reports both statements and branches for both new implementation
modules; it excludes test modules and unchanged dependencies.

| File | Statements | Missed statements | Branches | Partial branches | Combined coverage |
| --- | ---: | ---: | ---: | ---: | ---: |
| `grouped.py` | 215 | 8 | 80 | 2 | 96% |
| `run_study.py` | 321 | 2 | 58 | 2 | 99% |
| Total | 536 | 10 | 138 | 4 | 98% |

The precise machine-readable report is [`coverage.json`](coverage.json).
Unexecuted statements were inspected:

- `grouped.py:22–25`: reuse of a frozen module already in the process cache,
  including rejection of a same-name module loaded from a different path.
  The tests and runner import the wrapper before loading its frozen modules
  through other entry points; correct shared type identity is exercised by
  all inverse calls, but this alternate load order is not.
- `grouped.py:28`: invalid import specification/loader rejection.
- `grouped.py:33–35`: removal of a partial module if loading the frozen file
  raises. Neither frozen source raises while importing.
- `run_study.py:26`: the same-name grouped module loaded from an unexpected
  path is rejected. Normal imports use the exact intended file.
- `run_study.py:70`: the fail-fast assertion branch for a mathematical
  disagreement. All declared comparisons agree, so this branch is not taken.

There are no uncovered source-model, grouping, trie, graph-coloring,
quadratic-witness, support-refinement, exact-input, configuration-bound, or
serialization branches. The unexecuted defensive error paths are retained
and reported rather than hidden with coverage exclusions.

The raw JSON occupies 5,042,758 bytes. It retains exact per-case observations;
its compact formatting does not drop source counts or refinement decisions.
The short summary remains indented. CLI tests verify byte-for-byte repeated
output for a restricted configuration, and the full configured output is
deterministic by sorted iteration and exact arithmetic.
