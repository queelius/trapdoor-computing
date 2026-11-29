# Incremental corpus and provenance audit

October 15, 2026; research worktree baseline `8e5249e`. This is a bounded
provenance and substantive-reading increment, not a first-disclosure certificate
or an exhaustive review. The original checkout, historical sources, sibling
repositories and existing catalogs were read only. New artifacts are confined
to this report and `corpus/`.

The main finding is a precise separation: **the author's earlier work already
contains prefix acceptance regions, multiple codewords per output, asymmetric
loss, seed search, and task-aware encrypted retrieval. The inspected earlier
versions do not state the current pointwise canonicalization theorem.** The
theorem concerns a uniform linear source with distinct decoder leaves and freely
chosen canonical generators; the older constructions choose a hash seed subject
to fixed input/output constraints. Neither construction should be retrospectively
credited with the other's result.

The [structured catalog](corpus/catalog.json) records source URLs, visibility,
Git blobs, dates, SHA-256 hashes, inspected passages and reading depth.
[Local refresh](corpus/local-refresh.json) checked all **1,344** previously
inventoried files: **1,344 unchanged, zero changed, zero missing**. The selected
directory/suffix discovery pass found no additional primary source under those
same roots after excluding administrative files, binaries, editor state and
known byte mirrors. This does not exclude new material elsewhere. Four sibling
Bernoulli sources and the recovered public versions below expand actual reading
coverage without rewriting the old inventory.

## Dates and versions that can be defended

