# Progress and finite-round ledger

## Checkpoint 1: baseline and prior-art gate

15 October 2026. Started at `9186ad6`, clean research worktree. Verified all
181 first-cycle and 41 priority-review manifest entries, and saved the original
checkout status and AGENTS.md hash. All work is additive in new directories.

Two independent literature tasks completed the sampling/homophonic and
coding/containment gates. The coordinator inspected the original coloring
hardness proof. The exact public entropy-map Git object was refreshed and
matched the prior snapshot. Selected only families A and B in `selection.md`.

## Family A, round 1: equivalence and rank escape

**Question:** can an unrestricted higher-rank source realize 1−2^(-k) when
no k-space avoids the sparse forbidden set?

**Competing approaches:** refinement selection versus direct critical number.
Counting gives 2^(r−k)−1 forbidden nonzero points inside a rank-r witness.
A strict union bound over a random map to F_2^(r−k) produces a kernel avoiding
them and of dimension at least k. Thus the proposed escape cannot occur.
The graphic specialization gives the explicit-trie four-coloring reduction.

**Decision:** no new general optimizer to implement. Round 2 will check
encoding, exact enumeration and the independent proof audit; then stop at
known-work equivalence if those survive.

## Family B, round 1: denominator conjecture

**Question:** does the reduced grouped denominator still determine minimum
source dimension?

**Competing approaches:** choose full-depth leaf supports versus use the
quadratic restriction spectrum. The classical polar-rank weight formula
gives p=3/8 with minimum rank four, disproving the proposed denominator-only
extension. Explicit hyperbolic and anisotropic subspaces give the full
declared-family spectrum and an unbounded additive denominator/rank gap.

**Decision:** retain the counterexample and characterization as a classical
specialization. Round 2 checks all small spaces/refinements and independent
review, then stops; no wider quadratic or Boolean-family search is authorized.

## Checkpoint 2: independent checks underway

The independent mathematical reviewer found no proof failure in the two main
arguments. An exact representation correction was made: denominator 2^D has
D+1 binary bits. Full review remains pending. A separate implementer owns the
predeclared experiment, follows test-first development and preserves the
frozen inverse/geometry code. Results are not yet claimed.
