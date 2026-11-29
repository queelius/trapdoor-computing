## Code Review

Reviewed: the new standalone exact study in `research/experiments/fixed-label-codecs/` (`run.py`, `test_fixed_label_codecs.py`, `README.md`, and the retained `results.json`), relative to baseline `198228a`. Read the fixed-label feasibility derivation and the adjacent geometry APIs for mathematical and interface context. No source edits, reverts, or commits were made.

### No issues found

**Decision: ACCEPT.** No bug, vulnerability, incorrect mathematical implementation, enumeration omission, or misleading scientific claim reached the required confidence threshold of 80.

The implementation correctly distinguishes supplied-subspace feasibility from target-law feasibility. The latter first verifies catalog realizability, so the unpromised impossible target `(0,1)` on leaves `0,1` is rejected. The span-state DP fills every prescribed slot, including obligatory empty sets and zero-rank cases. Prefix inequalities are used only for full-tail classes; canonical and one-free-bit policies are derived from leaf structure.

Enumeration covers every raw word multiset within the declared CLI bounds, preserves repeated-row multiplicity, and removes only row-permutation duplicates. Indexed deletion subsets are converted to cumulative span sets for each at-most-k budget; these spans suffice because the law depends only on the retained span. Profiles are grouped by labels and exact baseline law while retaining span information. Pareto comparison occurs within equal-length groups and retains the restricted-policy crossing. The full allowed-point sets remain available to the robustness oracle, avoiding the affine-compression pitfall.

The TV computations use exact fractions or correctly scaled integers. Independent nested-subspace assertions check both newly-missed-mass TV and deepest-hit projected-rank preservation. Budget histograms count only groups with enough rows and the README explains that different budget minima can require different stores. Output digests are deterministic, and the retained output's source hashes match the reviewed implementation and geometry source. Native storage laws, general robustness algorithms, and scientific novelty are explicitly outside the claims.

Validation performed:

- `framework/.venv/bin/python -m pytest -q research/experiments/fixed-label-codecs/test_fixed_label_codecs.py`: **26 passed**, 1.79 seconds.
- Additional independent raw-XOR/Cartesian checks, seed `8675309`, at ambient widths three and four: **400** arbitrary allowed-set supplied-U cases, **400** full-prefix supplied-U cases (including forbidden stored leaves), **323** fixed-law cases against direct representative products, and **400** indexed deletion profiles. All passed.
- Six retained feasibility/robustness witness stores checked directly for label multiplicities, law, exact deletion profile, and restricted-policy admissibility where applicable. All passed.
- `run_study(3,4)` reproduced the retained width-zero through width-three summaries, Pareto catalog digests, and budget histograms exactly; all corresponding selected witnesses reproduced. This includes **54,514** realizable-catalog-law criterion comparisons.
- Branch-instrumented test run: **26 passed**, 5.35 seconds. Coverage: **348/356 statements**, **119/126 branches**, **96.89% combined**. Uncovered statements are full-sweep crossing-witness serialization and the subprocess CLI entry point; bounded tests explicitly validate the crossing geometry/profile and CLI outputs.

Reviewed `run.py` SHA-256: `1ffa8a03674f7dd20cf9e4736dc34b648a5f244c0498694552562eee370d14d5`.
Geometry source SHA-256: `3ff2e7013faa31347a05689311567859013f5dd92b30e499d3612220dcfc22a7`.

Limit: I did not repeat the full width-four all-codec sweep, as requested. The parent integration review owns independent final full-CLI reproduction and production-framework checks. The finite results are evidence within their stated bounds; they do not establish native query/store laws or novelty.
