# Grouped output labels: complexity boundary and rank counterexample

**The grouped question has a sharper answer than the distinct-leaf problem:
general exact feasibility is NP-complete, and the semantic denominator need
not determine minimum source dimension.** The two selected families reduce
to established matroid and quadratic-form mathematics. The specific
prefix-tree translation is reviewed locally; historical novelty remains
unestablished.

This investigation began from `9186ad6` on 15 October 2026. The source gate
and derivations were saved in `222165e`. The previous paper and research
snapshots remain unchanged. Their *not activated* wording is a historical
checkpoint; the user's subsequent instruction activated this separate dossier.

## Results and limits

| Result | What is supported | Relationship to known work |
| --- | --- | --- |
| [Sparse forbidden-point characterization](family-a.md) | Target 1−2^(-k) is feasible at any rank iff a k-space avoids the forbidden nonzero set; feasible optimum is k. | Exact binary-matroid critical-number formulation. A strict first-moment argument closes the higher-rank escape. |
| [General two-label complexity](family-a.md) | Exact feasibility and dimension-bounded decision are NP-complete for explicit complete prefix trees, already on sparse-point tries. | Polynomial encoding of graph four-colorability. No constant-target, feasible-input-promise or approximation hardness is claimed. |
| [Quadratic family](family-b.md) | A complete law/minimum-rank spectrum for hyperbolic quadratic grouping; p=3/8 needs rank four, although its denominator exponent is three. | Classical quadratic weights and explicit origin-preserving subspaces. The additive denominator/rank gap is unbounded. |

The [model](model.md) fixes the tree, leaf grouping and exact rational target
as the input, then chooses a uniform **linear** subspace through zero. The tree
and grouping vary between problem instances; they cannot change while solving
an instance. Rank zero is allowed. Affine sources, succinct circuits, native
query distributions and fixed training representatives are different problems.

The existing theorem remains a polynomial checker for a **supplied leaf
refinement**. Grouping requires choosing that refinement. Optimizing free-tree
homophones first does not solve it; the [negative findings](negative-findings.md)
preserve that failure and the denominator counterexample.

## Prior art and attribution

Read the [sampling comparison](literature/sampling.md),
[code/containment comparison](literature/codes.md) and
[original coloring-hardness audit](literature/hardness.md). Their structured
catalogs record versions, exact passages, queries, source hashes and gaps.
Repeated-label refinements are classical; partition and Fourier enumerators
already give exact counts for a supplied code; critical number and quadratic
spectra supply the decisive matched comparisons here. Search absence plays
no role in the novelty assessment.

The author's pinned 2024 *Entropy Maps* already contains multiple acceptance
prefixes and seed search. Its exact public Git object was refreshed and
matched the preserved hash. The [provenance amendment](provenance.md) separates
that precursor from these 2026 derivations and retains the conflicting metadata
dates and unresolved first-disclosure date.

## Evidence and review

The [independent mathematical review](reviews/math-review.md) found no
substantive defect. The minor denominator-encoding correction is incorporated.
Its independent check of all fifteen four-bit hyperplanes confirms that none
realizes 3/8. The [claim ledger](claims.json) distinguishes established results,
local derivations, invalid extensions and unresolved priority.

The [code review](reviews/code-review.md) found no actionable defect. A
[separate implementation](reviews/reproduction.md) reproduced every declared
semantic comparison, including rejection of all 5,040 proposed rank-three
refinements at 3/8. The full unit/integration suite passed 573 tests; the
independent checker passed nine more. Both implementations regenerated their
saved artifacts byte for byte. See [validation.md](validation.md) for commands,
coverage, review scope and preservation checks.
The [selection](selection.md) and [round ledger](progress.md) fix the scope:
two families, at most two substantive rounds each, with no post-result search
expansion. The existing paper has not been revised in this cycle.

## Recommendation

One bounded integration into the existing short note is worth considering:
make the explicit-tree polynomial-versus-NP-complete boundary the organizing
question and use the quadratic example as a limitation. This is not yet a
historical-novelty or acceptance claim. The classical specializations do not
justify a separate long paper or an expanded experimental program.

The [prospectus amendment](prospectus-addendum.md) explains the investment
decision; [next-goal.md](next-goal.md) gives a concrete proposed command.
Both families stopped after their second substantive round. The native
retrieval correspondence and practical demand remain unresolved.
No submission, publication, push, external contact or spending occurred.
