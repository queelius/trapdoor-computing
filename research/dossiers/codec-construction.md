# Direction 1: construction-constrained decoder laws

Status: strongest mathematical direction; conditional theorem and exact pilot.
Historical priority remains unresolved. The native implementation gap is open.

## Precise question

Fix an explicit binary prefix codec, prescribed training-output labels
`y_1,...,y_m`, allowed within-class representatives `A_i`, and a target decoded
law `q`. Can representatives `v_i in A_i` be selected so that
`decode(Uniform(span(v_1,...,v_m)))` has law q? What is the complexity, minimum
row budget, and robustness to common row deletions? Start with exact equality;
approximate targets require a stated TV tolerance.

The probability law is conditional on the uniform-span model. Fixed native
Ribbon queries are a separate experiment. Query-row geometry, physical stored
words and logical programmed values must remain distinguishable.

## Existing material and closest work

The local codec paper already supplies projected-subspace mass formulas,
realizability by arbitrary subspaces, and per-projection deletion invariants.
These use established linear algebra. Prefix projection profiles have close
precedents in [ordered codes](https://arxiv.org/pdf/cs/0702033), partition counts
in [partition enumerators](https://arxiv.org/pdf/1304.1207), and rank-loss budgets
in [generalized weights](https://arxiv.org/pdf/2406.13658). Relevant source IDs
and reading limits are in [sources.json](../sources.json).

Those comparisons match the algebraic ingredients. An operational contribution
would need to handle the prescribed rows, permitted representatives, target law
and a concrete resource objective. Existing retrieval/OKVS analyses also require
matching what is randomized and what the observer knows; a random table theorem
does not establish a fixed-artifact query law.

## What this investigation established

The [canonical-realizability derivation](../derivations/canonical-realizability.md)
resolves one tempting candidate negatively: **when stored labels may be freely
chosen, canonical leaf words realize every complete-prefix subspace law.** A
basis adapted to descending decoded-length spans gives a linear map preserving
every decoded input. Its uniform image therefore preserves the law. The sharp
minimum canonical generator count is `-log2(min positive q)`.

The construction is polynomial given a witnessing subspace and explicit leaves.
It does not solve inverse synthesis from q alone. Leaves have distinct identities;
merging several reject leaves into one label with one representative changes the
problem. The argument uses elementary tools and carries no priority claim.

Fixed labels make a real difference. For leaves `A=00, B=01, C=1`, two C rows
may use `10,11`, whose span yields `(1/4,1/4,1/2)`. Canonical C rows both equal
`10` and yield `(1/2,0,1/2)`. The free-label construction introduces B, so it
does not preserve the trained function. Prohibiting B as a reject row produces
the same obstruction. A naive longest-leaf inverse greedy rule also fails.

The [exact study](../experiments/codec-geometry/README.md) preserves these
counterexamples, tests the constructive theorem, compares canonical/all-subspace
laws and records minimum-generator witnesses. The independent mathematical review
is [saved here](../reviews/2026-10-13-canonical-independent.md). Validation totals
and code review are consolidated in [VALIDATION.md](../VALIDATION.md).

## Potential contribution and falsifiers

A credible contribution is a tractable constrained-synthesis theorem, a proved
complexity boundary, or an algorithm with a measured benefit for fixed training
outputs. Whole-law robustness is another objective: under a complete affine
partition, deletion TV equals the baseline mass of newly missed classes. That
identity is elementary; optimizing the coupled loss may be harder.

Falsify a proposed method by a finite feasible target it rejects, an emitted store
with the wrong law, or an alleged advantage that disappears against an equivalent
code/matroid optimization algorithm. Drop novelty if known results solve the
matched problem. Do not retain the now-refuted conjecture of a free-label
canonical-versus-subspace gap.

## Next bounded experiment

Enumerate prescribed label multisets of at most four rows on complete trees of
depth at most four, comparing canonical, arbitrary and restricted representative
sets. Tabulate feasibility and minimum deletion-TV budgets. Select one tractable
family or obstruction before attempting a general solver. Separately run the
[native law experiment](../experiments/ribbon-law/README.md), initially comparing
actual low-rank query laws with the physical uniform-span prediction. Neither
native scaling nor a general constrained solver is claimed complete.
