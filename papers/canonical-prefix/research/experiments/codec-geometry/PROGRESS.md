# SDD ledger — plan: docs/superpowers/plans/2026-10-13-codec-geometry.md

Worktree: `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`;
branch: `codex/finite-trapdoor-framework`.

Pre-flight: Task 1 produces immutable codecs, subspaces, exact laws and witnesses;
Task 2 consumes those structures for deterministic enumeration and serialization.
The mathematical derivation and independent transient oracle were read before
implementation. The production GF(2) helper uses byte widths and does not expose
affine fibers; this study needs exact arbitrary bit widths including zero.

Ruling: keep the execution ledger in this owned experiment directory rather than
the skill's default scratch workspace — the task restricts writes to this
directory and plan checkboxes — cost if wrong: ledger location only.

Ruling: parent performs commits and the final independent review — explicit task
ownership overrides per-task commit/review instructions — cost if wrong: parent
must retain the validation evidence before integrating.

Task 1: started. Tests will catch reversed prefix coordinates, incomplete or
overlapping codecs, wrong GF(2) span/law arithmetic, non-adapted truncation,
kernel-directions substituted for affine-fiber points, and lost label constraints.

Task 1 RED: `framework/.venv/bin/python -m pytest -q
research/experiments/codec-geometry/test_codec_geometry.py` produced 16 failures,
each at the explicit assertion that the missing implementation must exist.
Task 1 GREEN: the same command passed all 16 tests in 0.25 s after implementation.
Additional boundary checks passed a rank-64 affine-fiber construction without
enumerating its exponentially many points. Reject leaves keep unique identities.

Task 2 RED: schema, exhaustive summary and CLI tests failed at explicit missing
entry-point assertions; 3 failed and 18 existing/model tests passed in 0.33 s.
Task 2 initial GREEN: 21 passed in 25.18 s, including the exhaustive width-four
pass: 677 trees, 67 ambient subspaces, 45,359 pairs, 28,699 distinct codec/law
pairs and the independently expected 4,069 adapted-map rank reductions.

Broader validation: 244 passed, 22 skipped in 74.93 s. The initial coverage
command incorrectly passed a source file as a module, so coverage reported no
data; rerunning with the experiment directory as source corrects measurement.

The framework-only follow-up (`framework/.venv/bin/python -m pytest -q -rs
framework/tests`) passed 223 tests and skipped 22 in 0.58 s. These skips were
because `TRAPDOOR_RIBBON_BRIDGE` was not configured in that invocation. The helper
exists at `framework/build/native/ribbon_bridge`; the parent owns the final
configured integration run. No framework files were changed.

Task 1: complete. Both point-adapted and affine-fiber constructions passed every
pointwise, uniform-fiber, depth-flag and exact-law check for all 45,805 pairs across
ambient widths zero through four. The width-four row contains 45,359 pairs; the
sum repeats shallower tree shapes across ambient widths. Every nonzero minimum
canonical generator set was independently checked against the full subspace
lattice and canonical-subset spans. Fixed labels, forbidden reject storage,
longest-hit greedy, and all-hit closure have persistent counterexamples.

Task 2: complete. Full CLI commands (run sequentially in separate processes):

```bash
framework/.venv/bin/python research/experiments/codec-geometry/run.py --max-depth 4 --output research/experiments/codec-geometry/results.json
framework/.venv/bin/python research/experiments/codec-geometry/run.py --max-depth 4 --output research/experiments/codec-geometry/results-repeat.json
cmp research/experiments/codec-geometry/results.json research/experiments/codec-geometry/results-repeat.json
sha256sum research/experiments/codec-geometry/results.json research/experiments/codec-geometry/results-repeat.json
```

Both exited successfully and produced the same SHA-256:
`779eb461d9a433b276065e0058fac434282d5e5b8740698480f9707e032db0ad`.

Final measured study validation:

```bash
framework/.venv/bin/python -m coverage run --branch --source=research/experiments/codec-geometry --omit='*/test_*.py' --data-file=research/experiments/codec-geometry/.coverage -m pytest -q research/experiments/codec-geometry/test_codec_geometry.py
framework/.venv/bin/python -m coverage report --data-file=research/experiments/codec-geometry/.coverage -m
framework/.venv/bin/python -m coverage json --data-file=research/experiments/codec-geometry/.coverage -o research/experiments/codec-geometry/coverage.json
```

Result: 23 passed in 131.23 s (instrumented; an independent CLI sweep ran during
part of this measurement). Coverage: 461/478 statements (96.44%), 160/178 branches
(89.89%), 94.66% combined. Gaps: defensive assertions when an alleged proof
certificate violates point preservation, image equality, equal fibers, basis
rank, flag adaptation, minimality or law equality; an impossible fallthrough for
a complete codec; a dependent-basis branch excluded by valid constructors; and
CLI output/entry-point lines exercised in uninstrumented subprocesses. No
production invariant was weakened to increase coverage.

No additional rulings or deferred review findings. Parent retains final
independent code review, configured integration validation, and commits.
