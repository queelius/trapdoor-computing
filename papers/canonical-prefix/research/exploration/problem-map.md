# First-cycle problem and literature map

Date: 2026-10-15. Baseline: `8e5249e`. This is a systematic bounded pass,
not exhaustive coverage of an open-ended field. The starting 94-source catalog
is retained; this cycle adds 16 prefix, 22 composition/design, and five retrieval
**records**, including overlaps and version refreshes. These are not 43 newly
discovered papers. Exact reading depth and inaccessible passages are recorded.

## Coverage and decisions

| Family | Existing local connection | Older tools and current primary checks | Decision this cycle |
| --- | --- | --- | --- |
| Prefix geometry and exact sampling | Canonical realization, graded laws; earlier Entropy Maps acceptance regions | McEliece's prefix trellises, Forney's shortest bases, ordered codes, partition enumerators, Knuth–Yao leads and Saad et al. exact sampling | Deep investigation A: exact inverse realization. Fixed explicit tree, distinct leaves, uniform linear source. |
| Constrained source fitting | Fixed-label feasibility and canonical normal form | Classical syndrome/nearest-codeword hardness; Xu–Hassibi proof inspected, BMT original proof inaccessible | Deep investigation B: constrained approximate realization. Retain an exact reduction, not an unrestricted hardness claim. |
| Coding, matroids, and deletions | Rado–Perfect reduction, weight-hierarchy counterexamples, exact bounded-rank design | Existing matched Wei/UEP/interdiction audit; fresh Bentert ESA2025 record and references; no new premise verified | Retain completed studies. Do not expand deletion enumeration. |
| Retrieval, OKVS, construction laws | Native law mismatch, fixed geometry, allocation cost controls | Dynamic retrieval SODA2025 and parallel BuRR; 2026 updatable OKVS and 2025 fast PSI as partially read leads | Standard member contracts do not imply our nonmember law. No new native family justified. |
| Rate-distortion, homophony, representation | Earlier multiple-prefix labels and asymmetric loss; native allocation | Jendal–Kuhn–Massey **and its 1996 correction**, Calmon–Fawaz, multiset distribution matching, 2024 frequency smoothing | Reuse exact cost/observer distinctions; no new generic entropy-allocation claim. Merged-label synthesis is a future bridge. |
| Compositional correctness and information flow | Existing private channel/tensor chapters; transported-law and history counterexamples | Kozen, Cousot–Monerau, channel orders, Kuifje, current correlation transformers, Lilac, Bluebell, 2026 probing security | Candidate C eliminated in generic form: standard joint-state semantics and matched constrained assignment. |
| Applications and historical ideas | 2015 encrypted-search thesis; caches, hybrid distances, joint rank/index tuning | Published thesis recovered; 2016 CloudCom DOI corrected; current public versions pinned | Credit earlier ideas. Defer one concrete history/utility experiment until a new application premise is specified. |

## Matched-input comparisons

The [prefix comparison](prefix-prior-art.md) supplies theorem-level source
locations and the new derivations. A supplied code's minimal trellis and an
unknown code matching only stopped-prefix probabilities are distinct inputs.
That difference motivates the inverse question; it is not itself proof of
historical originality. Uniform prefix projection and adapted bases are old
tools. The new algorithm's distinctive obligation is completing all exposed
prefix constraints consistently without backtracking over stopped branches.

The [composition comparison](composition-prior-art.md) retains build worlds,
persistent randomness, shared representations and public histories. Under the
same legality predicate and full cost table, a proposed contract planner and
ordinary constrained assignment have the same feasible optima. The reduction
does not promise that those tables or joint states are polynomial in a compact
program. No capability or performance advantage is inferred by withholding
information from the baseline.

The [retrieval refresh](retrieval-sources.json) distinguishes substantive selected
reading from discovery. [Dynamic retrieval](https://arxiv.org/html/2410.10002v2)
optimizes space under member-answer requirements. The
[parallel BuRR announcement](https://arxiv.org/html/2411.12365v1) changes builder
parallelism and physical boundary handling while allowing arbitrary nonmember
answers. Neither supplies the missing uniform-span premise. The
[updatable OKVS preprint](https://eprint.iacr.org/2026/1590) is a relevant 2026
lead on updates and access control; its full definitions and proof remain
unread, so no equivalence or security transfer is claimed.

## Shortlist, competition, and stopping rules

Only three candidates were shortlisted; two received new proof/experiment work.

| Candidate | Precise question and competitor | Falsifier | Disposition / next test |
| --- | --- | --- | --- |
| A: inverse prefix synthesis | Given exact rational leaf masses, recognize and synthesize a minimum-rank source. Compete with canonical-subset enumeration and supplied-code trellis constructions. | A target passing local linear conditions but lacking a realization; a stopped-path extension that forces later failure; or an identical prior theorem. | Criterion and polynomial construction survived independent review. Integrated into the same paper. Targeted priority tracing remains. |
| B: constrained approximate synthesis | Minimize TV over graph sources with full first-k projection and total rank k. Compete with standard nearest-codeword optimization. | Failure of the objective identity, polynomial encoding, or NP membership; loss of necessity when rank is unrestricted. | Positive affine reduction proves constrained NP-completeness; unrestricted transfer is explicitly refuted. No new decoder algorithm claimed. |
| C: generic transported-law compiler | Does a contract checker/planner add a provable capability under matched candidate menus, laws and costs? | Existing finite semantics and ordinary constrained assignment reproduce the proposed guarantees/optimum. | Falsifier met at the prior-art gate. No compiler built. A compact construction-specific contract could justify a future question. |

See [rounds](rounds.md), [candidate dossiers](candidates.json), and independent
[mathematical](reviews/mathematical-review.md), [code](reviews/code-review.md),
and [manuscript](reviews/manuscript-review.md) reviews. Internal assistant review
is not external peer review.

## Provenance and remaining gaps

The [incremental audit](provenance.md) rechecked all 1,344 inventoried source
hashes, read four related private Bernoulli sources, recovered versioned public
manuscripts and checked three deposited PDFs. It distinguishes the author's
existing contributions from this cycle's derivations. The old inventory's
48-family representative coverage is not upgraded to full-file reading.

Backward/forward tracing found useful older techniques and newer formulations,
but did not settle priority. Gaps include the original BMT proof, the full
Knuth–Yao treatment, parts of code-tree/minimal-trellis literature, later citation
closure, full recent OKVS security proofs, unread thesis follow-ups, and original
2021/2023 public snapshots. A blocked PDF and an unproductive query are recorded
as gaps, never as absence of prior art. The refresh procedure runs at active
checkpoints; no background crawler was installed.
