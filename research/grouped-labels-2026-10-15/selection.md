# Prior-art gate and family selection

Gate closed on 15 October 2026, before implementation or experiments.
The independent [sampling comparison](literature/sampling.md) and
[code comparison](literature/codes.md) supplied their substantive findings;
source catalog formatting continued afterward. The coordinator separately
checked the original graph-coloring reduction and the relevant critical-number
and quadratic-weight passages. No absence of a matching search result is a
novelty premise.

## What the gate establishes

Homophonic coding already optimizes repeated-label probability refinements.
Its tree/codewords are free; choosing its optimum refinement and then rejecting
it under our fixed tree is not a grouped-feasibility algorithm. Partition
enumerators and Fourier identities evaluate a **given** linear code against a
partition; they do not generally construct the unknown code. Boolean normality
asks about fixed-dimensional affine constant restrictions, with different
rank and translation constraints. These are substantive existing formulations,
not naming differences from which originality can be inferred.

Two narrower families have exact, useful comparisons to established theory:

| Family | Question and closest work | Competing methods | Falsifier / decision |
| --- | --- | --- | --- |
| A: sparse forbidden points | Label zero on {0} union E, where E is explicitly listed and nonzero; label one elsewhere; target 1−2^(-k), 1<=k<=D. Compare binary-matroid critical number. | Choose leaf refinements via the existing oracle, versus find a k-dimensional subspace avoiding E. | A higher-rank realization with no k-dimensional avoiding subspace would break the proposed equivalence. Prove or refute that escape before claiming unrestricted hardness. |
| B: hyperbolic quadratic grouping | Full-depth explicit tree on 2m bits; label by q_m=sum x_(2i)x_(2i+1). Compare classical quadratic Boolean weights. | Enumerate realizable leaf refinements, versus restrict the quadratic form and use its polar rank. | A lower-rank source attaining 1/2±2^(-s-1), or a feasible law outside the derived spectrum, would refute the characterization. In particular test 3/8 at rank three. |

Family A is chosen because it can settle general complexity with an explicit
polynomial tree construction, including the free-rank issue. Family B is
chosen because it isolates exactly why grouped minimum dimension can differ
from the distinct-leaf denominator formula, using a complete classical
characterization. Both may terminate as reductions to known work. We do not
select the suggested comb-tree family or a general circuit-succinct variant.

## Round budget and experiment authorization

Each family receives at most two substantive rounds. Round 1 gives a direct
proof and comparison with refinement selection. Round 2 challenges the precise
vulnerabilities above with small exact oracles and independent review. Scope
is declared before results: all nonzero forbidden subsets through D=3; all
simple graphs on five labeled vertices for the four-coloring bridge; complete
subspace spectra for q_m with m=0,1,2; and explicit rank-six witnesses for m=3.
No full subspace enumeration at width six. Exhaustive refinement choices are
limited to width three for the sparse family and the single 3/8 rank-three
quadratic obstruction. These are cross-checks of proofs, not empirical
novelty evidence or application benchmarks.

The experiment must compare direct counting with prefix-fiber counting and
the frozen distinct-leaf oracle. Independent reproduction should not rely on
the new module's subspace enumeration or claimed formulas. Stop after these
checks and review; additional parameter sweeps cannot turn known machinery
into an original contribution.
