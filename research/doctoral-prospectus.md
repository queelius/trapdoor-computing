# Doctoral research prospectus: constrained representations for encoded computation

Alexander Richard Towell — working prospectus, October 14, 2026.

## Assessment

This corpus supports a plausible doctoral research program, with a narrower
claim than a new foundation for confidential computation. The strongest thread
connects decoder geometry, finite construction constraints and what a specified
observer can infer. The present audit has found useful conditional results and
concrete errors, but has **not established historical novelty for a foundational
theorem**. Committee discussion should start from that distinction.

The most promising existing work is the codec-controlled retrieval analysis.
The historical sources also contain substantive precursors: representation-aware
computation, workload-dependent query materialization, task-specific ranking
loss, and explicit awareness of stream correlation. Some of this material was
already public in the 2015 thesis, 2016 paper and later blog posts. It must not
all be presented as newly discovered unpublished work.

## Central research question

**Which representation and construction constraints permit useful, verifiable
tradeoffs between computation cost, correctness and observer-specific inference?**

The candidate thesis is that explicit contracts for decoder regions, permitted
representatives, input laws and observations enable sharper design decisions
than marginal entropy, average error or unqualified composition summaries.
Established probability, coding theory and quantitative information flow supply
the foundations. The research contribution must lie in a proved constrained
result, a useful construction or a demonstrably better analysis method.

## Evidence base and coverage

The [coverage map](coverage.md) inventories 1,344 selected files, 1,186 distinct
byte contents and 48 structural families. Every family has representative source
reading; this does not mean every file or alternate version was read. All major
paper families, four foundation essays, fourteen monograph chapters, current
code interfaces and thirteen archive families are represented. Exact-byte
duplicates are recorded; near-duplicates and PDF/source equivalence remain
explicit gaps.

The [audited ledger](contribution-ledger.md) tracks 87 claims after the fixed-geometry
follow-up, separating prior
art, local results, invalid/underspecified claims, unresolved novelty candidates
and proposed extensions. The [source catalog](sources.json) has 88 records with
inspection depth, including three author-publication/provenance records. Searches
include primary work through 2026 but are targeted, not an exhaustive priority
review. The [validation record](VALIDATION.md) gives exact commands, result hashes,
test/coverage totals and independent review boundaries. The subsequent
[fixed-label validation](FIXED-LABEL-VALIDATION.md) records the expanded study;
[deletion-design validation](DELETION-DESIGN-VALIDATION.md) records the
optimizer and coding reductions. The [native-law validation](NATIVE-LAW-VALIDATION.md) adds actual logical rebuilds
and complete finite query laws. The latest [fixed-geometry validation](FIXED-GEOMETRY-VALIDATION.md)
adds prospective coupled certificates, matched costs and independent reviews.

## Three selected directions

| Priority | Direction | Current evidence | Contribution gate |
| --- | --- | --- | --- |
| 1 | [Constrained decoder laws and deletion severity](dossiers/codec-construction.md) | Known coding reductions; native counterexamples; useful fixed-family coupled certificates | A further structural or algorithmic contribution beyond shared exact Fourier evaluation; current fixed-geometry gate is complete |
| 2 | [Observer-aware acceptance allocation](dossiers/observer-design.md) | Corrected Bayes objective, exact finite optimizer/frontiers and private-decoder countermodels | Useful constrained algorithm or measured construction/risk tradeoff beyond standard resource allocation |
| 3 | [Contract-aware compilation](dossiers/contract-compiler.md) | Exact rewrite, transported-error and inactive-noise counterexamples; close compiler comparisons | Sound checker/planner with a new guarantee or capability; currently a proposal |

The first two have been investigated with derivations, counterexample search and
reproducible code. The third is deliberately bounded by the contracts those
studies expose. These are connected directions, not a commitment to three
independent dissertations or publication counts.

Their construction families still need a concrete bridge. The geometry study
uses distinct prefix leaves; the allocation study permits arbitrary finite
regions. A bounded common model can retain a prefix leaf identity and then map
leaves to semantic labels, allowing unions of leaves per label. Fine-leaf law
preservation implies preservation after that deterministic grouping, but a
single canonical representative per grouped label need not suffice. Select and
benchmark one such shared family before treating the two pilots as a unified
construction result. Generic arbitrary-region capability does not transfer to
the current single-prefix codec.

## Results that change the research plan

