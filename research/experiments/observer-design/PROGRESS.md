# SDD ledger — plan: docs/superpowers/plans/2026-10-13-observer-design.md

Spec: `docs/superpowers/specs/2026-10-13-prospectus-studies.md`.

Pre-flight: Task 2 consumes Task 1's exact channel metrics; one member-query
distribution and a separate training-count vector avoid conflating their roles.
No interface conflict found. Existing linked worktree and branch verified.

Ruling: Keep this ledger inside the owned study directory, instead of creating
the skill's scratch directory — the delegated ownership is narrower than that
default — cost if wrong: move bookkeeping, with no study behavior change.

Ruling: Parent performs final independent review and commits; this worker does
neither — explicit delegation contract — cost if wrong: integration waits for
the parent's review rather than creating duplicate review or commits.

Task 1: Read the complete plan/spec, distribution audit and independent witness
script. The continuous unconstrained correction is elementary majorization;
finite enumeration is a pilot, not a novelty claim.

Baseline: `cd framework && .venv/bin/python -m pytest -q` → 245 passed.
Task 1 RED: `framework/.venv/bin/python -m pytest
research/experiments/observer-design/test_observer_design.py -q` → 30 failed,
each on the explicit missing-study assertion (no implementation yet).
Task 1 GREEN: same command → 30 passed in 0.42 s. This includes 1,600
independently constructed binary likelihood channels, reject/zero-mass rows,
asymmetric priors, the width-ten counterexample, and both private-decoder
witnesses.
Task 1: complete.

Initial ruling (superseded by the independent review correction below):
Abstract channels permit zero acceptance for a positive member label
and expose `missing_representation_support`; such channels are explicitly
relaxations. The allocation problem requires positive support — this lets the
same mathematical oracle measure the cost of the forbidden boundary without
silently treating it as a realizable codec — cost if wrong: an API separation
into a second relaxation type, with the same numerical results.

Task 2 RED: same study pytest command → 36 failed, 30 passed; the allocation,
grid-report, and CLI APIs did not exist. Task 2 initial GREEN → 66 passed in
7.20 s after implementation and generation of the deterministic snapshot.

Ruling: Require positive stored counts under the full-support member-query
law — a positive conditional query probability for a label absent among the
stored keys is unrealizable if membership means a stored key — cost if wrong:
relax this condition for a different declared meaning of membership. All five
reported scenarios already satisfy it, so their results do not change.

Boundary regression RED: `-k 'training_support or infeasible_report or
zero_probability_inputs'` → 1 failed, 2 passed; the stored-support check did not
raise for `(0,2)` with a full-support query law. Root cause: construction input
validation required only nonzero total training, without the membership support
relation. Fix: require positive counts at every represented member label.

Boundary regression GREEN: same selected tests → 3 passed, 65 deselected.
Final full study GREEN under branch coverage → 68 passed in 18.44 s.
The full framework regression suite also passed: 245 tests in 1.56 s; parent
owns final integration with the explicitly configured native bridge.

Final verification commands (from the repository root):

```bash
framework/.venv/bin/python -m pytest research/experiments/observer-design/test_observer_design.py -q
COVERAGE_FILE=research/experiments/observer-design/.coverage framework/.venv/bin/python -m coverage run --branch --source=research/experiments/observer-design --omit='*/test_*.py' -m pytest research/experiments/observer-design/test_observer_design.py -q
COVERAGE_FILE=research/experiments/observer-design/.coverage framework/.venv/bin/python -m coverage run --append --branch --source=research/experiments/observer-design --omit='*/test_*.py' research/experiments/observer-design/run.py > research/experiments/observer-design/results.repeat.json
COVERAGE_FILE=research/experiments/observer-design/.coverage framework/.venv/bin/python -m coverage report -m
```

The report is **291 statements, 0 missed; 72 branches, 0 partial; 100%**. There
is no uncovered executable study behavior in this measurement. Coverage is
evidence of exercised paths, not a guarantee of mathematical completeness.
The CLI append is needed to cover its script entry point (pytest imports it).

The ordinary CLI was also run twice and byte comparison succeeded. The covered
CLI reproduced the same bytes. SHA-256 of `results.json`:
`14f7058bc57f2a5418449ccf7c0ed99c19fe4958eb3c266ce7bcf31fac3bd08c`.

Temporary coverage and repeat output were then moved to
`/tmp/trapdoor-observer-study-9c46/` at the parent's request; verbose initial RED
logs were removed after recording their exact failure summary above. README
reproduction commands now use a temporary directory from the outset.

Task 2: complete. Five exact searches cover 477 positive allocations and all
their likelihood checks. Constraints, search cardinality, ties, positive-support
relaxations, Pareto points, and unmeasured cost surrogates are in the JSON and
README. No production framework, manuscript, archive, or original-checkout file
was edited. Parent receives this implementation for independent review and
integration; no commit was made by this worker.

Independent review correction: Zero decoded nonmember probability does not imply
an empty decoder class for a generic exact map. The prior ruling incorrectly
extended the allocation model's uniform-raw-output assumption to every
MembershipChannel. Uniform nonmember input keys are insufficient: the map may
send all of them to a single output token.

Review regression RED: `framework/.venv/bin/python -m pytest
research/experiments/observer-design/test_observer_design.py -q -k
'zero_nonmember or represented_label'` → 2 failed, 67 deselected. The missing
APIs were the explicitly scoped `uniform_raw_output_support_gaps` diagnostic
and executable `nonuniform_raw_output_counterexample` report.

Review regression GREEN: same command → 2 passed, 67 deselected. The witness
executes both total maps `(0,1,0,0)` on uniform nonmember keys `{2,3}`, with
stored keys `{0,1}` and identity decoder. Both decoder classes are nonempty,
member correctness is exact, and the independent nonmember tuple is always
`(0,0)`. The channel arithmetic stays valid with `p=(1/2,1/2)` and marginals
`(1,0)`; only the uniform raw-output interpretation is incompatible.

Ruling: Restrict the support diagnostic and grid count to the ideal uniform
nonmember raw-output model, retaining generic channel arithmetic — the
countermodel disproves the broader claim — cost if wrong: revisit the explicit
raw-output hypothesis, without changing the finite likelihood calculation.
Schema 2 records that scope and the executed countermodel. Positive acceptance
counts in AllocationProblem remain necessary; no reported optimum changes.

Review-fix final GREEN: the complete study suite under branch coverage passed
**69 tests in 17.54 s**. Appending a covered CLI execution yields **314
statements, 0 missed; 78 branches, 0 partial; 100%**. Commands use the same
coverage options above, with
`COVERAGE_FILE=/tmp/trapdoor-observer-study-9c46/.coverage`; repeat output and
covered output stay in that temporary directory. Ordinary and covered CLI
outputs both compare byte-for-byte equal to the regenerated schema-2 snapshot.
New SHA-256:
`bc25da0a163c542d41ac0fea55e936ea0deb69342e51a16702ce2d61a7e96028`.
No whole-framework rerun was performed for this scoped correction. The parent
and independent reviewer were notified of the changed diagnostic, executed
witness, schema revision, and validation results. No commit was made.
