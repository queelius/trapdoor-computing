# Bounded grouped-label validation

This study checks the two families selected in
[`selection.md`](../../grouped-labels-2026-10-15/selection.md). It retains the
existing explicit prefix tree and adds one immutable binary label per leaf.
The observer receives that label. A source is uniform on a homogeneous binary
linear subspace, including zero; rank zero and width zero are permitted.
The low bit is the first prefix coordinate.

The declared run has **zero mismatches**. The complete raw records are in
[`raw-results.json`](raw-results.json), with a compact review summary and source
SHA-256 digests in [`results.json`](results.json). Every fraction is serialized
as an integer numerator/denominator object. There are no random samples,
timestamps, or runtime fields in these files.

| Comparison | Exact scope | Result |
| --- | --- | --- |
| Sparse forbidden sets | All 138 sets across widths 1, 2, 3; 402 targets | 6,228 source/target checks agree; 201 feasible targets |
| Original sparse trie | Every set/source pair | 2,092 prefix-fiber/semantic-count comparisons agree |
| Sparse point refinements | All eligible size-2^k supports containing zero and avoiding E | 1,023 inverse calls; 575 accepted; existence agrees with original-trie feasibility |
| Graph reduction | All 1,024 simple graphs on five labeled vertices; all 374 subspaces | 382,976 source checks; 1,023 graphs feasible, each with minimum rank three |
| Graph prefix verification | Full space for every graph and one avoiding witness when feasible | 2,047 original-trie prefix checks agree |
| Quadratic full spectra | Every source for m = 0, 1, 2 | 73 source laws and minimum ranks agree with the stated classical table |
| Quadratic 3/8 obstruction | All C(6,3) C(10,5) rank-three point-support candidates | 5,040 rejected, including 2,520 supports without zero |
| Quadratic m = 3 | Zero, balanced, three positive-sign-bias and two negative-sign-bias witnesses | All seven witnesses have the predicted law and rank |

The quadratic source spectra are respectively:

- m = 0: 0 at minimum rank 0.
- m = 1: 0 at rank 0, 1/4 at rank 2, 1/2 at rank 1.
- m = 2: 0 at rank 0, 1/4 at rank 2, 3/8 at rank 4,
  1/2 at rank 1, and 3/4 at rank 2.

All 73 small quadratic leaf laws and all seven larger witnessed leaf laws
are accepted by the frozen distinct-leaf inverse with their original rank.
The 5,040 obstructed rank-three refinements produce 4,500 unbalanced splits,
438 mixed splits, and 102 homogeneous linear conflicts. A support without
zero may be rejected earlier for a split obstruction; it is also independently
rejected by the direct XOR-closure test's origin requirement.

## Implementation and independent checks

[`grouped.py`](grouped.py) provides the typed study-local wrapper, sparse-trie
construction, full-depth expansion, exact grouped law, bounded finite oracle,
ordinary graph coloring, and explicit hyperbolic quadratic grouping/witnesses.
[`run_study.py`](run_study.py) coordinates the fixed domains in
[`config.json`](config.json) and derives all report counts from actual records.
No production API is added.

The wrapper imports the frozen
[`codec-geometry/run.py`](../codec-geometry/run.py) and
[`inverse-prefix/inverse.py`](../inverse-prefix/inverse.py) using `importlib`
with shared module identity and exact path checks. Neither file is edited.
The frozen geometry supplies subspace enumeration, elimination, and individual
prefix-fiber masses. Separate direct semantic word counts check those masses;
literal XOR closure checks the inverse's full-depth support decisions. The
graph coloring oracle uses ordinary vertex backtracking and no algebra.

The sparse tree is constructed from paths to zero and the explicitly listed
forbidden points; missing sibling paths become one-labeled leaves immediately.
Its construction does not expand the truth table. The original trie, including
its shallow leaves, is used for the prefix checks.

For sparse refinement validation only, the same fixed semantic function is
expanded to a complete depth-D tree at D <= 3. This costs 2^D leaves and is
**not** a polynomial reduction or the original-tree refinement search. The
full-depth inverse receives equal positive leaf masses on each candidate
point support. Agreement tests feasibility only; it does not equate the two
trees' distinct-leaf laws or claim that the old inverse chooses a grouping.

Graph raw records retain one-counts for every source, indexed by the shared
`graphs.spaces` array. Each record also retains edges, forbidden points,
the coloring when found, an avoiding basis, and the checked original-trie
leaf masses. Sparse raw records retain every source law, every target, and
every refinement decision. Quadratic raw records retain complete small
spectra, all candidate-support obstructions, and the larger explicit witnesses.

The quadratic inputs have explicit full-depth trees, not succinct polynomial
input. The m = 3 check constructs only the seven stated witnesses and never
enumerates width-six subspaces. The finite oracle refuses widths above five.
Positive *sign bias* means probability below 1/2; negative sign bias means
probability above 1/2. In particular the anisotropic plane is the span of
integer words 3 and 13, whose points are 0, 3, 13, 14.

## Reproduce

Run from the repository root:

```bash
framework/.venv/bin/python research/experiments/grouped-labels/run_study.py
framework/.venv/bin/python -m pytest research/experiments/grouped-labels -q
```

The runner also accepts `--config PATH` and `--output-dir PATH`. Alternative
configs may restrict the declared domains for tests; validation rejects widths
or parameters outside the declared bounds. Defaults are the complete study.
`results.json` is indented for reading; `raw-results.json` is compact JSON.

For focused coverage plus frozen-dependency regression checks:

```bash
framework/.venv/bin/python -m coverage run --rcfile=research/experiments/grouped-labels/coverage.ini -m pytest research/experiments/grouped-labels research/experiments/inverse-prefix research/experiments/codec-geometry -q
framework/.venv/bin/python -m coverage run --append --rcfile=research/experiments/grouped-labels/coverage.ini research/experiments/grouped-labels/run_study.py
framework/.venv/bin/python -m coverage report --rcfile=research/experiments/grouped-labels/coverage.ini
framework/.venv/bin/python -m coverage json --rcfile=research/experiments/grouped-labels/coverage.ini -o research/experiments/grouped-labels/coverage.json
```

[`coverage.md`](coverage.md) records inspected coverage gaps. Coverage includes
both new implementation modules; it excludes test files and unchanged frozen
dependencies. Repository-wide integration is handled by the coordinating task.

## Test-first record

On 15 October 2026, before either implementation module existed, the 59
behavior and integration tests were run. All failed with the explicit missing
implementation assertion (RED). Implementing `grouped.py` made its 43 tests
pass. Implementing the runner made all 59 tests pass (GREEN), including the
full 5,040-candidate refinement test. Expected spectra and witness support
fixtures were written as independently derived literals; trie laws are checked
by direct enumeration. No new test expectation is computed by the same formula
it is intended to check.

The tests cover grouped versus distinct-leaf observations; metadata that must
not split groups; bit order and sparse original-trie semantics; rank-zero and
width-zero constants; exact-input validation; rejection of affine shifts;
K5 and K5 minus one edge; the m = 2 denominator/minimum-rank gap; and the
higher-density anisotropic witness signs. The CLI tests run real oracles,
parse actual outputs, and compare two independent writes byte for byte.

These are bounded exact cross-checks of the derivations in the dossier. They
do not establish mathematical novelty, general performance, native retrieval
behavior, or a new confidentiality result. The fixed declared checks are the
stop condition; no additional sweeps are included.