**A constructive lemma closes an easier codec question.** Every law produced by
a uniform subspace and a complete binary prefix decoder can be realized by
canonical leaf generators when stored labels are freely selectable. A
decoded-length filtration supplies the proof; the minimum generator count is
determined by the smallest positive class mass. This is newly derived during
the audit, not a theorem silently attributed to the earlier manuscripts.
Independent mathematical review accepts it with distinct leaf identities and
the stated freedom to change labels. Priority is unresolved and the proof is
elementary. The proposed free-label canonical feasibility gap is therefore
discarded. The fixed-label follow-up also characterizes full-tail feasibility
for a known realizable law using Rado–Perfect selection and one rank inequality
per stored depth. This conditional decision problem is now solved within the
model; arbitrary-target inverse realization and restricted representative design
remain separate questions.

**Preserving a law and controlling its loss are different tasks.** Under row
deletion, exact prefix-law preservation reduces to the deepest-hit projection,
so the first law-changing deletion threshold is ordinary code distance/cogirth.
Positive loss magnitude still depends on which affine leaves disappear. The
follow-up checked 3,293,320 codec/store pairs and 42,107,579 feasibility cases.
It found a restricted-policy Pareto tradeoff between one and two deletions, and
a counterexample where rank-preserving candidate compression worsens optimal
one-deletion loss from zero to one quarter. These are useful design constraints;
they do not establish a novel general optimizer. Fixed-subspace and law-only
optimization have different feasible sets and are reported separately.

**The deletion-design follow-up narrows the remaining question.** Exact
subspace occupancy cuts and a capped-multiplicity DP solve explicit-slot design
at fixed required rank, with severe exponential rank dependence. A polynomial
comb construction imports binary minimum-distance hardness for fixed-store
zero-loss verification. The equal-depth and repeated-coarse-label families
reduce to generalized-weight objectives. In an asymmetric comb, even identical
complete rank-loss curves can conceal different severity. Across 124 selected
cases and 1,548,192 deletion subsets, independent methods agree; 46 case/budget
pairs have ambiguous distance-optimal ties, but none shows TV improvement over
the best distance-optimal store. The [dossier](dossiers/deletion-design.md)
retains that negative comparison. Correctness is supported; historical novelty
and a practically superior algorithm remain unestablished.

**Native rebuilding needs a separate probability contract.** The earlier
physical-compaction counterexample is now supplemented by **266 actual emitted
artifacts**, with 260 indexed deletion comparisons on a fixed 65,536-key
nonmember universe. Every ideal span loss is zero, yet decoded native changes
reach about 0.417 on a short fixture and 0.256 on a concentrated fixture.
Actual laws remain within 0.009 of the fair-tail local-window reference across
the study, identifying geometry as a major obstruction to global uniformity.
No physical erasure interpretation is needed for these rebuild findings.

The [native-law dossier](dossiers/native-law-deletion.md) supplies reviewed raw
and decoder-specific certificates from actual exposed parity masks. These are
specializations of standard Fourier and TV tools. In the two diffuse fixtures,
exhaustive deviations certify every deletion within 0.056 of the ideal decoded
prediction; the structural certificates give worst uncertainties about 0.129
and 0.132. Each narrowly misses the predeclared 1/8 target on two of 64 deletions.
The target failure is certificate slack there, not observed failure of the actual
1/8 bound. The current analysis measures query parities exhaustively and is not
yet an efficient predictive construction theorem. Failed empty rebuilds are
recorded explicitly, and no build-average or all-keys conclusion is claimed.

**Fixed geometry supports stability without restoring uniformity.** The
[matched control](dossiers/fixed-geometry.md) rebuilds the same four long fixtures
at fixed 192 cells. All 516 requested original/default/control states succeed
without retries. Coupled decoder certificate B, saved before output enumeration,
certifies all 256 fixed controls within the unchanged 1/8 target. Its worst bound
is about 0.06365; actual prediction error is at most 0.02228. The separate-artifact
certificate A certifies none of these controls. In contrast, all 128 default
concentrated deletions actually violate the target.

This is a useful finite **difference contract**, not an individual uniform-law
guarantee: concentrated control laws remain roughly 0.44 from uniform in raw TV.
Their shared bias cancels when comparing deletions. The successful zero-free
builder also has a reviewed deletion invariant: removing t equations changes
words along at most t freed-pivot directions. A nested-system counterexample
shows that this rank condition and fixed geometry alone permit TV change one.

