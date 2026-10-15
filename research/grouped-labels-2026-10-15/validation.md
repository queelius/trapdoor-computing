# Final validation and reproduction

Validated on 15 October 2026 from baseline `9186ad6`, after the two declared
rounds for each selected family. The finite cycle is complete. General
mathematical arguments, bounded computational evidence and historical
priority are assessed separately; passing tests does not establish novelty.

## Review and tests

- [Independent mathematics and significance review](reviews/math-review.md):
  no consequential defect. One denominator-encoding detail was corrected.
  Ten reviewed source/derivation hashes are preserved in its review record.
- [Independent code review](reviews/code-review.md): no actionable finding;
  59 focused tests, full deterministic regeneration, raw-case comparisons and
  an injected mismatch checked. The reviewer made no code changes.
- Full repository unit/integration run: **573 passed in 85.31 seconds**.
  The existing native Ribbon bridge was enabled; no skips were reported.
  See [full output](validation/full-tests.log).
- [Independent reproduction](reviews/reproduction.md): nine additional tests
  passed, including its complete predeclared run. The coordinator reran these
  tests; see [fresh output](validation/independent-tests.log).

These are independent agent reviews and implementations within this project,
not external peer review. The reproduction imports only the standard library
and did not inspect the grouped, geometry or inverse implementation before
producing its results. It uses support extension and XOR closure rather than
the primary implementation's RREF enumeration and prefix-fiber calculation.

The mathematical review's tiny hyperplane/witness check was also independently
run. General proofs and explicit representation bounds are supported by the
reviewed derivations, not inferred from finite enumeration.

## Exact artifact agreement

Fresh coordinator runs into temporary directories matched **both primary
output files** and **all seven independent output files** byte for byte.
The [primary record](validation/primary-regeneration.json) and
[independent record](validation/independent-regeneration.json) preserve hashes,
sizes and exit codes. Raw records contain exact integers and fractions.

The [cross-comparison](validation/cross-reproduction.json) aligns sources by
their actual support masks, not basis order or matching summary counts. It
checks all 2,092 sparse laws, 382,976 graph laws, 73 small quadratic laws,
5,040 quadratic refinement decisions and seven larger witnesses, as well as
target minimum ranks and coloring feasibility: **zero mismatches**. The
code reviewer additionally aligned all 1,023 primary sparse refinements with
the independent support decisions.

The independent sparse refinement run includes all possible ranks, while the
primary run tests rank-k supports. Its 956 accepted supports across all ranks
and the primary run's 575 accepted rank-k supports count different domains;
they are not competing totals. Both agree rank by rank where compared.

No width-six subspace lattice was enumerated. The m=3 records are only seven
explicit witnesses. Original sparse tries are checked by the primary runner;
the independent program checks their semantic functions. Full-depth expansion
at width at most three is a validation device, not a polynomial algorithm for
expanding arbitrary prefix trees.

## Coverage inspected

| Implementation | Statements | Branches | Combined coverage.py measure |
| --- | ---: | ---: | ---: |
| New grouped experiment | 526/536 (98.13%) | 132/138 (95.65%) | 97.63% |
| Independent reproduction | 214/220 (97.27%) | 76/82 (92.68%) | 96.03% |

The [primary coverage report](../experiments/grouped-labels/coverage.md) lists
the remaining module-cache, loader-failure and mismatch-guard paths. The
reviewer exercised the mismatch guard separately without rewriting the
recorded coverage run. The independent gaps are discrepancy-reporting paths
and acceptance of a rank-three 3/8 support, which does not exist. Neither
report claims coverage of the whole framework or a numerical coverage gate.
No tests were added merely to force a percentage.

## Reproduce

From the repository root, using the existing framework Python environment:

```bash
framework/.venv/bin/python research/experiments/grouped-labels/run_study.py --output-dir /tmp/grouped-primary
framework/.venv/bin/python -m pytest research/experiments/grouped-labels -q
python3 research/grouped-labels-2026-10-15/reviews/reproduction/reproduce.py --output /tmp/grouped-independent
```

Run the independent tests from their directory:

```bash
cd research/grouped-labels-2026-10-15/reviews/reproduction
python3 -m unittest -v test_reproduce.py
```

The full integration command, from the repository root with the previously
built bridge available, was:

```bash
TRAPDOOR_RIBBON_BRIDGE="$PWD/research/experiments/fixed-geometry/build/framework_native/ribbon_bridge" framework/.venv/bin/python -m pytest framework/tests research/experiments -q --tb=short
```

Build/environment instructions remain in the existing framework and
fixed-geometry records. No dependency or shared framework code was changed.
The [experiment README](../experiments/grouped-labels/README.md) gives focused
coverage commands; the [reproduction report](reviews/reproduction.md) gives
its separate coverage commands. The final [manifest](manifest.json) records
all new deliverable bytes and hashes, excluding itself and ignored scratch.

## Preservation and scope

The [audit record](validation/checks.json) verifies the 181 first-cycle and 41
priority-review manifest entries, the manifest files themselves, review and
source digests, experiment source digests, claim references, structured data,
local document links, and the two-directory change scope. Original AGENTS.md
retains its baseline SHA-256, and the original checkout's full porcelain
status matches the saved baseline. No preexisting tracked file was changed.

The prior `research/CURRENT.md`, manuscripts, archived sources and earlier
results remain frozen. This additive dossier supersedes their historical
pending/proposed wording only for the new cycle. No paper build was needed
because no manuscript was edited. The proof files retain their reviewed
dated working-status lines; this final validation and the decision supersede
those lines without changing reviewed mathematical bytes.

Two families and two substantive rounds each exhaust the declared scope.
The outcome is an exact reduction to known critical-number work, a reviewed
model-specific NP-completeness transfer, and a classical quadratic rank
counterexample. Historical priority, practical application and external
publication interest remain unresolved. The next goal is a proposal only.
