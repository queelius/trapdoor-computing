# Independent scientific review of the doctoral prospectus

Date: 2026-10-13. Reviewed the working documents in `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai` without changing repository files. This report is the sole output of this review.

## Verdict

**Accept the scientific content as a working doctoral prospectus, subject to final evidence integration.** I found no unresolved mathematical error in the Bayes formula, balanced continuous allocation argument, or the prospectus's use of the independently reviewed canonical-realization theorem. The novelty language is appropriately conditional. This is acceptance for technical discussion, not external peer review, historical-priority clearance, institutional approval, or a finding that a dissertation contribution is complete.

The two specific reporting/structure corrections identified during review were fixed and checked. The outstanding integration condition is to update the consolidated validation record and finish the linked pilot evidence before describing the entire bundle as complete.

## Scope and evidence inspected

Primary reading: `doctoral-prospectus.md`; all three dossiers (`codec-construction`, `observer-design`, `contract-compiler`); `contribution-ledger.md`; `program.json`; and `coverage.md`. Supporting reading included the distribution audit, canonical derivation and its saved independent mathematical review, observer-design README and result JSON, corpus metadata, source-catalog metadata, and the existing `VALIDATION.md`.

I did not independently read every inventoried source, repeat the new study code review or full test suite, audit every literature claim anew, or reproduce native construction behavior. The canonical theorem's detailed proof review already exists separately; I checked that this prospectus retains its assumptions rather than presenting it as a stronger result.

## Corrections resolved during this review

1. **Finite allocation parameters.** The observer-design dossier originally quoted the width-eight optima without specifying the membership prior, total acceptance budget, and training counts. These matter independently of the query prior. The corrected text now gives `pi=1/2`, `E=256`, and `n=(1,1)`, matching the saved result parameters.
2. **Track/direction references.** Thirty-one new claims originally placed selected direction IDs inside `track_ids`, although the JSON separately defines five experiment tracks and three selected directions. The parent separated `direction_ids` from actual `track_ids` and derived the latter through the direction mappings. I checked representative corrected entries for canonical realization, Bayes membership risk, and contract compilation. Full referential validation remains the parent's integration responsibility.

## Mathematical assessment

### Bayes membership inference

The formula

`A* = 1 - sum_y min(pi*p_y, (1-pi)*product_i alpha_i(y))`

is correct for the declared observation: a decoded tuple whose member law is supported only on valid all-equal tuples, with exact member correctness and a common member label distributed as `p`. On the nonmember branch, the product requires the explicitly assumed independence across instances. Every off-diagonal or reject observation has zero member likelihood. Binary Bayes error is the sum of the smaller prior-weighted likelihood at each overlapping observation, yielding the formula.

This is optimal accuracy from that tuple, not from every byte-level artifact/history available in an actual deployment. The dossier and study preserve this boundary. Repeating a query against one deterministic map does not supply the independent-instance model. The separate private-decoder witnesses do not use the public-codec observer and are correctly kept separate.

I independently recomputed the width-ten example with exact fractions: coincidence accuracy `525311/1048576`, Bayes accuracy `52166631/52428800`. An independent 255-allocation arithmetic enumeration reproduced the width-eight positive optimum `46343/65536` at `(75,181)` and its reversal; imposing `B>=6/25` leaves 51 feasible allocations and gives `48527/65536` at `(103,153)` and its reversal.

### Capped-majorization relaxation

The argument is sound under balanced membership prior, homogeneous instances, fixed total acceptance `epsilon<=1`, and `t>=1`. The caps are `c_y=p_y^(1/t)` and their sum is at least one. Moving mass above a cap to an unused cap cannot decrease the objective. After that reduction, descending-cap fill attains every maximal leading partial sum and majorizes all feasible vectors; convexity of the power objective proves optimality.

The proof is not a solution to the positive-integer, construction-constrained problem, nor to general heterogeneous/asymmetric-prior cases. The documents treat it as a standard relaxation and explicitly acknowledge zero-support infeasibility. The product build probability and `1/B` remain ideal independent-seed surrogates, not measured native build work, physical storage, or a universal lower bound.

### Canonical realization and compilation

The prospectus correctly retains the canonical theorem's critical freedoms: explicit distinct prefix leaves, uniform-subspace input, zero-padded canonical words, and permission to change the stored labels. It does not claim to preserve prescribed training outputs, solve inverse synthesis from a target law alone, handle merged reject labels with one representative, or establish a native Ribbon query law. The fixed-label example correctly blocks that overgeneralization.

The compilation direction is accurately described as a proposal supported by counterexamples. Exact decoded naturality need not preserve byte-sensitive observations; a transported representation law can invalidate an average-error summary; totality does not impose the needed semantics on an invalid inactive branch. These motivate obligations without establishing a compiler or a general security calculus.

