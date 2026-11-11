# Trapdoor monograph: publication and archival assessment

Assessment date: 2026-11-11. Read-only investigation by a research subagent; no submission, deposit, registry edit, or source modification. Scores assess supported research novelty, not effort, historical interest, or prose quality.

## Takeaway

**The monograph has useful synthesis potential, but the June manuscript needs substantive mathematical reconciliation before a recommended public edition. Research novelty: 2/5, moderate confidence.** Its strongest book contribution is a shared vocabulary, a worked watchlist example, and a connected account of encodings, types, confidentiality measures, and implementations. The book explicitly delegates deeper results to companion papers. This is a plausible short research monograph/tutorial, not presently evidence of a foundational advance.

The natural audience is graduate students and researchers in security, quantitative information flow, and approximate data structures. Elementary probability/information theory makes the exposition approachable, but the current draft assumes interest in this particular research program; a publisher version needs clearer benefits for readers outside it.

**No DOI for this exact monograph was found.** This conclusion covers all 145 depositions accessible through the configured Zenodo account, all 23 local `pubs/papers/*.yaml` lifecycle records, the central research index, and monograph metadata. It is not a claim that no differently titled deposit exists anywhere. `pubs` mentions the monograph as a destination for other work but has no dedicated trapdoor-monograph record.

Recommended sequence: repair the model and claims; archive a clearly versioned, unrefereed edition with source and reproducibility/provenance material; consider a short scholarly-book proposal if the corrected synthesis warrants the additional work. A DOI and later publisher route are different accomplishments. Publisher compatibility with a prior public edition must be checked before choosing the sequence for a particular contract.

## Cited findings: identity and dates

- Current title: **Trapdoor Computing: Computing on Opaque Encodings**, by Alexander Towell. Master: [book.tex](/home/spinoza/github/trapdoor-computing-oai/monograph/book/book.tex); [title page](/home/spinoza/github/trapdoor-computing-oai/monograph/book/frontmatter/titlepage.tex).
- Earliest book-specific Git commit: **2026-06-10, `3d3c8e3`**, scaffolding the monograph; design followed the same day (`caa18f5`). First drafted chapter: **2026-06-17, `a8e81d0`**. The six-part body was complete on June 18; latest monograph change in this checkout is June 23 (`8845791`). These are repository dates, not proof of first public disclosure.
- The [preface](/home/spinoza/github/trapdoor-computing-oai/monograph/book/frontmatter/preface.tex:75) dates the underlying program to 2017–2020 and its recovery to 2024. That is retrospective author attribution; it is not the monograph's start date.
- The [June 21 review](/home/spinoza/github/trapdoor-computing-oai/monograph/docs/superpowers/reviews/2026-06-21-book.md) records **76 pages, 14 chapters, six parts, three appendices**. [June 23 iteration](/home/spinoza/github/trapdoor-computing-oai/monograph/docs/superpowers/reviews/iterate/2026-06-23-book/run.md) reports convergence. These were internal AI audits; they are not external peer review and predate the consequential later research. The PDF was not rebuilt in this assessment.

## Cited findings: three consequential repairs

### 1. Replace unsupported confidentiality interpretations with explicit observer models

[Chapter 4](/home/spinoza/github/trapdoor-computing-oai/monograph/book/chapters/ch04-four-properties.tex) correctly defines pooled representation uniformity, but repeatedly promotes it to semantic hiding. [Chapter 9](/home/spinoza/github/trapdoor-computing-oai/monograph/book/chapters/ch09-marginal-scale.tex) similarly interprets high normalized token entropy as little information about the encoded value. A distributional uniformity statement alone cannot supply that inference: if independent uniform bits are encoded as `C=(X,R)`, the pooled token law is perfectly uniform while the first bit reveals X. This is a counterexample to the implication from the scalar alone, not an attack on every specified keyed construction. Conditional distributions, adversary side information, key randomization, and computational restrictions must be explicit.

[Chapter 8](/home/spinoza/github/trapdoor-computing-oai/monograph/book/chapters/ch08-orbit-closure.tex:87) proves a valid elementary lemma: if a **single** observation is supported on a specified set of size m, then its information is at most log2(m). The surrounding text identifies this with an active observer's entire view, which need not have that alphabet. Its alleged equivalent candidate-set bound is also not derived by the entropy proof.

