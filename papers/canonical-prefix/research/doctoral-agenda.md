# Doctoral research agenda for encoded computation

> Baseline planning record. The broader October 13 audit is consolidated in the
> [doctoral prospectus](doctoral-prospectus.md), [coverage map](coverage.md) and
> [audited ledger](contribution-ledger.md). The canonical-realization lemma and
> [fixed-label follow-up](dossiers/codec-construction.md) resolve free-label and
> promised-realizable full-tail feasibility. Exact law-preservation thresholds
> reduce to code distance. The narrowed targets concern unpromised inverse laws,
> positive deletion severity under restrictions, and native construction behavior.
> The [deletion-design follow-up](dossiers/deletion-design.md) now supplies an
> exact finite optimizer and coding reductions. Its native counterexample makes
> query-law validation necessary. The [native-law](dossiers/native-law-deletion.md)
> and [fixed-geometry](dossiers/fixed-geometry.md) follow-ups now supply finite
> evidence and a useful difference certificate, without a matched speed advantage.
> The [allocation follow-up](dossiers/construction-aware-allocation.md) is also
> complete: a measured finite tradeoff and known optimization reduction, with no
> 1/64 improvement over the best other matched baseline. The next bounded
> research option is transported-law and inactive-arm contracts for at most
> six finite DAG nodes, compared with standard representation planning. This is
> a bounded research checker, not a commitment to a general compiler.
> Later user steering makes [one peer-reviewed side-project paper](publication-triage.md)
> the immediate objective. These doctoral directions are optional backlog rather
> than the user's central PhD plan.


This is a plausible doctoral program, conditional on a sharper novelty audit and
substantive results. The papers, prototypes and working backends provide a useful
starting point. Demos, a new name for opaque computation, or a generic finite
leakage calculator would not establish the intended contribution.

## Central question

**How do representation geometry and construction choices determine correctness
and observable information when encoded computations are composed and reused?**

A candidate thesis is that, for useful families of encoded computations, explicit
contracts relating latent semantics, decoder regions, implementation randomness
and public observations support predictive analysis and principled design. The
research must identify those families and establish what the contracts preserve.
Impossibility boundaries for inadequate summaries are also meaningful outcomes.

Anchor the program in codec-controlled linear retrieval, where the repository has
the most concrete theory and implementation evidence. Use artifact and history
experiments to test the abstraction's limits. Representation optimization is an
application and state compression a possible extension; the five tracks need
not become five independent dissertations or papers.

## Candidate contribution targets

### Decoder geometry and attainable laws

Audit and extend the unpublished characterization for unequal-length prefix
codecs. Separate standard coset/rank calculations from stronger questions: which
target laws are realizable, how can a witness be synthesized, which constraints
are complete for a useful family, and what is the computational cost?

Parametrizing all subspaces is an existence characterization, not automatically
an efficient membership or synthesis algorithm. A stronger result could give a
tractable characterization, complexity boundary, optimal construction or sharp
robustness law. Compare with projection profiles, ordered codes, generalized
weights and matroid deletion before claiming originality.

The operational problem must constrain allowable stored representatives and the
storage budget. With prescribed training labels, a witness among arbitrary representatives need
not be realizable by canonical rows with those same labels. With freely chosen
labels and distinct complete prefix leaves, the new canonical-realization theorem
proves equality of the attainable law sets. The full-tail fixed-label case is
now also characterized, conditional on a realizable target, by a specialization
of Rado–Perfect selection. For robustness, target quantitative positive loss or
constrained representative design: the onset of any loss is already a deepest-hit
projected code-distance quantity. Distinguish a required supplied span from the
broader feasible set of all spans realizing the same law.

### From idealized laws to concrete constructions

Determine when actual retrieval supports decoder-level predictions. Separate
fixed artifacts, random builds, programmed-value randomness, query ensembles and
hidden keys. Native window geometry and free-variable policy are concrete points
of comparison with existing analyses.

A useful sufficient/necessary condition, tight deviation bound, or controlled
construction change with a proved benefit could be a contribution. Exact finite
experiments should falsify intermediate claims; larger experiments should test
scaling with uncertainty and provenance. Near-uniform outputs alone do not
establish confidentiality against richer observations.

