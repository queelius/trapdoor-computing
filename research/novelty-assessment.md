# Unpublished work: novelty assessment

> Baseline planning record. The broader October 13 audit is consolidated in the
> [doctoral prospectus](doctoral-prospectus.md), [coverage map](coverage.md) and
> [audited ledger](contribution-ledger.md). The canonical-realization lemma closes
> the unrestricted free-label gap. The [fixed-label follow-up](dossiers/codec-construction.md)
> also resolves full-tail feasibility conditional on target-law realizability and
> reduces exact law-preservation thresholds to code distance. Restricted positive
> deletion severity, unpromised inverse realization and native laws remain separate.
> The latest [deletion-design dossier](dossiers/deletion-design.md) adds reviewed
> subspace cuts and a small-rank exact algorithm, reduces two families to coding
> theory, and finds a native-law mismatch. Correctness is supported; historical
> novelty and a practical advantage over matched baselines remain unestablished.
> The subsequent [native-law dossier](dossiers/native-law-deletion.md) verifies
> conditional Fourier certificates and genuine logical-rebuild counterexamples.
> The general tools are prior art; the finite native findings do not establish
> a new foundational theorem or a predictive algorithm. The
> [fixed-geometry control](dossiers/fixed-geometry.md) now supplies a useful finite
> difference certificate for all 256 controls, but matched exact evaluation is
> faster and exposes the same parity-mask union. Its ingredients reduce to known
> Fourier and linear-algebra tools; historical novelty remains unestablished.
> The [native allocation study](dossiers/construction-aware-allocation.md) now
> supports a bounded construction/risk tradeoff. Three of six gains over repaired
> uniform reach 1/64, but none over the strongest other baseline does. Generic
> ideal allocation reduces to established resource optimization, and the native
> oracle has no demonstrated practical efficiency advantage. The next bounded
> research option tests transported-law compiler contracts against existing planners.
> The user subsequently prioritized [one peer-reviewed side-project paper](publication-triage.md)
> from existing evidence; the broader research agenda is optional backlog.


**Assessment date: October 13, 2026.** There are credible candidates for a
research contribution, especially in codec-controlled retrieval. This review
has not established a new foundational theorem or priority over the literature.
The strongest existing material is an application-specific theory connecting
decoder geometry, linear retrieval, attainable distributions and robustness.
Its elementary ingredients should be credited as such; a useful application or
unifying framework can still be a contribution without new underlying algebra.

This assessment distinguishes results already in the manuscripts from proposed
extensions. It is a focused comparison of the strongest candidates, not a
certificate that every unpublished result has been exhaustively searched.

## What is already present

The [codec manuscript](../papers/codec-controlled-retrieval/paper/codec_retrieval.tex)
contains a coherent sequence: span containment, decoder-class masses under a
uniform-span model, balanced and graded cases, realizability, deletion robustness,
and boundaries of representative randomization. That connection is the most
concrete candidate contribution found in the existing work.

| Existing result | Closest established ingredient | Current judgment |
| --- | --- | --- |
| Balanced rank threshold (`thm:threshold`) | Uniform linear images and quotient surjectivity | Useful retrieval specialization; not a new rank principle or probabilistic phase transition |
| Unequal-prefix mass formula (`thm:graded`) | Coset counting and nested projection ranks | Valid application of standard algebra; the labeled decoder interpretation may be useful |
| Realizable laws (`thm:realizable`) | Parametrization by projected subspaces | An existence characterization, not yet an efficient target-law decision or synthesis method |
| Per-rung deletion budgets (`thm:cogirth-graded`) | Cogirth and generalized Hamming weights | Transports known rank-loss invariants through the decoder; coupled whole-law optimization remains open |
| Full-support representative invariance (`thm:randenc`) | Intersection dimension inequality plus a complete affine partition | A clean corollary with a shorter, more general proof; not strong evidence of foundational novelty |
| Saturation counterexample (correction 8) | Dependence of projected span on representative choices | A useful boundary finding correcting a substantive local claim; external priority unresolved |

