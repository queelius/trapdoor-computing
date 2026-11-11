# Related work and contribution assessment

The latest focused reviews are [fixed-label feasibility](reviews/2026-10-13-fixed-label-prior-art.md)
and [decoder-aware deletion design](reviews/2026-10-13-deletion-design-prior-art.md).
The latter checks Bentert et al., selected references and 2026 subsequent work,
matched binary coding reductions, unequal protection and decoder-sensitive loss.
The current catalog contains 83 records; the comparisons below preserve the
earlier broad research context and do not imply that all sources were read fully.

The initial search finds substantial overlap with quantitative information flow,
homophonic coding, opaque algebra, static retrieval, and encrypted-data leakage.
The broad idea of computing with hidden representations is established. A
credible contribution must specify which construction, observation model, bound,
algorithm, or empirical result goes beyond its closest comparison.

## Closest comparisons

| Local idea | Closest inspected work | Assessment and remaining distinction |
| --- | --- | --- |
| Exact posterior guessing and finite channels | [Smith 2009](https://cs.au.dk/~askarov/lbs-course/2017/reading/fossacs09.pdf) | Established metric and partition-channel analysis. Reusing it consistently across concrete backends is framework engineering. |
| Hidden key/world mixtures | [Alvim et al. 2018](https://arxiv.org/abs/1803.10042) | Hidden versus visible channel choice is established. World-dependent input laws still require the actual joint distribution. |
| Marginals versus joint observations | [Kawamoto et al. 2017](https://arxiv.org/abs/1611.00455) | Joint disclosure from individually private observations is known. Concrete artifact/codec instances provide validation cases. |
| Multiplicity proportional to input probability | [Jendal, Kuhn and Massey](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI316.pdf); [Lacharité and Paterson](https://eprint.iacr.org/2017/1068) | Homophonic allocation and modern frequency smoothing precede this repository. Possible added value is constrained allocation under public computation and real construction laws. |
| Computation over opaque meanings | [Maurer 2005](https://crypto.ethz.ch/publications/files/Maurer05.pdf); [Free-XOR](https://encrypto.de/papers/KS08XOR.pdf) | Abstract operation interfaces and efficient encoded gates are established. Compare permitted observations, reuse, noise and recovery; do not equate the security models. |
| Public structure reveals labels up to symmetry | [Hay et al. 2008](https://people.cs.umass.edu/~miklau/assets/pubs/vldb2008/hay08resisting.pdf); [Borovik and Yalçınkaya 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7340930/) | Automorphic ambiguity and algebra reconstruction are close prior art. A useful specialization would handle typed artifacts, shared codec families, metadata and weighted posteriors explicitly. |
| Compact retrieval and programmable rejection | [Ribbon 2026](https://publikationen.bibliothek.kit.edu/1000191446/177619178); [Bloomier filters](https://arxiv.org/pdf/0807.0928) | Retrieval and acceptance-region techniques are established. Determine the actual fixed-artifact output law rather than infer it from member correctness. |
| Random-band linear storage with hiding | [RB-OKVS 2023](https://www.usenix.org/system/files/usenixsecurity23-bienstock.pdf) | Particularly close construction. Random programmed values, randomized free variables and hash assumptions differ from the native pinned retrieval implementation. |
| Dual-distance and parity diagnostics | [Cameron et al.](https://arxiv.org/pdf/1510.01509); [Naor and Naor](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf) | Standard coding/Fourier tools. A claim about native outputs must establish the required distribution, not only its support. |
| Adaptive histories and hidden state | [Boreale and Pampaloni](https://arxiv.org/html/1507.05766); [McIver et al.](https://arxiv.org/pdf/1102.0333) | Finite adaptive channels and compositional hidden-state semantics are established. The open integration task is a sound correspondence with actual artifact transitions. |
| Refresh and query-history inference | [Cash et al.](https://www.cs.lewisu.edu/~perryjn/ccs15.pdf); [Xu et al.](https://arxiv.org/html/2309.04697v2); [Lehmann and Tackmann](https://eprint.iacr.org/2018/118) | Repeated observations, auxiliary knowledge and epoch updates have extensive prior art. Evaluate explicit linkage/inference tasks; fresh tokens alone do not establish temporal privacy. |
| Error propagation as joint kernels | [Kozen 1981](https://www.cs.cornell.edu/~kozen/Papers/ProbSem.pdf) | Structural probability composition is foundational. A potential contribution is deriving and soundly compressing kernels for concrete constructions. |
| Graded codec projections and attainable masses | [Barg and Purkayastha](https://arxiv.org/pdf/cs/0702033); [Gluesing-Luerssen](https://arxiv.org/pdf/1304.1207) | Ordered projection uniformity and partition enumerators are established. Operational synthesis under actual codec/store constraints remains a specific candidate problem. |
| Rank-loss robustness across projections | [DiPasquale et al.](https://arxiv.org/pdf/2406.13658); [Martínez-Peñas and Matsumoto](https://arxiv.org/pdf/1612.01888) | Cogirth, generalized weights and nested-code profiles precede this work. A coupled objective involving all class hit conditions needs a separate reduction audit. |
| Leakage-preserving reduction and typed refinement | [McIver et al. 2014](https://trustworthy.systems/publications/nicta_full_text/7522.pdf); [Chen et al. 2025](https://arxiv.org/html/2506.08437v1) | Reduced channels and sound hidden-state datatype simulations are close general precedents. An artifact-specific tractable abstraction needs a substantive new result. |
| Executable QIF and exact analysis tools | [Kuifje](https://www.cs.ox.ac.uk/people/jeremy.gibbons/publications/kuifje.pdf); [libqif](https://github.com/chatziko/libqif); [Storm](https://doi.org/10.1007/s10009-021-00633-z) | Program-to-hyperdistribution semantics, rational channel analysis and probabilistic state reduction already exist. Benchmark end-to-end artifact translation and analysis, not metrics alone. |

The [source catalog](sources.json) contains author/year metadata, DOI when
verified, the inspected sections, and limitations. It also includes XOR/binary
fuse filters, OKVS foundations, file-injection attacks, and forward/backward
private search definitions for the individual track comparisons.

## What deserves further novelty investigation

**Operational codec design is the strongest anchor in the unpublished theory.**
The graded mass and cogirth results apply standard algebra to a coherent retrieval
problem. Stronger targets are efficient target-law synthesis with constrained
representatives and whole-distribution robustness under common deletions.
The present realizable-set theorem parametrizes subspaces; it does not solve
those algorithmic problems. The [novelty assessment](novelty-assessment.md)
separates existing results from proposed extensions.

**Construction-specific ribbon laws are an immediate experimental candidate.**
The current manuscript already posits its uniform-span model and explains why
uniform band coefficients do not imply it. A new contribution would identify
useful necessary/sufficient conditions, tighter deviations tied to actual window
geometry, or reproducible counterexamples separating fixed artifacts from
random-build guarantees. The affine-window lemma in the theory notes is a
standard tool toward that target, not itself a novelty claim.

**Artifact-aware representation contracts are a second candidate.** The single
table fiber-size characterization is an elementary symmetry specialization. A
stronger result would characterize a family of typed public operations, shared
and homophonic codecs, representation metadata, and repeated queries, then prove
agreement with concrete executions. It needs comparison with graph/algebra
reconstruction before any claim of being the first such framework.

**Scalable joint correctness and observation analysis is longer-term work.**
A structure-derived abstraction could make the finite oracle useful at larger
scales. General preservation principles have close prior art in QIF refinement
and partially observable datatype simulation. The candidate contribution needs
tractable conditions exploiting a specified construction family and a measured
advantage over existing tools. Approximate bisimulation, belief-state reduction
and symbolic QIF still require a focused comparison once the abstraction is
precise. No such new abstraction has yet been implemented or proved here.

**The current framework is an integration contribution.** It combines nominal
representations, explicit trusted recovery, real retrieval backends and exact
observation experiments. Utility can be evaluated through reproducible findings,
backend portability and claim failures caught. Combining established components
does not by itself establish mathematical or cryptographic novelty.

## Comparisons that require care

Keep three spans distinct: member query-row span, physical solution-word span,
and a codec projection of output words. Also distinguish a fixed artifact/query
distribution from randomness over programmed values, construction choices or
keys. Matching the word "uniform" across different spaces is insufficient.

The literature's homogeneous Ribbon filter solves a zero-right-hand-side system
with random free variables. The local retrieval header uses that adjective for
a construction programming nonzero values with zero free variables. The
terminology does not make their probability models interchangeable.

The NOT limitation belongs to a specific representation/operation construction.
Free-XOR's label interpretation provides a reason to audit universal statements
that NOT must be approximate. Similarly, graph type compatibility is an honest
composition contract; it does not restrict every byte query available to an
untrusted evaluator.

These comparisons retain the repository's vocabulary and research objectives.
They do not import ORAM, FHE or searchable-encryption guarantees into cipher maps.

## Search scope and remaining work

Search date: **October 13, 2026**. This was a targeted first pass using primary
papers, author/institution copies and proceedings records. Search families
included quantitative information flow and hidden channel choice; homophonic
frequency smoothing; public algebra and automorphisms; Ribbon/Bloomier/OKVS;
adaptive leakage, query recovery and ciphertext updates; ordered codes,
partition enumerators and generalized weights; QIF refinement, hidden-state
simulation and existing analysis tools. Closest citations were followed where
they sharpened a comparison. This is not a systematic review.

Reading was selective at the section/theorem level. The OKVS 2021 and updatable
encryption records were checked through abstracts/metadata rather than full
proofs; frequency-smoothing inspection was partial. No external implementation
or published benchmark was reproduced in this pass. Source records state these
limits instead of treating all citations as equally verified.

Before drafting a novelty statement, complete backward and forward citation
searches for its nearest results, inspect their assumptions and proof scope, and
write the exact difference in a comparison table. For state compression and
general multi-table symmetry, additional literature coverage is a prerequisite.
Absence of a matching title or search hit is not evidence of novelty.


## Fixed-geometry follow-up comparison

The [October 13 focused review](reviews/2026-10-13-fixed-geometry-prior-art.md)
compares Ribbon scalar products, Naor–Naor parity bounds, standard affine Fourier
indicators, bit slicing and signed aggregation. The source catalog now has 88
records with retained inspection boundaries. Four new records cover Biham,
Serre–Püschel, Carlet and differential dataflow; repeated inspections reuse IDs.
The matched native control yields useful coupled certificates but no measured
advantage over exact Fourier or native evaluation. This is a finite application
of established methods, not evidence of historical priority from absent search
hits. The [dossier](dossiers/fixed-geometry.md) states the tested contribution gate.

## Construction-aware allocation follow-up, October 14

The [focused primary review](reviews/2026-10-14-allocation-prior-art.md) compares
homophonic allocation, exact Bayes vulnerability, constrained channel design,
finite multiple-choice resource allocation, and actual seed-search accounting.
The source catalog now has **94 records**; six additions and six dated
reinspections preserve the earlier inspection history.

[Optimal channel design](https://pmc.ncbi.nlm.nih.gov/articles/PMC7513200/)
already treats vulnerability under utility constraints. The inspected finite
multiple-choice methods supply a close generic optimization baseline; the local
binary six-candidate result specializes elementary log-concavity and convexity.
[Seed Search Encoding](https://drops.dagstuhl.de/storage/00lipics/lipics-vol351-esa2025/html/LIPIcs.ESA.2025.109/LIPIcs.ESA.2025.109.html)
provides a particularly close prior account of probabilistic seed-search costs.
These overlap claims do not substitute ideal independent outputs for this
experiment's actual successful-seed bank.

The retained author's evaluator dates to the 2022 repository history. The live
[entropy-map article](https://queelius.github.io/post/entropy-map/) carries a
2024 date and later 2026 updates; the review does not backdate every current
passage. FNV and SplitMix sources establish implementation provenance and their
noncryptographic boundary, not a random-oracle assumption. Native reproduction
validates the finite arithmetic, not historical priority.

The [result dossier](dossiers/construction-aware-allocation.md) supports a bounded
tradeoff but no 1/64 gain over the best other matched allocation baseline and no
demonstrated practical efficiency advantage. Broader native applications and
compiler contracts need their own closest-result comparisons. Missing a literal
matching hash/decoder example in the reviewed literature is not novelty evidence.
