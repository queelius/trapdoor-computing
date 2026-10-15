# Trapdoor computing research program

The first [systematic research cycle](exploration/README.md) is complete. The
current deliverable is the six-page [research revision](papers/canonical-prefix/revision-2026-10-15/README.md),
*Realizing Prefix-Decoded Laws by Binary Linear Sources*. It adds polynomial
exact inverse synthesis and a graph-constrained approximation complexity boundary
to the canonical theorem. The original four-page journal-format package and
six-page draft remain frozen. This is a reviewed local result, not a submission,
acceptance or historical-priority certification.

Start with the [cycle synthesis](exploration/README.md), [problem map](exploration/problem-map.md),
[provenance increment](exploration/provenance.md) and [validation](exploration/validation.md).
The updated [doctoral prospectus](doctoral-prospectus.md), [coverage map](coverage.md),
and [100-claim ledger](contribution-ledger.md) separate existing author results,
new derivations, known reductions, invalid claims and proposed work. The cycle
shortlisted three candidates, deeply investigated two, and eliminated the generic
compiler candidate through a matched prior-art reduction.

The [activated specification](exploration-program-goal.md), [starting scope](reviews/2026-10-15-exploration-scope.md),
[execution plan](exploration/plan.md) and [two rounds](exploration/rounds.md) retain
its finite stopping criteria. [Next bounded goals](exploration/next-goals.md)
prioritize paper equivalence/author review, then fixed grouped-label inverse
synthesis. Those goals are proposals; no background crawl or external action
has been activated.

The latest [fixed-geometry dossier](dossiers/fixed-geometry.md) gives a useful
finite-family difference certificate: coupled bounds meet 1/8 for all 256 fixed
controls, even though individual concentrated laws remain far from uniform.
Matched exact Fourier evaluation and native enumeration are faster. See its
[validation](FIXED-GEOMETRY-VALIDATION.md) and [progress](fixed-geometry-progress.md).
The completed [construction-aware allocation dossier](dossiers/construction-aware-allocation.md)
connects observer-aware allocation to a native evaluator. Three of six gains over
repaired uniform meet 1/64; none over the best other baseline meets that margin.
Known optimization explains the generic ideal problem. Its
[validation](ALLOCATION-VALIDATION.md) records 474 passing tests, independent
reproduction and all build failures. Following the user's clarification, the
bounded [publication goal](publication-goal.md) extracted one modest theorem note
from existing evidence. The earlier [publication triage](publication-triage.md) and [next-task record](next-goal.md)
are retained as history. The new cycle supersedes the generic compiler proposal
with an explicit known-work reduction. Historical novelty remains unestablished.

The preceding [native-law dossier](dossiers/native-law-deletion.md) preserves
individual-law certificates and logical-rebuild counterexamples on the same finite
query universe; its original results and [validation](NATIVE-LAW-VALIDATION.md)
remain unchanged.

The earlier [deletion-design dossier](dossiers/deletion-design.md) gives exact
subspace cuts and a bounded-rank optimizer and reduces two families to coding theory.

The earlier [fixed-label follow-up](fixed-label-progress.md) is complete: full-tail
feasibility for a known realizable law has an explicit rank criterion, while
positive deletion severity remains a narrower design target. Its
[experiment](experiments/fixed-label-codecs/README.md),
[derivation](derivations/fixed-label-feasibility.md), and
[validation](FIXED-LABEL-VALIDATION.md) preserve the results and limits.

This program develops testable claims about encoded computation, construction
behavior, and observations across executions. It connects the papers to the
[finite framework](../framework/README.md) through separate, reproducible studies.
The aim is a small set of defensible contributions with explicit assumptions.

The initial assessment is that channel metrics, hidden versus visible channel
choice, homophonic encoding, and ordinary probability-kernel composition are
established foundations. The strongest candidates for further work concern
construction-specific output laws, public artifact structure, and contracts that
carry these facts through composed computations. Novelty remains a question to
resolve against the closest work, not a label inferred from different terminology.

## Research tracks

| Track | Question | First experiment | Theory target |
| --- | --- | --- | --- |
| [Artifact observation](experiments/artifact-observation/README.md) | Which latent distinctions survive inspection of the public program? | AND under separate/joint codecs and original/canonical table order | Characterize posterior equivalence classes for specified public representations |
| [Ribbon output laws](experiments/ribbon-law/README.md) | When does a real non-member law resemble the assumed uniform span law? | Exhaust a small query universe with controlled low-rank outputs | Conditions or tight bounds separating window geometry from hashing |
| [History and refresh](experiments/history-refresh/README.md) | What does a sequence reveal that individual epochs hide? | Correlated versus independent key histories | State-aware observations and limits of refresh |
| [Composition errors](experiments/composition-errors/README.md) | How do errors propagate through shared data and reused maps? | Compare exact joint kernels with marginal approximations | Sufficient reusable correctness contracts |
| [Codec and representation design](experiments/representation-design/README.md) | Which laws can a constrained store realize and preserve? | Enumerate tiny feasible stores and deletion sets | Operational synthesis and coupled robustness; later, observation-aware allocation |

