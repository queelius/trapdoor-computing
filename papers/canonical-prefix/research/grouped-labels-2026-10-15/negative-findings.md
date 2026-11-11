# Failed extensions and limits retained

These are hypotheses and approaches considered in this investigation. They
are not claims attributed to the author's old drafts or refutations of the
published sources used for comparison.

## The grouped denominator is not enough

The candidate rule “minimum rank equals the exponent of the reduced semantic
denominator” fails. The fixed four-bit decoder labeled by
`x1*x2 + x3*x4` realizes `3/8` only at rank four. The independent reviewer
counted every rank-three hyperplane: nine give two ones and six give four
ones among eight words; none gives three. The family proof supplies arbitrarily
large additive gaps. The distinct-leaf theorem remains correct because its
observed probability vector is finer.

## One optimal homophonic refinement is not a decision procedure

With full depth two, labels one on `00,01,10` and zero on `11`, target `3/4`
is feasible with four leaf masses `1/4`. Classical free-tree optimization
instead uses one-label masses `1/2,1/4` and zero-label mass `1/4`. Those
unequal positive masses cannot be a uniform linear law on fixed equal-depth
leaves. Rejection of that refinement does not reject the grouped instance.
The [sampling comparison](literature/sampling.md) explains the precise
tree freedom in the original homophonic argument.

## Prescribed-rank hardness initially leaves a gap

A k-space avoidance reduction alone would not prove arbitrary-rank
feasibility hard. A larger space might match the same grouped density with
several forbidden points. The final [Family A proof](family-a.md) closes
that gap by extracting an avoiding k-space from every larger witness.
This is a resolved proof obligation, not evidence that rank freedom is
generally harmless. It also does not prove hardness on a promise of feasible
inputs: all feasible reduced instances have the known optimum k.

## Known identities and affine normal forms do not supply the missing design

Partition enumerators and Fourier identities correctly evaluate a given
source or express the unknown-source search in dual coordinates. They do
not on their own choose the subspace. The cited constrained-code work already
recognizes design uses under suitable structure; we do not claim otherwise.

Similarly, an affine Dickson transformation can move the origin and is not an
admissible linear-source replacement. The quadratic family uses explicit
subspaces through zero instead. Rank-free endpoint questions are degenerate:
only the label at zero can be constant, with rank-zero optimum. Therefore
designated-dimension affine-normality results cannot be imported unchanged.

## No new algorithm or application was obtained

The two selected families stop at classical equivalences and a scoped
complexity transfer. There is no new critical-number solver, general grouped
approximation algorithm, factor-two rank bound, or validated native Ribbon
application. The entropy-map precursor is relevant motivation but uses
hash-seed selection and training constraints absent here. Additional finite
sweeps would not establish historical novelty or practical demand.
