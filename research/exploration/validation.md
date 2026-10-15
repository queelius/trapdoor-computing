# Validation of the first systematic cycle

Date: 2026-10-15. Scientific baseline: `8e5249e`. The new scientific implementation
is confined to `research/experiments/inverse-prefix/`; supporting review and
provenance scripts live under `research/exploration/`. The frozen geometry module
is imported without modification. No native bridge or shared framework code changed.

## Executed checks

| Check | Result / evidence |
| --- | --- |
| Final unit and integration suite with the pinned native bridge | **514 passed in 70.73s**; [log](validation/final-full-tests.log). Earlier 504/510 passes are development checkpoints. |
| Final isolated tests | **40 passed**; [covered run](validation/inverse-tests-final.log), independently rerun in [code review](reviews/code-review.md). |
| Frozen exact study | 45,805 known-law pairs; 6,938 candidate laws, 278 feasible; 5,050 nearest-codeword instances and 37,462 objectives. [Frozen output](../experiments/inverse-prefix/results.json). |
| Covered scientific rerun | [Output](validation/inverse-reproduced.json) matches every scientific field of the frozen result; only timings/runtime metadata excluded from comparison. |
| Independent mathematical checks | 6,938 targets, 514 extension witnesses, 6,654 equation systems, 240 reduction instances / 2,520 objectives / 3,818 threshold checks. [Script](reviews/mathematical-review-checks.py), [output](reviews/mathematical-review-checks.json). |
| Independent code reproduction | 45,805 known pairs, 30,304 broader rational targets, 5,050 exhaustive plus 100 seeded reduction instances; certificates and CLI checks pass. [Script](reviews/reproduce_inverse.py), [output](reviews/independent-results.json). |
| Coverage | 318/321 statements, 134/138 branches; combined **98.47%**. [Machine-readable report](../experiments/inverse-prefix/coverage.json). |
| Manuscript | Six-page build succeeds; all six rendered pages inspected at 1,500px height. No overfull boxes, unresolved citations/references, clipping, overlaps or missing glyphs. Pinned source link verified as a PDF annotation. [Build log](validation/paper-build.log). |
| Provenance | 18 saved snapshots/metadata versions, 47 passage locators, original Git blobs and three deposit checksums verified. All 1,344 historical corpus files unchanged. [Corpus validation](corpus/validation.json). |
| Final integration review | Finite-cycle completion criteria satisfied; claim counts, dispositions, provenance limits and next-goal pointers reconcile. [Review](reviews/integration-review.md). |

## Coverage limits and review corrections

Coverage includes the isolated tests and a full frozen study run, not only unit
tests. The three unexecuted statement lines are the invalid-codec type guard,
the command-line entrypoint in the measured parent process, and a defensive
oracle failure for an invalid leaf partition. CLI subprocess tests do execute
the entrypoint, but their coverage is not merged. Missing branches are inspected
guards/entrypoint paths, not an untested mathematical case. No coverage threshold
was used to replace correctness arguments.

Code review found two boundary defects before completion: coercion of floating
or Boolean JSON masses, and accepting a string/dictionary as a leaf array.
Both were reproduced by failing tests, repaired before conversion/iteration,
and independently rechecked. The typed exact API and core scientific results
were unchanged. Historical accepted malformed responses remain saved as evidence.

Proof review clarified explicit maximum depth for polynomial NP certificates,
k=0 trie size, and the difference between a field-operation bound and the literal
Python implementation's parsing, certificate and validation overhead. Manuscript
review verified the pinned public source link after fixing the bibliography field.
No correctness blocker remains. All reviews are independent internal assistant
checks, not external refereeing or author attestation.

## Reproduce

From the worktree root, use the existing `framework/.venv/bin/python` environment:

```sh
TRAPDOOR_RIBBON_BRIDGE="$PWD/research/experiments/fixed-geometry/build/framework_native/ribbon_bridge" \
  framework/.venv/bin/python -m pytest framework/tests research/experiments -q --tb=short
framework/.venv/bin/python -m pytest research/experiments/inverse-prefix/test_inverse.py -q
framework/.venv/bin/python research/experiments/inverse-prefix/run_study.py --output /tmp/inverse-study.json
framework/.venv/bin/python research/exploration/reviews/mathematical-review-checks.py
framework/.venv/bin/python research/exploration/reviews/reproduce_inverse.py
make -C research/papers/canonical-prefix/revision-2026-10-15 paper
```

The study itself needs only Python's standard library and the frozen adjacent
codec-geometry module; pytest/coverage are test dependencies. The full integration
suite requires the already-built pinned native bridge. See the earlier
[fixed-geometry validation](../FIXED-GEOMETRY-VALIDATION.md) for rebuilding it.
The independent scripts rewrite their own outputs; record hashes before rerunning
if preserving the exact captured execution metadata is important.

Coverage reproduction (does not overwrite frozen scientific results):

```sh
framework/.venv/bin/python -m coverage run --rcfile=research/experiments/inverse-prefix/coverage.ini \
  -m pytest research/experiments/inverse-prefix/test_inverse.py -q
framework/.venv/bin/python -m coverage run --append --rcfile=research/experiments/inverse-prefix/coverage.ini \
  research/experiments/inverse-prefix/run_study.py --output /tmp/inverse-covered.json
framework/.venv/bin/python -m coverage report --rcfile=research/experiments/inverse-prefix/coverage.ini -m
```

The final [integrity record](validation/integrity.json) checks protected source
hashes, original checkout status, structured references and report links. The
[cycle manifest](manifest.json) binds new code, paper, claims and key evidence to
exact bytes. Timing comparisons in the new study are descriptive single-process
runs, not controlled performance claims against optimized external software.