Ordered codes and orthogonal arrays already study prefix projection uniformity;
generalized weights already characterize multi-dimensional rank-loss costs.
These are close precedents, although the inspected statements do not themselves
solve the particular codec design problem. [Barg and Purkayastha](https://arxiv.org/pdf/cs/0702033),
[DiPasquale et al.](https://arxiv.org/pdf/2406.13658)

Partition enumerators also provide an established language for counting a code's
intersection with decoder regions. A new name for that count would add little;
an operational result exploiting the particular partition could add substantially
more. [Gluesing-Luerssen](https://arxiv.org/pdf/1304.1207)

## Strongest directions to pursue

### 1. Operational distribution synthesis

Ask: given a prefix codec, target dyadic probabilities, permitted stored classes
and representatives, and a storage budget, can a realizing store be constructed?
Canonical representatives, freely chosen representatives and a fixed native
builder define different problems.

The follow-up now gives a complete full-tail fixed-label criterion when the law
is known realizable. Supplied-subspace selection is established Rado–Perfect
selection; nested prefix kernels make the promised-law criterion explicit.
Neither should remain an unsolved novelty target. Arbitrary-target inverse
realization and genuinely restricted design require their own matched problem
statements. **Candidate extensions; no established novelty.**

### 2. Robustness of the entire decoded distribution

Individual projected ranks do not fully describe how a common deletion changes
all labeled class masses. A precise target is
`B(tau) = min{|D| : TV(q_D, q_0) >= tau}`, with an explicit convention for an
unattainable threshold. Here `D` deletes stored row occurrences, and `q_D` is the
reduced-span model law, not a native query law. For a complete affine decoder
partition, the [elementary reduction](theory-notes.md#deletion-distance-equals-lost-baseline-class-mass)
is `TV(q_D,q_0) = sum_{lost classes v} q_0(v)`. Thus this is precisely weighted
loss of class hits. Optimal deletion sets for different thresholds need not
form one nested sequence.

The first deletion causing any positive loss is now known to be cogirth at the
deepest hit projection, even for unequal-depth prefix leaves. Research should
therefore target quantitative severity or representative design beyond that
onset. The new finite witness has identical full surviving prefix-rank profiles
but losses `1/4` and `3/8`; feasibility-preserving affine compression can also
worsen optimal loss. See the [reviewed derivation](derivations/fixed-label-feasibility.md).

A new algorithm, tight bound or obstruction for that coupled objective could
extend the current per-rung analysis. First compare augmented-column hit tests
with weighted pointed-matroid interdiction and relative-weight optimization. Nested-code
profiles are already used to study information disclosure.
[Martínez-Peñas and Matsumoto](https://arxiv.org/pdf/1612.01888)

### 3. Predictive contracts for actual encoded computation

The potentially foundational question is whether decoder geometry and concrete
construction behavior support compact contracts that predict joint correctness
and observable information under specified compositions and key reuse.

The existing framework makes these distinctions executable. Generic finite
channels, hidden-state composition, leakage-preserving channel reduction and
typed probabilistic refinement already have substantial theory and software.
Kuifje translates probabilistic programs into hyperdistributions; recent work
gives sound simulations for partially observable probabilistic datatypes.
[Kuifje](https://www.cs.ox.ac.uk/people/jeremy.gibbons/publications/kuifje.pdf),
[Chen, McIver and Morgan](https://arxiv.org/html/2506.08437v1)

A defensible foundational contribution would therefore need a specific new
correspondence, useful structure-derived abstraction, or limitation theorem.
For example, derive a compact analysis directly from affine codec artifacts,
certify its error across admitted public-history policies, and show that it
avoids exhaustive key/history enumeration. The abstraction and its tractable
conditions would carry the contribution; standard channel metrics would not.

This requires closing the gap between the ideal uniform-span law and the actual
retrieval law. Existing Ribbon and random-band OKVS analyses use carefully
specified randomness and spaces; matching terminology does not match their
assumptions. [Ribbon](https://publikationen.bibliothek.kit.edu/1000191446/177619178),
[RB-OKVS](https://www.usenix.org/system/files/usenixsecurity23-bienstock.pdf)

## What the new experiments establish

The AND study shows that artifact construction order and representation
granularity materially change the declared finite leakage. The GF(4) study
shows how correlated epochs can disclose a secret even when each epoch is
individually private. These are validated controls and concrete diagnostic
findings, not priority claims about the general phenomena.

The present framework is best described as research infrastructure and a
candidate integration contribution. Its scientific value is that it can expose
assumption failures and connect papers to concrete executions. Calling it a
new foundational theory would currently outrun the evidence.

## Recommendation

**October 14 follow-up:** the concrete allocation gate is complete, including
fresh homophonic/QIF/constrained-channel/seed-search comparisons and independent
native reproduction. The exact binary candidate lemma is elementary, and the
construction effects do not establish historical priority or foundational novelty.
The [claim ledger](contribution-ledger.md) therefore removes generic ideal
allocation from the active novelty candidates while preserving its earlier
classification and the limits of that reduction. Broader native applications
remain open, but need a mechanism beyond enlarging the frozen oracle.

Anchor the [doctoral agenda](doctoral-agenda.md) in operational codec synthesis
and distribution robustness, with actual retrieval laws as the implementation
test. Treat the broader framework as the means of connecting and evaluating
those results. The next deliverable should be a sharply stated problem and
its closest-result comparison, followed by a theorem or falsifying experiment.
Do not substitute a larger framework for that result.

The [source catalog](sources.json) records what was actually inspected; the
[claim ledger](program.json) separates established foundations, local findings,
corrections and unresolved contribution candidates.
