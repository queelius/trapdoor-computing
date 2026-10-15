# Independent exact reproduction

Date: 15 October 2026. The declared finite checks agree with the two family
claims. This is an independent computation of finite instances, not a proof
of the general results or a novelty finding.

## Independence and model

The checker was written from `model.md`, `selection.md`, `family-a.md`, and
`family-b.md`. It did not read or import the new grouped-label experiment
module or any frozen inverse/geometry implementation. It imports only the
Python standard library; coverage.py is used solely to measure tests.

Subspaces are enumerated as their actual supports. Starting from `{0}`, each
generation extends a support by an outside vector, taking its union with
its XOR translate, and deduplicates equal resulting supports. Each extension
increases dimension by one; every subspace is reached by extending along a
basis. This does not use RREF enumeration or any claimed probability formula.
The total numbers at widths 0 through 5 are **1, 2, 5, 16, 67, 374**.

Every source is a **uniform linear subspace containing zero**, with one
equally weighted copy of every distinct support word. Probabilities are
`Fraction(one_count, support_size)`, never floats. No affine translation is
allowed. The independent full-depth refinement test checks that zero is
present and that every pairwise XOR remains in the support.

## Family A

All nonzero forbidden subsets were checked at widths one through three,
with every target `1 - 2**(-k)`, `1 <= k <= D`.

| Width | Forbidden subsets | Subspaces per subset | Targets | Feasible | Infeasible |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 2 | 2 | 2 | 1 | 1 |
| 2 | 8 | 5 | 16 | 8 | 8 |
| 3 | 128 | 16 | 384 | 192 | 192 |
| Total | 138 | | 402 | 201 | 201 |

The computation counted **2,092** distinct subset/source laws, making
**6,228** source/target comparisons. In every case unrestricted feasibility
agreed with existence of a rank-`k` avoiding source, and the observed minimum
rank of every feasible target was `k`. There were **381** matching sources
of rank greater than `k`; none provided an escape from rank-`k` avoidance.
Every negative target is identified by width, forbidden-word bit mask, and
`k` in the JSON summary.

Separately, full-depth support refinements at every possible source rank
were enumerated for these same targets. The **6,904** candidates comprised
**4,156** omitting zero, **1,792** failing XOR closure, and **956** linear
supports. The accepted supports agreed exactly with direct subspace
enumeration, rank by rank. This check uses support closure, not the frozen
distinct-leaf oracle.

For the graph specialization, all **1,024** labeled simple five-vertex graphs
were evaluated against all **374** subspaces of `F_2^5`, giving **382,976**
source laws. A separate oracle tried all `4**5` vertex assignments for each
graph, totaling **1,048,576** assignments, using only endpoint inequality.
Feasibility at `7/8`, rank-three avoidance, and proper four-colorability
agreed for every graph. The **1,023** feasible graphs had minimum source rank
three. The sole negative case was `K5`, whose edge mask is `1023` under the
recorded lexicographic edge ordering. Complete spectra and all coloring
counts are retained, not merely feasibility flags.

## Family B

The quadratic label is evaluated directly as the XOR of adjacent bit
products, with the low bit as the first coordinate. All **73** subspaces
across `m = 0, 1, 2` were counted: one at width zero, five at width two, and
67 at width four. The complete probability/minimum-rank lists are:

| m | Exact probability : minimum rank |
| --- | --- |
| 0 | `0 : 0` |
| 1 | `0 : 0`, `1/4 : 2`, `1/2 : 1` |
| 2 | `0 : 0`, `1/4 : 2`, `3/8 : 4`, `1/2 : 1`, `3/4 : 2` |

For the width-four case the full counts by source rank are:

| Probability | Rank 0 | Rank 1 | Rank 2 | Rank 3 | Rank 4 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 1 | 9 | 6 | 0 | 0 |
| 1/4 | 0 | 0 | 18 | 9 | 0 |
| 3/8 | 0 | 0 | 0 | 0 | 1 |
| 1/2 | 0 | 6 | 9 | 6 | 0 |
| 3/4 | 0 | 0 | 2 | 0 | 0 |