Independent mathematical check of the framework reviewer’s counterexample: let X be uniform on F2^4, P an independent uniform secret permutation, C=P(X), and f_j(x)=x XOR (x_j e_0) for j=1,2,3. Expose F_j=P f_j P^-1. Each f_j is an involution and preserves the uniform law; compositions only toggle coordinate 0, so every realized orbit has size at most two. Yet the equality probes `[F_j(C) != C]` reveal x_j exactly. The equality transcript has eight equiprobable outcomes, so H(X|transcript)=1, whereas the blanket orbit bound would require at least 4−log2(2)=3 bits. C itself is uniform and independent of X after averaging over P. This confirms the operational failure while preserving the narrow support-entropy lemma. This check is a written derivation, not a Lean proof or external human review.

The same repair affects the product discussion in Chapter 7 and the joint-recovery claims in Chapter 10: distinguish latent labeled distributions from observable token distributions and state encoding/identifiability assumptions. It also affects Chapter 13's use of orbit leakage.

### 2. Reconcile Chapter 12 with the corrected retrieval research

[Chapter 12](/home/spinoza/github/trapdoor-computing-oai/monograph/book/chapters/ch12-gf2-retrieval.tex:45) currently states that native nonmember output is uniform on the stored-codeword span, then asserts zero ideal advantage for any number of adaptive queries. The preface and Chapter 14 repeat structural frequency hiding at zero per-query cost.

The newer studies distinguish global uniform-span assumptions, local-window reference laws, and actual implemented hashing. See [native-law validation](/home/spinoza/github/trapdoor-computing-oai/papers/canonical-prefix/research/native-law-validation.json) and [fixed-geometry validation](/home/spinoza/github/trapdoor-computing-oai/papers/canonical-prefix/research/fixed-geometry-validation.json). Their finite-population results do not establish future/adaptive-query privacy; fixed geometry can stabilize before/after laws without restoring uniformity.

The current successor is elsewhere: [November 7 candidate](/home/spinoza/github/bijou/lapidary/analysis/ribbon_leakage/publication/peerj_submission/audit_revision_20261107/candidate/manuscript.tex), titled *Codec-controlled retrieval: conditional output laws and fixed-build profile leakage*. Its [sampling-model table](/home/spinoza/github/bijou/lapidary/analysis/ribbon_leakage/publication/peerj_submission/audit_revision_20261107/candidate/sections/sampling_models.tex) explicitly separates these three models. Its [limitations](/home/spinoza/github/bijou/lapidary/analysis/ribbon_leakage/publication/peerj_submission/audit_revision_20261107/candidate/sections/limitations.tex) preserve an unresolved assignment-moment discrepancy and limit extrapolation. The [publication record](/home/spinoza/github/pubs/papers/codec-controlled-retrieval.yaml:72) explicitly withdraws the unsupported many-query hiding inference. The local June paper is historical, not the current authority. Repair the book against this successor and the audited finite studies, with exact version references.

### 3. Convert an internal synthesis into a self-contained scholarly edition

The [proof-location appendix](/home/spinoza/github/trapdoor-computing-oai/monograph/book/appendices/app-c-proof-locations.tex) is valuable, but several pointers lead to unpublished or superseded manuscripts. Freeze correct versions, distinguish proved results from hypotheses and failures, and reproduce one complete construction/example against pinned code. `monograph/notebooks/` and `monograph/papers/` contain no non-hidden files discovered by `rg --files`; the existence of an external library is not yet a monograph reproduction packet.

The bibliography contains established QIF and frequency-smoothing literature, but Chapter 14's claims that the field only recently adopted measured leakage, that every neighboring approach pays per query, and that particular research directions are unowned need precise matched comparisons or removal. An author-centered narrative is insufficient evidence of priority. Obtain specialist review after the corrections, plus a reader test of the tutorial.

Finally fix publication metadata: [copyright](/home/spinoza/github/trapdoor-computing-oai/monograph/book/frontmatter/copyright.tex:6) still says “not for distribution”; frontmatter uses a floating build date; README/CLAUDE contain scaffold-era descriptions; [CLAUDE](/home/spinoza/github/trapdoor-computing-oai/monograph/book/CLAUDE.md:60) incorrectly labels the Entropy Ratio paper as published at CSF. The actual [pubs record](/home/spinoza/github/pubs/papers/maximizing-confidentiality.yaml) records preparation for CSF, not acceptance. Add an explicit release date, license, AI-assistance statement, exact citations, and lifecycle record.

## Cited findings: DOI and registry audit