### Compositional contracts with observable consequences

Connect construction results to joint correctness and inference under explicitly
admitted compositions and histories. Established QIF and probabilistic semantics
provide the foundation. A contribution would need a construction-specific
correspondence theorem, stronger usable contract, efficient analysis exploiting
codec structure, or an impossibility result for a proposed summary.

Public artifacts, correlated codecs and persistent randomness must survive the
model. Generic abstract channels and state quotients are prior art. Compare
preservation and complexity claims against existing QIF refinement, hidden-state
semantics and analysis tools, rather than treating a new implementation as a new
foundational theory.

Close baselines include [abstract-channel reduction](https://trustworthy.systems/publications/nicta_full_text/7522.pdf),
[Kuifje's executable semantics](https://www.cs.ox.ac.uk/people/jeremy.gibbons/publications/kuifje.pdf),
and [partially observable datatype simulations](https://arxiv.org/html/2506.08437v1).
Use [libqif](https://github.com/chatziko/libqif) for channel-level comparisons and
[Storm](https://doi.org/10.1007/s10009-021-00633-z) for suitable probabilistic
state-reduction baselines. They have not been benchmarked in this repository.

A concrete target is a tractably constructed abstraction whose joint law of
secret, transcript and analyst correctness outcome is within a certified
`epsilon_T` in total variation at horizon `T`, for each admitted prior and
public-history policy. Keep the correctness outcome private unless the real
observer sees it; compute disclosure from the secret/transcript marginal.
Consequences for bounded inference gains are standard. The candidate contribution
is deriving a useful abstraction from construction structure without enumerating
the full state space. Charge translation and abstraction construction to the
runtime and memory comparison. Fixed-policy experiments should precede adaptive
ones, whose policies must not observe hidden state.

## Evaluation standards

| Claim | Required evidence | Failure or pivot condition |
| --- | --- | --- |
| Theorem or characterization | Exact hypotheses, independent proof review, exhaustive small counterexample search, closest-theorem comparison | Existing result implies it under the same assumptions, or a counterexample exposes a missing condition |
| Better construction | Matched resource/observation objective, controlled baselines, proof where claimed | Benefit disappears when randomness, artifacts or cost accounting match |
| Better analysis | Soundness, agreement with finite oracles, runtime/memory and precision comparisons | Existing analyzers already provide the same guarantee and practical capability |
| Empirical finding | Declared probability space, seeds/pins, raw outcomes, uncertainty and adverse regimes | Effect is finite-support arithmetic, sampling noise or uncontrolled construction changes |
| Framework contribution | Reusable contracts and reproduced findings across meaningful construction families | A uniform API hides different assumptions or requires bespoke reasoning for every instance |

Correctness and novelty are separate gates. Valid elementary lemmas can serve as
baselines; new-looking statements can be false. Preserve negative results.

## Milestones and decision gates

1. Establish a claim baseline, reproduce foundational controls and reconcile
   scope errors before relying on them in a proposal.
2. Select one strongest unresolved theorem target after comparing graded codec
   realizability, robustness and native-law conditions with their nearest work.
   Stop expanding infrastructure if no substantive distinction survives.
3. Produce a complete reviewed research result with a reproducible artifact and
   obtain external technical feedback on the contribution difference.
4. Demonstrate the connection in a second construction or composed/history
   setting, testing the same thesis rather than adding an unrelated topic.
5. Extract stable framework abstractions and synthesize the results and limits.

These are research gates, not a graduation timetable or institutional requirement.
Advisor and committee feedback should guide the scope and eventual proposal.
The current artifacts support that discussion without assuming a publication
count or guaranteeing the outcome.

The initial AND, symmetry and GF(4) studies are controls, not claimed dissertation
results. The next substantial work should come from the existing codec theory
and its concrete-construction gap. Defer a general compiler, unrestricted
closures, production deployment and large policy optimizers until a specific
research question needs them. Framework size is not a measure of research progress.
