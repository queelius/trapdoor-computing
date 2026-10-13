# Decoder-aware deletion design implementation plan

> For agentic workers: use the executing-plans workflow task by task, with
> failing behavioral tests before retained implementation and independent review.

**Goal:** Test exact fixed-subspace minimax deletion design against independent
finite oracles, and determine which results reduce to existing coding theory.

**Architecture:** Reuse the immutable prefix geometry from `codec-geometry`.
Keep the new finite optimization and experiment configuration in a standalone
`research/experiments/deletion-design/` study. Production framework and native
sources need no extension.

**Tech stack:** Python standard library, exact fractions, existing pytest and
coverage environment; existing native bridge for the separate mapping probe.

**Spec:** The user's active decoder-aware robustness goal, refined by
[the candidate dossier](dossiers/codec-construction.md) and the new
[progress record](deletion-design-progress.md).

## Global constraints

- Work from `a0d6ee3` in `codex/finite-trapdoor-framework`; preserve original
  checkout, AGENTS.md, manuscripts and archives. No push, publishing or spending.
- Uniform logical-span sampling, distinct prefix-leaf identities, indexed
  repeated rows and an exactly required supplied subspace are explicit contracts.
- At most three structural families. Known-work reductions and negative results
  are valid outcomes; neither finite checks nor search absence certify novelty.
- Every required slot receives a legal affine representative. No union-rank
  compression of candidates is allowed in the robustness optimizer.

## Review focus

1. Rank-zero, empty stores and obligatory empty fibers must remain distinct.
2. A matching decoded law does not replace the exact required-span constraint.
3. Duplicate rows are separate failures; cap counts at `t+1`, never at `t`.
4. Threshold cuts use strict `loss > tau`, including lower-dimensional maximal
   bad subspaces; checking only hyperplanes is insufficient in general.
5. Row-specific affine restrictions, noncoordinate U and forbidden stored leaves
   must be honored without grouping by label alone.

## Task 1: finite model and independent loss oracles

Files: create `experiments/deletion-design/design.py` and
`experiments/deletion-design/test_deletion_design.py`.

Interfaces: immutable instance containing codec, required U and typed indexed
affine slots; catalog of subspaces of U; exact indexed-deletion, realized-flat
and ambient-subspace loss evaluators; maximal bad-subspace threshold constraints.
Expose witnesses, not only objective values.

- [x] Write and observe failing tests for the five review boundaries above,
  literal repeated-row loss cases and direct XOR/Cartesian reference checks.
- [x] Implement geometry by coordinate embedding into U, retaining all legal
  points. Keep catalog size/rank dependence explicit.
- [x] Verify that direct deletion, realized flats and occupancy agree.
  On the width-three comb, rows `(1,3,7)` have worst loss `3/8` at two
  deletions; at threshold `1/4`, maximal bad spaces include lines as well
  as a hyperplane. This tests a meaningful failure of hyperplane-only cuts.

## Task 2: exact representative design

Interface: optimize an instance for budget t, returning infeasibility or exact
minimum TV, a legal indexed witness, and deterministic state/transition counts.

- [x] Add failing tests comparing optimization with independent Cartesian
  choices, including different restrictions on slots with the same label.
- [x] Implement capped nonzero-vector multiplicity DP. Process every slot;
  store one representative history per state. Cap each multiplicity at t+1.
  Terminal occupied vectors must span exactly U; score using the occupancy
  formula. This is a finite exact algorithm with exponential rank dependence.
- [x] Check explicit zero-loss cases, total deletion, forbidden/empty choices,
  and arbitrary affine restrictions on small noncoordinate supplied spaces.

## Task 3: three discriminating families and reproducibility

Files: create `experiments/deletion-design/run.py`, `README.md`, `results.json`.

1. Equal-depth singleton decoder: verify severity against rank loss, as a known
   generalized-weight control.
2. Leaf `1` with zero-leading singleton leaves: choose repeated `1`-label rows;
   verify the exact positive-loss reduction to generalized weights, including
   the separate all-rows-deleted boundary.
3. Asymmetric comb: `0,10,110,...,11...1`, with full or structurally restricted
   tail choices, fixed label multiplicities and required full/noncoordinate U.
   Test where rank-only summaries and zero-loss design criteria lose information.

- [x] Select declared finite bounds after a pilot. Enumerate permutations of
  identical slots only once; never merge distinct slot restrictions.
- [x] Compare DP optimum with independent representative enumeration and
  deletion witnesses. Compare all-subspace and maximal-bad-cut evaluations.
- [x] Report exact losses and solver work, feasibility, distance-optimal
  baselines with tie ranges, and any counterexample. Never advertise an
  arbitrary baseline tie-break as an algorithmic advantage.
- [x] Add a bounded CLI regression; retain deterministic configuration and
  source hashes. Reproduce the full saved JSON byte for byte.

## Task 4: research integration and acceptance

- [x] Integrate primary-source comparison, theory derivations and the separate
  native mapping/probe; distinguish hypotheses from accepted results.
- [x] Obtain independent mathematical and code reviews and resolve findings.
- [x] Run the full framework/research suite with the native bridge, inspect
  new-study coverage, reproduce independent probes and check preservation.
- [x] Update claim/source ledgers, dossier, prospectus and validation records.
  Save local commits with a precise outcome and bounded next goal.

The explicit autonomous instruction authorizes routine plan execution and
research choices. No additional approval checkpoint is required for these local
experiments. Scientific uncertainty is recorded rather than used to stop work.