Method on 2026-11-11: read `research-records/PUBLISHING.md`; used the configured account's token only in an HTTPS Authorization header; issued read-only GET requests to `/api/deposit/depositions?size=100&page=n`. Pages returned **100, 45, 0** records. No credentials or unrelated deposition details were written to notes. Searched titles for the book title and trapdoor/opaque/cipher/Bernoulli variants. Parsed **23** `pubs/papers/*.yaml` records as YAML and searched central-index records/catalog plus monograph metadata. The CLI's unpaginated `list` would not have established this coverage.

No exact trapdoor-monograph deposit or dedicated local lifecycle record was found. `pubs/papers/maximizing-confidentiality.yaml` mentions monograph Part IV; Bernoulli records mention a **different** monograph. Current Zenodo records below were independently verified with **unauthenticated public record API GETs**, including titles, dates, resource types, and filenames; the web-reader's HTML route failed, but public JSON succeeded.

| Related record | Version DOI / date | What the record actually contains |
|---|---|---|
| Cipher Maps: A Unified Framework for Oblivious Function Approximation | [10.5281/zenodo.18371022](https://doi.org/10.5281/zenodo.18371022), 2026-01-26 | **Software**, `queelius/cipher_maps-v0.1.0.zip`; not a manuscript PDF |
| Algebraic Cipher Types: Confidentiality Trade-offs in Type Constructors over Trapdoor Computing | [10.5281/zenodo.20607285](https://doi.org/10.5281/zenodo.20607285), 2026-06-09 | Individual paper, `main.pdf` |
| Cipher Rekeying via Closures | [10.5281/zenodo.20607283](https://doi.org/10.5281/zenodo.20607283), 2026-06-09 | Individual paper, `main.pdf` |
| The Entropy Ratio: Quantitative Confidentiality for Trapdoor Computing | [10.5281/zenodo.20607278](https://doi.org/10.5281/zenodo.20607278), 2026-06-09 | Individual paper, `main.pdf` |
| The Bernoulli Model: A Probabilistic Framework for Data Structures and Types | [10.5281/zenodo.23531335](https://doi.org/10.5281/zenodo.23531335), 2026-10-21 | `bernoulli_data_type.pdf`, metadata type article; neither the trapdoor monograph nor proof of a DOI for the separate Bernoulli book |

Public verification endpoint pattern: `https://zenodo.org/api/records/<record-id>`. Deposit types are depositor metadata, not evidence of peer review. A DOI preserves a citation, not correctness or novelty.

## Inferences: publication routes

1. **SpringerBriefs in Computer Science — plausible after repair.** Its official scope includes concise research summaries, practical applications, contextual literature treatments, and core concepts; its stated length is **50–125 pages**, and unsolicited manuscripts are considered. The recorded 76-page book fits the format. A proposal should lead with the useful tutorial and audited boundaries. The advertised post-acceptance production interval is not review time or an acceptance promise. [Official series scope and proposal link](https://link.springer.com/series/10028).
2. **Foundations and Trends in Privacy and Security — a more substantial rewrite.** The publisher's editorial scope includes survey/tutorial articles on information flow, metrics, and privacy-preserving systems. This could suit an outward-looking synthesis of opaque computation and leakage models, but the present treatment of primarily the author's work is too narrow for that pitch. [Publisher editorial-scope PDF](https://nowpublishers.com/article/DownloadSummary/SEC-043). Current detailed submission eligibility, fees, and preprint terms were not verified; no assumption of an open call, fee waiver, invitation, or acceptance is warranted.

For a bounded side project, **corrected archival edition first is the more proportionate investment**, with a publisher proposal optional. If the corrections substantially reduce the unifying privacy claims, publish the useful definitions, constructions, and lessons as a carefully scoped research notebook/tutorial instead of retaining a grander thesis. Neither path requires novelty 4/5 or 5/5. Neither should ship the present conclusions unchanged.

## Coverage and remaining uncertainty

Inspected master/TOC, preface/copyright, bibliography, proof map, guidance, history, June reviews; substantive samples across all six parts (Chapters 1, 4, 7–14, with Chapter 3/other chapter structure inspected). No complete proof-by-proof audit, fresh book build, or external reader review was performed. The explicit orbit counterexample was independently checked algebraically. Novelty score reflects the current evidence and known inherited results, not a comprehensive new search of every theorem. DOI coverage is strong for the configured account and named local registries, bounded against differently titled records in other accounts/services. Publisher fit is editorial inference from verified scope, not a submission readiness verdict.
