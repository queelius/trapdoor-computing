# Next bounded research option: fixed grouped outputs

This is a proposal, not an activated goal. It follows a no-go recommendation
for an immediate standalone submission campaign; it does not promise a
publishable extension.

## Precise problem and gate

Fix an explicit complete binary prefix tree, a fixed map g from its leaves to
semantic output labels, and an exact rational target law on those labels.
Does some U <= F_2^L, sampled uniformly, satisfy

    Pr[g(d(X)) = y] = p(y),  X ~ Uniform(U),

and what is the minimum possible dimension? Leaf identities are now hidden;
the algorithm must choose a realizable refinement of each grouped mass.
Fix the tree and grouping as input. Do not silently change the decoder,
training-label freedom, source law, or explicit input representation.

The current theorem supplies a polynomial test for each proposed **leaf-level**
refinement, not a method for choosing one. The author's pinned 2024 entropy-map
draft motivates grouped outputs but does not claim this linear-source theorem.

Before experiments, compare homophonic coding, exact DDG sampling with repeated
labels, code/partition weight enumerators, constrained linear-code design, and
relevant subspace-containment or Boolean-function formulations. Match whether
the tree is fixed, whether sampling must be linear, which labels are observed,
the rank restriction, and whether the input is an explicit tree or a succinct
circuit. An equivalent known theorem is a successful outcome, not a reason to
rename the problem and continue.

Start with two semantic labels. Select at most two structural families only
after the prior-art gate. Compare (a) refinement feasibility using the existing
distinct-leaf solver and (b) a direct subspace/code-enumerator formulation.
Seek a full characterization, a carefully scoped hardness reduction, or an
explicit known-work equivalence. Use small exact oracles only to discriminate
between named hypotheses; no fixture search aimed at a favorable result.

Stop after two substantive proof/counterexample rounds per surviving family,
or earlier on equivalence/no-go. Save failed approaches, ordinary input/output
costs, source locators and version provenance. Require independent mathematical
review and appropriate tests for any code that is added. Do not alter the
existing paper merely to incorporate an unproved extension.

## Suggested command

```text
/goal Determine whether fixed grouped output labels create a useful research problem beyond distinct-leaf linear-source realization.

Continue on codex/finite-trapdoor-framework from research/paper-priority-2026-10-15/ and its reviewed manuscript. Read its decision, prospectus addendum, source gaps and claim amendments first. Preserve original sources, existing AGENTS.md, frozen evidence and earlier paper revisions.

Execute the precise prior-art gate and bounded investigation recorded in research/paper-priority-2026-10-15/next-goal.md. Fix an explicit complete prefix tree and leaf-to-semantic-label map, use a uniform binary linear source, and ask exact grouped-law feasibility and minimum rank. Start with two labels, compare at most two justified families, and deeply test competing refinement and code-enumerator formulations. Do not infer novelty from new terminology or missing searches. Keep the author's earlier multiple-prefix ideas version-specific.

Finish after at most two substantive proof/counterexample rounds per surviving family with an independently reviewed characterization, reduction to known work, scoped hardness result, or reasoned no-go. Reproducible experiments must resolve a named uncertainty; test added code and inspect coverage. No new native benchmark or generic compiler. Update the claim ledger and paper prospectus, save local commits, and identify the next bounded action. Work autonomously without publishing, submitting, pushing, contacting others or spending money. A positive novelty claim is not required.
```