The computational gate did not survive matched comparison. B and exact Fourier
need the same 57,781 nonzero parity masks on the two fixed mappers. Measured warm
costs for the same 256 deletions are about 14.55 s for B, 4.77 s for exact Fourier
and 0.861 s for native lookup/aggregation, before B's preprocessing. These are
implementation-specific measurements, not a complexity lower bound. The theorem
uses established Fourier and linear-algebra ingredients; no foundational novelty
or faster evaluator is established. The bounded study and independent full
validation are complete. Further work on this line needs a specific new
mechanism, not a larger search over the same certificate.

**Optimizing a designated attack can optimize the wrong quantity.** A codec can
make the manuscript's coincidence classifier almost no better than chance while
a Bayes observer remains about 99.5% accurate under the same declared tuple
observations. The unconstrained correction reduces to standard majorization.
Finite positive regions and a build-success constraint produce a different
frontier, demonstrated by exact enumeration. The next research step needs
construction costs and a competitive algorithm, not another entropy proxy.

**Observed ciphertext distributions need not identify latent distributions.**
The same public maps and token histories can correspond to different private
decoder partitions, with latent mutual information zero or one. Moreover, the
existing realized-recovery benchmark uses trusted seeds and decoding. It
supports decoded sampling behavior, not its advertised untrusted attack. Future
inference experiments must state their target modulo symmetries and expose only
the declared adversary inputs.

**Broad framework guarantees need revision.** Totality alone does not hide
membership or make invalid inactive branches safe. Average correctness need not
survive a changed representation law. Orbit cardinality is not a general entropy
bound, and the current security-tuple composition claim is unsupported. These
negative results motivate explicit contracts; they rule out using the current
rhetoric as a proved security foundation.

## Method and framework boundary

For each claim, fix the probability space, secret, observer, construction choices,
decoder, correctness target and resource budget. Distinguish fixed artifacts
from averages over builds, and ideal uniform-span laws from native query laws.
Use exact finite oracles to falsify proposed general statements, then prove the
surviving hypotheses and test scaling with matched controls. Compare the closest
primary results under the same assumptions. A failed conjecture is retained with
its witness; an elementary specialization is credited as such.

Keep the existing finite framework as shared infrastructure. The new studies
remain standalone because no new production abstraction was necessary. Extract
reusable representation/observation contracts only after two studies need the
same structure. Framework growth, demonstrations and code coverage are not
substitutes for scientific contribution. Internal independent reviews are saved;
they are not external peer review or novelty certification.

## Prioritized bounded next goals

1. **Connect the allocation pilot to construction.** This is the next bounded
   execution priority; codec theory remains the program's corpus anchor. Implement
   one finite range-codec family, measure genuine build/space costs and exact
   Bayes risk, and compare uniform, proportional, continuous and standard discrete
   optimization baselines on the same feasible set. State observer access and
   include dependence, successful-build conditioning and private-decoder limits.
   Finish with an exact small oracle and a reproducible tradeoff, or reduce the
   proposal to established optimization. The [paste-ready goal](next-goal.md)
   records the scope and stop conditions.
2. **Gate further native theory on a concrete mechanism.** The fixed-geometry
   control now succeeds as a finite certificate and fails as a faster evaluator.
   Pursue a broader structural guarantee only if specified query laws or update
   geometry can reduce the parity work beyond exact evaluation. Otherwise retain
   the current result as a construction/difference contract. Do not infer a
   universal impossibility from this implementation's negative timing result.
3. **Choose a justified synthesis or compiler target from those results.** A
   positive-severity family with nontrivial affine choices needs a useful gap
   against matched coding/optimization baselines. Alternatively test the six-node
   compiler legality oracle on validated representation and noise contracts.
   Keep unpromised inverse realization separate; broad optimizers and framework
   expansion wait for evidence of need.

Each goal is reviewable independently. A later application study can recover the
historical phrase semantic-error floor or rank-loss objective without diverting
the core program. Adaptive retuning, forecasting, general closures and large
workload planners remain a backlog, not additional active directions.

## Remaining gaps and readiness

Novelty for the constrained targets needs focused backward/forward citation
review and advisor feedback. Native contracts beyond the measured
finite families, optimized same-language competitors and large-scale construction costs
have not yet been established. Many
notebooks, alternate versions and historical empirical tables remain unread or
unreproduced; the coverage map identifies the boundary. Manuscript corrections
are documented rather than silently applied to the preserved sources.

This prospectus is ready for technical review as an evidence-backed research
plan. It is not yet a claim of a completed dissertation contribution. The useful
next commitment is one narrow result with a matched baseline, an independent
proof/code review and an explicit stop condition.