| Work / version | Evidence inspected | What the date establishes |
| --- | --- | --- |
| Encrypted-search thesis | [Public ProQuest PDF at pinned Git commit](https://github.com/queelius/encrypted_search_thesis/blob/0c6f5b552e70dc835144319776eceeb5ad42fff4/papers/alex_towell_cs_thesis_proquest.pdf); title page and ProQuest notice | Title page: September **2015**; ProQuest 1601582 says published 2015. The recovered PDF was added to this public repository in a commit dated January 25, 2026. The repository's current description still says 2014; that label is wrong for this document. |
| Towell–Fujinoki attack forecasting | [Crossref DOI record](https://api.crossref.org/works/10.1109/CLOUDCOM.2016.0066) | Published December 2016 at CloudCom; Crossref record created January 26, 2017. Correct DOI: **10.1109/CLOUDCOM.2016.0066**. The site's ICCCNT DOI returns Crossref 404. This resolves the previous audit's DOI ambiguity. |
| Historical archive sketches, 2019–2023 | [Prior historical audit](../reviews/2026-10-13-history.md), unchanged source hashes | Retains its selected nested Git dates. This pass does not upgrade those local dates into certified public release dates. |
| Entropy Maps original manuscript | [Rmd in public commit `7fb8d42`](https://github.com/queelius/bernoulli_data_type/blob/7fb8d42f84f8c513a55ac20a53f3fc9d964b3bfa/entropy-maps-paper/entropy-map.Rmd) | Git author/committer date February 19, **2024**; exact blob `1c13b36ab9fc4c09034a68ee6e273b728ef957b5` recovered. Its frontmatter says **2021-06-17**, while the blog says **2024-02-18**. These are metadata conflicts, not evidence that the source existed publicly in 2021. The historical object is publicly retrievable now; first push/public-visibility date was not established. |
| Three pre-2026 blog versions | Public Pages deployment [`820159a`](https://github.com/queelius/queelius.github.io/commit/820159a014b37da3c53f19220d6d5c26a18f5571), dated December 18, 2025 | Earliest path commits found for all three current URL paths. Its parent tree contains only README, CLAUDE and index files, so this path history supplies no 2021/2023/2024 snapshot. A deployment commit supports a dated preserved version, not an independently timestamped first disclosure. |
| Entropy Maps / Rank-Ordered Search / Boolean post, current | Public Pages commit [`66123bd`](https://github.com/queelius/queelius.github.io/commit/66123bd81149f6c37afb797e317c8cfabe2a6165), dated October 15, 2026 | Current HTML retains original dates 2024-02-18 / 2021-06-17 / 2023-06-17. Modified metadata is respectively **2026-07-08 / 2026-07-09 / 2026-07-08**. The Boolean date corrects the scope note's cached February 24 date. |
| Bernoulli operator chapter | Local files matching the private `queelius/bernoulli` remote tree; commit `c248d78`, June 8, 2026 | Existing private manuscript, not verified public prior work. Its matrix-composition and tensor-factorization formulations must not be presented as newly discovered results. |
| The Entropy Ratio | [Zenodo 20607278](https://zenodo.org/records/20607278) | Deposit record created June 9, 2026; publication_date is also June 9. Downloaded file matches Zenodo's MD5. This is a public deposited manuscript, not evidence of peer review. |
| Algebraic Cipher Types | [Zenodo 20607285](https://zenodo.org/records/20607285) | June 9, 2026 deposit; title differs from the site's older “Functorial Framework” label. Downloaded file checksum verified. |
| Cipher Rekeying via Closures | [Zenodo 20607283](https://zenodo.org/records/20607283) | June 9, 2026 deposit; PDF CreationDate is June 4 UTC. File creation and deposit dates are distinct; checksum verified. |

All raw captures and downloaded PDFs are hashed. None of the three deposited
PDF byte hashes matches a file in the old inventory, so they are preserved as
distinct versions, even where their text overlaps a local draft. Exact equality
of source and rendered PDF was never inferred. The current site and GitHub
Pages share canonical URLs and recognizable content, but the direct site
returned 503 to raw fetches, so **cross-domain byte identity is not asserted**.

## Passage-level overlap with the current paper

**Entropy-map precursor.** The original Rmd was read in full (286 lines,
including metadata). Lines 19–42 allow several prefix codes for one logical
output and assign their total uniform-hash mass to its target probability.
Lines 44–95 introduce loss asymmetry and a no-false-negative construction.
Lines 258–285 describe a global seed and then independent bucket seed searches.
These same concepts occur in the December 2025 and current blog snapshots;
the latter mainly rewrites the prose. This supplies an authentic precursor
for the *decoder acceptance-region viewpoint*, not the current linear-map
normal form or its sharp minimum-generator theorem.

The important mismatch is mathematical: the old text permits **multiple
leaves with one output label**, whereas the canonical-prefix theorem keeps
leaf identities distinct. In addition, `H(Y)` in the old entropy discussion
is not the theorem's fixed fair-coin cost
`k = -log2(min positive leaf mass)`. Expected stopping length, code storage,
seed-search work, and linear-source dimension are different objectives. The
2024 text's exact equality with Shannon entropy is not justified for arbitrary
finite prefix codes. The later private `entropy_maps.tex:89–110` turns it into
a theorem using that same unjustified equality. For example, a two-symbol
ordinary prefix code has expected length at least one, while
`H(1/3,2/3) < 1`; a finite fair-bit decoder cannot even realize probability
`1/3` exactly. An infinite exact sampler is a different model.

**Fixed constraints.** Selecting a hash seed that satisfies every training
pair is already in the original entropy-map algorithm. That is a constraint
problem, but it is not the Rado–Perfect representative-spanning problem and
does not prove canonical realization with prescribed labels. The present
paper should retain its fixed-label counterexample and avoid reading its
free-label normal form into the older construction.

**Boolean post.** The December 2025 and current versions both discuss marginal
uniformity versus unigram/bigram correlations. Both also retain the incorrect
inverse-probability prescription for representation counts; the local
foundation's correction must not be backdated into either page. The exact
AND/OR operations on encoded bit strings must not be confused with a
collision-free homomorphism of original sets. The old proof's broad
intersection-preservation assertion is not usable as a composition premise.

**Composition.** The newly read private Bernoulli sources are more precise
than the repository-level slogan. `composition_new.tex:39–70,120–166`
requires independent stages whose positive outputs are either correct or
`Nothing`, with `Nothing` absorbing. The operator chapter
`maps-as-stochastic-matrices.tex:92–138` gives channel multiplication and
explicitly limits `1-prod(1-eta_i)` to a one-sided specialization.
`sets-as-tensored-channels.tex:90–158` ties tensor factorization to the
per-element independence assumption. These are reusable local formulations
and standard mathematics; a future contract contribution would need to
handle transported representatives, shared artifacts or histories beyond
those premises.

## Recovered research leads, with earlier credit preserved

1. **Hybrid task-aware storage has a published thesis precursor.** Thesis
   printed pp. 29–30 (PDF pp. 39–40) proposes exact short pairwise distances
   up to a threshold and approximate-location fallback beyond it, plus a
   phrase filter using distance constraints. Printed p. 91 (PDF p. 101)
   proposes jointly tuning ranking parameters, location uncertainty and FPR
   against rank agreement. A bounded new question is whether a concrete
   codec's *measured* output law improves that hybrid frontier after charging
   fallback cost and visible scores. The hybrid idea and rank-based tuning
   themselves are already in the 2015 work.

2. **Repeated-query analysis must respect the old cache model.** Thesis
   printed p. 87 (PDF p. 97) says an LRU cache was omitted from experiments
   to stabilize latency but would be used in practice, and the CSP can cache
   without permission. Thus a fresh independent-noise model is not a faithful
   default for a fixed store and repeated queries. Reusing the native fixed
   artifact experiments to test a declared history observer is a meaningful
   extension; renaming channel composition is not.

3. **Exact sampling needs an explicit cost and label model.** The 2024 source
   provides multiple acceptance prefixes and loss-sensitive coding. The
   useful next comparison is among finite linear generators, finite prefix
   decision trees, and variable-length exact samplers under the *same logical
   outputs and representation restrictions*. The current leaf-level theorem
   is a baseline. This audit proposes no new sampler and makes no priority
   claim against the classical exact-sampling literature.

4. **Public examples should be tested against private clarified premises.**
   The private Maybe-type and matrix formulations identify conditions a
   compiler or construction law can actually check. A candidate that merely
   republishes the product formula has neither a new result nor a correct
   unrestricted interpretation. A representation-contract direction should
   cite these local precursors internally and compare its precise new claim
   against external literature separately.

The thesis's “MAP” is explicitly an average of top-prefix rank overlaps
(printed p. 33), not automatically conventional relevance-based average
precision. Its figures on printed pp. 55–56 and 72–73 supply historical
experimental claims and parameters; no curves were digitized and no experiment
was rerun here. The later ranking post adds a list of quantization,
perturbation, truncation and aggregation examples; that exact list is absent
from the preserved 2025 version and cannot be attributed to 2021 from its header.

## Deposited claims and publication cautions

This pass extends provenance, not the previous correctness verdicts. It
confirms that several questioned claims are present in **public deposited
versions**, not merely private drafts:

- Entropy Ratio, PDF pp. 6, 11–12: the observable-entropy interpretation,
  mutual-information equality under shared encodings, and a latent joint-law
  recovery claim. The [distribution review](../reviews/2026-10-13-distribution.md)
  already explains why marginal entropy, surjective decoding and shared
  randomness do not establish the advertised privacy conclusions.
- Algebraic Cipher Types, PDF pp. 6, 10–11: using marginal uniformity to
  motivate tag hiding, and turning a per-start orbit size into an active-view
  entropy bound. The [types review](../reviews/2026-10-13-types.md) records
  the necessary distinctions and counterexamples.
- Cipher Rekeying, PDF pp. 5–8: representative-preserving rekeying,
  `O(|X|)` entries while admitting multiplicity factors, approximate
  naturality, and a chain entropy bound inherited from orbit counting.
  The earlier type audit's average-error transport and view-model objections
  therefore also apply to a deposited version.

For the canonical-prefix paper, cite the author's older source for the
construction motivation if that motivation is added, with its pinned version
and date caveat. Do not cite any of the questioned confidentiality statements
as premises for the normal-form theorem. Existing public dissemination should
remain in the author review record; this audit does not infer journal
submission or peer-review status from a research-hub label.

## Remaining gaps and next refresh

The structured catalog distinguishes *new to this audit*, *revised version*,
*unchanged baseline*, *unread* and *blocked route*. No source is called new
merely because it was discovered today. The original 2023 Boolean-post source,
the original 2021 ranking-post version, historical public push times, release
events or independent web-archive timestamps remain unresolved. The public
legacy entropy repository has no GitHub releases in the checked collection.
The source Hugo repository is private; source Git dates alone would not settle
public availability anyway.

The moved thesis repository includes journal follow-ups, search implementation
and other PDFs that remain unread. Much of the old inventory remains at its
previous selective depth. The refreshed repository discovery list is a list of
leads, not a claim to have read those repositories. Direct metafunctor URLs
returned 503; the archived `cs_thesis` repository link returned 404; current
public mirrors resolved the selected content. No credentials or unrelated
private documents were captured.

At the next active research checkpoint, use the
[restartable refresh procedure](corpus/README.md). Re-fetch changed URLs and
paths, compare exact hashes, and read unchanged sources again only when a new
hypothesis makes a specified passage relevant. Before finalizing novelty or
publication statements, recheck DOI metadata and version history. No scheduled
crawl or background automation was installed.