The artifact and history baselines are implemented. The prospectus phase adds
[codec geometry](experiments/codec-geometry/README.md) and
[observer design](experiments/observer-design/README.md) as separate exact studies.
The subsequent [fixed-label study](experiments/fixed-label-codecs/README.md)
enumerates representative-policy feasibility and deletion profiles, and the
[deletion-design study](experiments/deletion-design/README.md) implements exact
affine-slot optimization with independent indexed-deletion controls.
The [native-law study](experiments/native-law-deletion/README.md) connects that
model to 266 actual rebuilt artifacts and exhausts their finite query laws.
The [fixed-geometry study](experiments/fixed-geometry/README.md) adds 516 matched
original/default/control states, prospective certificates and exact baselines.
The [native allocation study](experiments/construction-aware-allocation/README.md)
adds 1,530 exact allocation scores, 2,560 genuine capped builds, shared-key and
bias controls, and charged oracle preprocessing.
The freely chosen-label canonical-law gap is closed by a constructive lemma;
prescribed full-tail labels are now characterized conditional on realizability.
Restricted representative optimization and actual native query laws remain
distinct research targets.
The table above retains the underlying work packages; the prospectus groups them
into three directions. No production framework extension was needed for the new studies.

## Evidence and related work

- [Unpublished-work novelty assessment](novelty-assessment.md) distinguishes
  existing codec results from stronger open contribution targets.
- [Doctoral agenda](doctoral-agenda.md) connects the tracks to one central
  question, candidate contributions, evaluation standards and decision gates.
- [Related work](related-work.md) gives the closest comparisons and a novelty
  assessment, with dated search scope and reading limits.
- [Theory notes](theory-notes.md) contain narrow derivations and counterexamples.
- [Program and claim ledger](program.json) tracks questions, prerequisites,
  claim status, falsifiers, and framework implications.
- [Source catalog](sources.json) records primary sources, verified links,
  inspection depth, and the specific claims each supports.

Keep the research tracks in this repository so they share semantics, codebooks,
and provenance. Separate experiments by directory and configuration. A track is
not automatically a separate paper or package. Decide publication boundaries
after a contribution survives its closest comparison and falsification tests.

## Experiment contract

Every study specifies the secret, public observations, input/key/construction
laws, artifact visibility, query policy, and decoder before reporting leakage.
Distinguish a fixed artifact from an average over builds or keys. Record member
correctness, reject behavior, and the exact or sampled domain. Include a control
that would expose an invalid assumption. Preserve negative results.

Store commands, deterministic configurations, revision/pin information, seeds
when applicable, and result JSON together. Enumerated finite laws are exact for
their declared domain; statistical estimates require sample counts and uncertainty.
Mutual information is numerical even when probability masses are exact fractions.
Do not call identical deterministic rebuilds independent trials.

## Framework development gates

1. Use existing APIs for the first studies. Keep study-specific models beside
   their experiments; avoid adding a general abstraction for one example.
2. Extract a typed public-artifact description only after two backends need the
   same observation contract. A digest is an exact-model identifier, not a
   computational indistinguishability argument.
3. Add explicit joint representation kernels when independent root draws prevent
   a required experiment. Add hidden state and policies before adaptive claims.
4. Extend backend diagnostics for seeds, window geometry, and provenance only
   after the ribbon experiment identifies the needed evidence. Synced native
   sources retain their upstream/pin workflow.
5. Promote a model to a reusable feature with regression tests, integration
   tests, documented assumptions, and reviewed evidence. Keep finite oracle and
   empirical scaling paths distinguishable.

## Claim audit before publication

Several historical statements need reconciliation before being reused. An orbit
or transcript containing a few words can still distinguish many secrets; its
cardinality is not the number of possible observations. The codec paper's own
correction 8 replaces saturation sufficiency with full-support sufficiency, while
parts of the lower scope ledger still repeat the old wording. Its proof using
member witnesses does not show that non-member outputs alone span the same space.
The new ledger records these issues; this research setup does not rewrite the
canonical formalism or manuscripts.

This is a reviewed prospectus checkpoint dated **October 14, 2026**. Existing framework
acceptance results remain in [framework validation](../framework/VALIDATION.md);
the original four-study acceptance is in [research validation](VALIDATION.md),
the five-study follow-up is in [fixed-label validation](FIXED-LABEL-VALIDATION.md),
the six-study record is [deletion-design validation](DELETION-DESIGN-VALIDATION.md),
the seven-study record is [native-law validation](NATIVE-LAW-VALIDATION.md),
the eight-study record is [fixed-geometry validation](FIXED-GEOMETRY-VALIDATION.md),
and the latest nine-study record is [allocation validation](ALLOCATION-VALIDATION.md).
[Progress and next goals](progress.md)
distinguish this completed evidence bundle from the remaining research program.