The rank-three `3/8` obstruction was also checked by enumerating **all
5,040** supports obtained from three of the six one-labeled words and five
of the ten zero-labeled words. **2,520** candidates omit zero and are
immediately rejected. Each of the remaining **2,520** fails XOR closure.
No support is linear. A concrete obstruction is saved for every candidate,
including the two words and their absent XOR when zero is present.

At `m = 3`, only seven stated witnesses were evaluated. They realize
`0` at rank zero, `1/2` at rank one, `1/4` and `3/4` at rank two,
`3/8` and `5/8` at rank four, and `7/16` at rank six. The records contain
the explicit generators and support masks. These are witness checks;
width-six completeness and minimum ranks were not independently enumerated.

## Reproduction and validation

From the repository root:

```bash
cd research/grouped-labels-2026-10-15/reviews/reproduction
python3 -m unittest -v test_reproduce.py
python3 reproduce.py
python3 -m coverage run --branch --source=reproduce -m unittest -v test_reproduce.py
python3 -m coverage run --append --branch --source=reproduce reproduce.py
python3 -m coverage report --show-missing
python3 -m coverage json -o coverage.json
```

The **nine tests passed**, including a complete end-to-end run. The helper
tests cover dependent generators, exact support counts by dimension, affine
and nonlinear negative cases, zero's probability mass, quadratic parity,
coloring boundary cases, fractional-count impossibility, and law spectra
that share a probability across ranks. The end-to-end test validates all
declared case counts and small quadratic minimum ranks, parses every raw
record, and independently verifies each raw file's hash. The initial helper
stubs produced 11 expected assertion failures; the later refinement,
spectrum, and runner stubs produced three expected assertion failures before
implementation.

Coverage of `reproduce.py` is **214/220 statements (97.27%)** and
**76/82 branches (92.68%)**, or **96.03%** under coverage.py's combined
measure. The six unexecuted branches are the five discrepancy-reporting
branches and the branch that would accept a linear rank-three `3/8`
support. These gaps are recorded rather than filled by artificial
counterexamples. See [test output](reproduction/tests.txt),
[coverage text](reproduction/coverage.txt), and
[coverage data](reproduction/coverage.json).

A separate full rerun compared all six raw JSON Lines files and the summary
byte for byte; all seven matched. The comparison and hashes are recorded in
[determinism.json](reproduction/determinism.json).

The machine-readable [summary](reproduction/results/summary.json) contains
the implementation hash, exact spectra, all negative sparse targets, case
counts, and full SHA-256 values for these raw artifacts:

| File | Records |
| --- | ---: |
| [subspaces.jsonl](reproduction/results/subspaces.jsonl) | 465 |
| [sparse.jsonl](reproduction/results/sparse.jsonl) | 138 |
| [graphs.jsonl](reproduction/results/graphs.jsonl) | 1,024 |
| [quadratic.jsonl](reproduction/results/quadratic.jsonl) | 73 |
| [quadratic-refinements.jsonl](reproduction/results/quadratic-refinements.jsonl) | 5,040 |
| [selected-m3.jsonl](reproduction/results/selected-m3.jsonl) | 7 |

The catalog identifies sources by width and index, giving each source's
rank and support mask. Bit `x` in a support or forbidden mask means the word
`x` is present. Sparse and graph records retain a one-count for every catalog
source, allowing every exact probability to be reconstructed. Graph edge
masks use the edge ordering stored in the summary. Rational fields are
integer numerator/denominator pairs. Obstructions are tagged arrays
`["missing_zero"]` or `["xor", a, b, a XOR b]`.

## Limits

The reproduction checks the semantic label functions and full-depth
supports. It does not independently reconstruct the compact prefix tries,
evaluate prefix-cylinder masses, or invoke the frozen inverse oracle; those
comparisons belong to the primary experiment. It also does not independently
verify the external hardness premise, asymptotic encoding bounds, general
quadratic proof, or any security/application claim. No width-six subspace
lattice was enumerated. Repository-wide integration and the final dossier
manifest are the coordinator's responsibility.