## Coverage, novelty, and doctoral scope

The reported inventory and ledger totals agree with their structured records: 1,344 files, 1,186 byte-distinct contents, 48 structural families; 56 claims classified as 9 prior-art entries, 18 local results/models, 19 invalid/underspecified claims, 5 novelty candidates, and 5 proposed extensions; 62 source records, including the three author-provenance entries. Each structural family has a reading record, and the referenced evidence and named reading paths exist. This validates record consistency, not independent proof that every reading was exhaustive or every source result correct.

The coverage language correctly says representative family coverage rather than complete file-level verification. It distinguishes exact-byte duplicates from independent evidence, acknowledges unread versions/notebooks and unreproduced experiments, and identifies already-public author precursors. No priority claim is inferred from missing search hits.

The three directions form a plausible staged program: constrained decoder laws, observer-specific feasible allocation, and only then a contract-sensitive compiler. Their common theme is explicit representation constraints. A later integration result must still bridge their different feasible families: the arbitrary range partitions in the allocation pilot are not automatically the one-prefix-per-label family of the canonical theorem. The dossiers already state that distinction. A common concrete construction or application would strengthen eventual dissertation coherence; it is not evidence already supplied by these pilots.

## Outstanding acceptance condition

At this review's evidence checkpoint, `VALIDATION.md` still described the earlier baseline: 265 tests, 35 sources, 22 claims, and two executed studies. It therefore did not yet substantiate the new prospectus's claim of consolidated validation for the expanded bundle. The codec-geometry README/result files were also still being integrated when first inspected. The parent has been notified.

Before finalizing the bundle, update or explicitly separate the old and new validation phases; include the completed pilots' reproducibility results, hashes, relevant test/coverage totals, and independent-review boundaries. Do not promote earlier baseline test totals into verification of new code. This condition concerns evidence readiness, not a mathematical counterexample. Native-law validation, measured construction costs, competitor comparisons, and focused novelty review appropriately remain future work.

## Follow-up disposition — 2026-10-13

**The evidence-integration condition is now met. Accept the completed bundle as a scientifically scoped working doctoral prospectus and four exact finite studies.** This disposition supersedes the outstanding integration condition above; the earlier review is preserved as the record of its original checkpoint. No material reporting inconsistency remains within this focused follow-up.

I read the completed `VALIDATION.md`, `validation.json`, codec and observer result metadata, the independent code review, and the observer dossier's new support-scope paragraphs. I did not rerun the expensive test suite or repeat the literature audit. The final acceptance record reports **357 passed tests, zero failures and zero skips, in 151.91 seconds**, explicitly separating this run from the earlier 265-test checkpoint. Its components sum correctly: 245 framework tests, 20 earlier study tests, 23 codec tests, and 69 observer tests.

Independent read-only checks in this follow-up confirmed all four saved result byte counts, schema versions and SHA-256 hashes against `validation.json`, plus the recorded run/test-source hashes and native-helper hash. The four retained covered-CLI outputs under `/tmp/trapdoor-final-*.json` match the corresponding saved results byte for byte. Research coverage sums to **1,037/1,053 statements and 295/312 branches**, matching both the narrative and the actual final coverage JSON. The code review's slightly lower earlier codec coverage is explicitly an earlier measurement, rather than the final combined measurement. The completed codec README/results are present; their enumeration totals match the consolidated record. The observer schema-2 record retains 6,124 channel checks, 100,608 likelihood rows, and 477 allocation checks with the stated zero mismatches.

The support correction is mathematically necessary and is now clear. A generic decoded nonmember probability `alpha_y=0` does not imply an empty decoder class. The executed total-map witness `(0,1,0,0)` has both valid representations and exact member correctness, while nonmember input keys produce only raw token zero. Its conditional nonmember tuple law is degenerate and independent, giving coincidence accuracy `1/2` and Bayes accuracy `3/4`. Positive region cardinality becomes equivalent to positive decoded mass only under the allocation model's additional uniform raw-output assumption. The dossier, schema-2 assumptions, README and independent code review now separate those statements. The 5,221 support-gap cases are consequently not described as generically unrealizable channels. The finite allocation optima are unchanged.

The preservation record reports all 1,344 inventoried source hashes unchanged, no missing sources, and unchanged original AGENTS.md and original checkout status. I inspected that record rather than independently repeating the full preservation scan. The validation documents retain the appropriate limits: representative family reading, idealized build probabilities, finite mathematical models, and internal independent review do not establish native Ribbon query laws, measured construction costs, cryptographic security, historical novelty, or a completed dissertation contribution. Those substantive future-work conditions remain; they are not outstanding integration defects.
