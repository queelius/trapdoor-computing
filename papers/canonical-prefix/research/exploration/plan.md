# First systematic research cycle

> Execute under the activated specification in `../exploration-program-goal.md`.
> User-authorized autonomous research and parallel review; no further execution
> approval is needed for the local work described here.

**Goal:** Improve the prefix paper and resolve a bounded set of adjacent questions
after a broad primary-source and provenance pass.

**Baseline:** `8e5249e`, 2026-10-15. Preserve original sources and frozen studies.
New investigations belong here or in new experiment directories; new paper
revisions must be separate from the frozen six- and four-page copies.

## Ownership and checkpoints

- Parent: preservation, integration, retrieval/coding map, inverse experiment,
  revised paper, claim ledger and final synthesis.
- `prefix_literature`: exact prefix-theorem comparison and independent inverse
  proof, in `prefix-prior-art.md`, `prefix-sources.json`, `sources/prefix/`.
- `corpus_provenance`: incremental corpus/version audit in `corpus/` and
  `provenance.md`.
- `composition_literature`: primary composition/QIF/planning/rate-distortion
  map in `composition-prior-art.md`, `composition-sources.json`,
  `sources/composition/`.

## Tasks

- [x] Record baseline hashes and existing checkout state; mark goal active.
- [x] Complete broad mapping and incremental corpus audit. Compare precise
  claims and reading coverage; shortlist at most three directions.
- [x] Round 1: investigate inverse prefix-law synthesis. Independent derivations
  suggest a full polynomial characterization via levelwise fair/deterministic
  splits and linear interpolation on active prefixes. This is a hypothesis until
  independently reviewed, tested against infeasible laws, and compared to prior art.
- [x] Implement one isolated exact study, with tests written first. API:
  `synthesize(codec, masses) -> Realization | Obstruction`, using exact fractions
  and typed reason codes. Reuse existing codec/space types without changing them.
  Success returns an explicit basis and level decisions; failure supplies the
  failed mass/split/linear-consistency condition. Validate against all small
  subspace laws and independent enumeration of infeasible probability vectors.
- [x] Round 2: challenge the surviving characterization (nonlinear deterministic
  branches, zero-leaf support, stopped-prefix freedom, high rank) and compare
  with canonical-subset search under identical inputs. Choose at most one other
  direction only after its prior-art gate; an explicit reduction is acceptable.
- [x] Independent proof/code review and reproduction. Resolve consequential
  findings, run unit/integration suite, inspect study coverage and preserve logs.
- [x] If supported, revise the same paper around the stronger result in a new
  directory. Verify citations and provenance, build and visually inspect the PDF.
  Keep author declarations pending and refrain from journal submission.
- [x] Refresh corpus changes, update ledger/prospectus, synthesize limits and
  next bounded goals, verify preservation, and save local commits.

## Discriminating checks

1. Accepting only known realizable laws is insufficient: enumerate unrealizable
   targets independently and retain minimal rejected examples.
2. Arbitrary fair-bit sampling on a tree is a broader class than a uniform linear
   source; mixed split types and nonlinear deterministic branches must fail.
3. Earlier terminated paths create unobserved choices. Prove that any consistent
   extension preserves future active prefixes, rather than relying on a greedy
   choice accidentally succeeding in small cases.
4. Exact rational arithmetic and explicit tree encoding are part of the cost
   contract. Do not call an exponential support scan polynomial.
5. A valid constructive theorem is separate from a priority judgment. Include
   code-tree/linear-system and random-generation comparisons before final claims.

## Progress

2026-10-15: goal activated. Three parallel read-only/source-record investigations
started. Parent and prefix investigator independently obtained the same inverse
characterization candidate. Initial separate transient checks agree with all
small witness laws; persistent tests and external-priority audit remain.

2026-10-15 completion checkpoint: broad mapping and versioned corpus audit complete.
Two directions received two rounds: exact inverse synthesis and graph-constrained
approximation. Generic compilation stopped at its prior-art gate. Both substantive
results are independently reviewed and reproduced; the six-page revision passed
build and visual checks. Final suite: 514 tests; isolated study: 40 tests; combined
study coverage: 98.47%. See validation.md for command/output evidence and integrity
checks. Older sources and packages remain preserved; no shared framework extension
or native experiment was needed. The final local commits close this finite cycle.
