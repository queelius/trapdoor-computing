# Composition, observations, and representation design: primary-source map

Date: 2026-10-15. Baseline inspected: `8e5249e74b75e29855353cd5ac6e8fea28d4ef72`.
Scope: one broad mapping pass and a proof-level reduction audit, not a new
compiler, benchmark, or exhaustive literature review. Reading boundaries,
queries, versions, and cached-source hashes are in
[composition-sources.json](composition-sources.json) and
[the cache manifest](sources/composition/cache-manifest.json).

**Disposition: do not promote bounded transported-law compilation as an
independent contribution in its present form.** Its sound semantic core is
established probabilistic semantics/refinement; its finite optimization core is
ordinary constrained representation assignment. The useful unresolved work would
be deriving a compact, sound contract from a particular retrieval construction,
or solving an additional realizability constraint at a demonstrably lower total
cost. Neither has been established in this pass. The explicit-leaf inverse-law
investigation elsewhere in this exploration is a stronger immediate anchor.

## Exact contract that must be matched

For a fixed finite program and candidate implementation, retain a joint state
containing latent input, the built artifact and build parameters, all persistent
random choices, correlated live representations, and public history. Fresh
randomness is fresh only when the construction actually samples it afresh. A
reused input edge points to the same sampled value. A repeated query against a
static table does not redraw a table entry.

The record must identify five separate items:

1. The law or family of laws being quantified over, including any dependence of
   inputs on build world. A fixed-build guarantee, an average over builds, and a
   guarantee for most builds are different statements.
2. Actual transition/representation kernels, including invalid words and
   reachable inactive-arm inputs. A decoder alone does not specify these.
3. The observer: public table contents or metadata, byte inputs and responses,
   permitted operations, and any history-dependent query choices. An analytical
   observer projection is an assumption, not an access restriction enforced by
   nominal types.
4. The preservation target: decoded output law, error probability, literal
   observation law, or an information ordering. These are not interchangeable.
   If traces change alphabet, state the comparison map or refinement relation.
5. Costs for the candidate implementations and for learning/checking their
   contracts: artifact bytes, entries, construction work/failures, evaluation,
   preprocessing, and analysis memory/time.

Correctness can be recorded privately as an extra terminal outcome. Adding that
outcome to the attacker's observation would invent disclosure absent from the
actual system. Conversely, omitting a visible artifact can remove real evidence.
For a history analysis, policies must depend on public history and permitted
private attacker coins, not the analyst's latent state.

These requirements preserve the repository's opaque-representation model. The
MPC, masking, and encrypted-database papers below supply comparison techniques
and warnings; their cryptographic guarantees are not imported into cipher maps.

## Matched primary results

| Family and inspected result | What it already supplies | Boundary relevant here |
| --- | --- | --- |
| [Kozen 1981](https://www.cs.cornell.edu/~kozen/Papers/ProbSem.pdf), §§3.2–3.3, printed pp.336–340 | Measure transport, sequential composition, and restriction to the true/false branch before transport. Random draws are explicitly modeled. | Carrying a joint state preserves shared values. Replacing it with independent marginals is an additional, potentially unsound abstraction. A source-language conditional does not certify an arbitrary eager mux table. |
| [Cousot–Monerau 2012](https://pcousot.github.io/publications/Cousot-Monerau-ESOP2012-extended.pdf), §6.3, PDF pp.16–17 | Probabilistic abstract interpretation distinguishes scenario-sensitive semantics from a subsequent law abstraction. | A law summary can forget dependencies with the scenario/context. A new summary needs its own sound abstraction map and efficient construction; calling a pushforward a contract is insufficient. |
| [McIver et al. 2014](https://trustworthy.systems/publications/nicta_full_text/7522.pdf), Definitions 2–4, Theorems 3 and 8–9 | Canonical terminal channels merge zero/proportional columns; robust leakage order is characterized by stochastic postprocessing. | Leakage equivalence is weaker than equality of visible byte labels. The paper's §8 explicitly separates unrestricted statistical inference from efficient inference; a statistical quotient is not a computational secrecy theorem. |
| [Kawamoto et al. 2017](https://arxiv.org/pdf/1611.00455), §2.2 and Example 3.15, PDF p.12 | Compositional leakage bounds state conditional-independence assumptions; an XOR example defeats marginal bounds under dependent observations. | Sharing a hidden key or table does not meet independent-channel hypotheses merely because each marginal is uniform. |
| [Kuifje, Gibbons et al. 2020](https://www.cs.ox.ac.uk/people/jeremy.gibbons/publications/kuifje.pdf), §4.3, PDF pp.26–28 | Executable probabilistic state and observation semantics distinguish visible choice from hidden choice. | A public artifact can be an initial observation; histories are observations along execution. Deriving a faithful artifact model remains separate from applying the semantics. |
| [Chen–McIver–Morgan, current v3](https://arxiv.org/html/2506.08437v3), Definition 9, Lemma 2, Theorems 6.1–6.2 and Appendix A.2 | Context extensions and correlation transformers support sound partially observable datatype simulations with explicit healthiness restrictions. | This is particularly close to the proposed stronger composition contract. Completeness is left open, and no cheap compiler for arbitrary table artifacts follows. The appendix is not independently verified here. |
| [Lilac 2023](https://www.ccs.neu.edu/home/amal/papers/lilac.pdf), Lemma 2.5, Figure 8, Theorem 2.7, §3 | Independence is a resource for modular probabilistic proofs; conditioning has a separate modality. | Independence must be proved, not attached to each approximate node by default. The soundness statement and selected rules were inspected, not the entire appendix. |
| [Bluebell 2025](https://www.cs.toronto.edu/~azadeh/resources/papers/popl25.pdf), joint conditioning and `seq-swap`, pp.58:6–10 | Relational lifting, independence, and conditioning can justify probability-preserving reordering without rigid sampling alignment. | The swap rule requires independence. The language is discrete; this is a proof system rather than a claim of automatically inferred cheap contracts. |
| [Kura–Takashima 2026, v2](https://arxiv.org/pdf/2605.23316v2), Theorem V.1, proof sketch, Lemma VI.5 | Conditional independence is connected to a specified probing noninterference notion, with sequential proof rules. | Fresh citing work confirms continued development of this approach. Its probing observation restrictions and security definition differ from full public-table access; no transfer of security is asserted. |
| [HyCC 2018](https://encrypto.de/papers/BDKKS18.pdf), §§4.1–4.2, printed pp.854–855 | Implementation/conversion costs, scheduling, and width-sensitive dynamic programming for protocol assignment. | It optimizes a chosen schedule and uses heuristic scheduling. Its exact protocol correctness and cryptographic model differ; arbitrary global transported-law constraints need additional factors/state, whose cost must be charged. |
| [Viaduct 2021](https://www.cs.cornell.edu/andru/papers/viaduct/viaduct.pdf), §§4.1–4.3, PDF pp.8–10 | Validity constraints, permitted protocol communication, customizable execution/communication costs, and off-the-shelf constrained optimization. | Giving a general solver the same legal assignments removes a purported capability gap due only to extra input contracts. Its visibility policies are not this project's marginal confidentiality definition. |
| [SEEC 2025](https://encrypto.de/papers/DHKS25.pdf), §6.2.3–6.2.4 | A recent citation path identifies OPA, Silph, CostCO, and FUSE as further assignment, cost, and representation baselines. | This pass inspected the comparison section, not all those primary papers or SEEC's memory claims. It would be premature to claim superiority to contemporary planners. |
| [Boreale–Pampaloni 2015](https://arxiv.org/pdf/1507.05766), §§2.1–2.2 and Lemma 6.1/Corollary 6.2 | A joint history law and Bellman recursion for optimal finite adaptive experiments. | Response matrices condition on a fixed secret and current action; persistent latent randomness must be incorporated into that secret/state. A changing hidden store needs an explicit transition model. Belief-tree costs can grow exponentially. |
| [Borovik–Yalçınkaya 2020](https://arxiv.org/pdf/1709.01169v3), BB1–BB3 and Theorem 4.1 | Concrete constructive recognition can recover encoded algebra up to an automorphism. | The relevant assumptions include exact algebraic operations, uniform latent sampling, and semantic equality. Byte equality on homophones and noisy total maps need not supply those operations. No universal reconstruction attack is inferred. |
| [Jendal–Kuhn–Massey 1990](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI316.pdf), §3 and Proposition 2 | Fixed-length frequency flattening uses integer counts proportional to probabilities; variable-length homophones and prefix codes remove the fixed-length arithmetic restriction. | The memoryless coding law and unique decoding do not account for a visible evaluator or retained query history. See the [1996 correction](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI316E.pdf) before using Proposition 4's overhead proof. |
| [Calmon–Fawaz 2012](https://arxiv.org/pdf/1210.2123), Definitions 1–3 and Theorem 1 with proof | A fixed joint source law and expected distortion lead to convex optimization of average information leakage over release channels. | An arbitrary stochastic release channel is a relaxation of a fixed linear store/codec implementation. Construction work, integer counts, and public artifacts are not automatically charged by that optimization. |
| [Fehenberger et al., 2018 report](https://www.merl.com/publications/docs/TR2018-168.pdf), §II and §III.A, equations (3)–(6) | Finite-length invertible distribution matching trades codebook size against rate loss; multiset partitions permit average composition across codewords. | An average symbol composition is weaker than an exact joint word law. Its arbitrary codebooks do not establish attainability by a uniform linear span under a specified decoder. |
| [Chen–Yang–Lv 2024](https://link.springer.com/article/10.1186/s42400-024-00208-w), threat model, Theorems 1–2, performance analysis | Partitioned smoothing with padding, a specified inference objective, and explicit storage/query-related parameters. | The stated threat model excludes query-pattern recovery. This is recent citing work on frequency smoothing, not a history guarantee for public computation. Its theorem statements and displayed proofs were inspected, not independently audited. |

Two version/provenance corrections matter. The previous source catalog cites
Chen–McIver–Morgan v1. The v3 text requires **correlation transformers**, including
the context-extension conditions, in its simulation theorems. Its
[publisher record](https://doi.org/10.1007/978-3-032-11176-0_17) reports publication
on 2025-11-23 and a 2026 citation year in the ICTAC 2025 proceedings. The arXiv
record says appendix revisions are forthcoming. Also, a search hit for Yamamoto
1983 returned a scan ending at its first page, not the complete paper. That hit
does not count as reading Yamamoto's theorem or proof.

## Reduction of the bounded compiler proposal

The following is an explicit application of established finite semantics, not a
new theorem attributed to the project.

Let `p` choose an implementation, conversion, and allowed fusion for every site
of a bounded DAG. Expand the finite state to

`S = (X, B, R, V, T)`

where `X` is the latent input, `B` the static build world, `R` persistent random
state, `V` the currently live correlated representations, and `T` the public
history. Each actual step is a stochastic kernel `K[p,i]`; deterministic tables
are its point-mass special case. The forward law is

`mu[i+1](s') = sum_s mu[i](s) K[p,i](s,s')`.

Correctness, distortion, and the observation law are pushforwards or expectations
of the terminal law. An eager conditional is represented by its executed branch
operations and actual selector; it is not silently replaced with a lazy
conditional. Every finite implementation therefore has an exact legality
predicate `L(p)` under the specified contract, without an independence shortcut.
Families of admissible priors can be checked pointwise or by an appropriate
symbolic condition; checking one supplied prior alone does not establish a
universal contract.

Now freeze the candidate menu, its full costs `c(p)`, and `L(p)`. Both a proposed
contract planner and an ordinary exact constrained optimizer solve

`min { c(p) : L(p) = true }`.

An extensional constraint table can list the legal tuples of assignment choices.
Thus even global legality can be supplied to ordinary constrained assignment.
This establishes equality of feasible optima, **not** a polynomial reduction in
the compact program size: the table or semantic state can be exponentially
large. When constraints factor locally, standard dynamic programming or solver
formulations exploit that factorization. When they do not, claiming the width
of the original syntax DAG as the only parameter can hide the large joint-law
state or legality factor.

Accordingly, the following are eliminated as stand-alone novelty claims:

- A rekeying must transport the law on which downstream average correctness is
  measured.
- Preserving a decoded value does not preserve byte-sensitive contexts.
- A selector needs behavior on the invalid inactive-arm words it actually sees.
- Joint state is required for reused randomness and shared inputs.
- A finite assignment solver can choose a cheaper legal fusion or conversion.

They remain valuable regression cases and engineering requirements. A genuine
advance would have to improve contract *derivation*, representation size,
inference cost, or an additional operational constraint under matched evidence.
No existing implementation was benchmarked in this pass, so this reduction is
not a measured performance comparison with HyCC or Viaduct.

## Short falsifiers that the contracts must survive

These are elementary controls, not priority claims.

**Build conditioning.** Let `X,R` be independent fair bits, `C=X xor R`, and let
the public artifact reveal `R`. The marginal `C` is uniform and independent of
`X`, but `(R,C)` determines `X`. For each fixed `R=r`, `C` is also invertible.
The hidden-build mixture cannot substitute for the public-artifact or
fixed-build channel.

**Context correlation.** A wire that is uniform marginally can be either the
same bit as a retained wire or an independently sampled bit. A later equality
test distinguishes the two. Consequently a contract on one wire's marginal,
even its complete marginal distribution, is inadequate for contexts sharing
state. More generally, `(R, X xor R)` jointly reveals what neither component
reveals individually.

**Average correctness.** A downstream implementation wrong on one of one
hundred representations has error `1/100` under the uniform law. A legal
re-encoding concentrating on that representation has downstream error `1`.
Decoded naturality alone does not rule this out.

**Visible intermediate values.** If the observer already sees an exact wire
value, replacing its analytical state by a coarser statistic cannot preserve
the literal observation law unless the representation of that observation is
retained. Terminal proportional-column reduction can preserve inference risk
without preserving output labels; it is a different claim. Inside a program,
future operations and persistent context must also respect the quotient.

## Strongest bounded question left by this comparison

The composition map does **not** justify selecting a new general compiler as
the second deep direction. A nearer question, connected to the ongoing prefix
study, is whether *coarsened* output constraints can be solved efficiently under
the same fixed linear-span realization model.

Freeze an explicit complete prefix tree with leaves `L`, a publicly specified
surjection `g:L -> Y` (repeated semantic labels or a declared observer
projection), and rational target masses `p(y)`. Ask whether there exists an
allowed uniform linear span `W` whose leaf law `q_W` satisfies

`p(y) = sum_{l:g(l)=y} q_W(l)`.

This is the existential-refinement version of an explicit-leaf target problem.
It keeps the same construction restriction and does not assert that an evaluator
who sees raw words is limited to `g`. If `g` is an analytical privacy observer,
its restricted access must be separately justified. If it is a many-leaf
semantic decoder, arbitrary byte-level observations can still remain public.

The closest inspected homophonic and distribution-matching sources permit
other codebooks or target weaker averages; the channel-design source optimizes
over unrestricted stochastic channels. That comparison motivates a constraint
question, but **does not establish novelty or a complexity separation**. A
follow-up must also inspect constrained linear code design and subspace
containment/avoidance before making a new algorithmic claim.

Two concrete competing approaches and their falsifiers are:

| Approach | Bounded test/proof obligation | Falsifier or reduction gate |
| --- | --- | --- |
| Refine target masses into leaf masses, then apply the explicit-leaf realizability checker, pruning by shared-depth fair/deterministic constraints and linear consistency. | At a fixed small depth, compare every reported witness with exhaustive subspace laws; characterize the cost of searching refinements, including zero-mass branches and bit complexity. Treat the new explicit-leaf checker as conditional until independently validated. | An unattainable accepted target, a rejected enumerated witness, or a refinement search that simply enumerates all subspaces removes the proposed capability/efficiency gain. |
| Optimize over an unconstrained stochastic channel or arbitrary codebook first, then impose an exact realizability oracle/cuts for the fixed span and decoder family. | Give both methods identical tree, labels, source law, distortion, storage/rank constraint and realizability information; charge the relaxation and oracle construction/calls. | If the relaxation is always exact in the chosen family, the problem reduces to known channel/codebook design. If matching legality makes both methods identical, there is no independent planning contribution. A nonrealizable relaxed optimum is only a separation example, not a complete algorithm. |

A composition-specific alternative could later ask whether decoder pullbacks
admit a compact representation for a *specified native retrieval family*.
Competing baselines would be backward finite partition refinement and exact
joint/factor elimination. Their generic preservation principles are established;
the missing premise is a construction-derived small state representation that
survives the actual observer and full correlations. No such premise was verified
here, so this alternative should remain deferred.

## Historical techniques worth reusing

The [1996 homophonic correction](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI316E.pdf)
uses Shannon's leaf-entropy recursion to repair a false monotonicity step in the
original Proposition 4 proof. For any finite binary prefix tree with leaf law
`q`, let `m(v)` be the mass below a node. Then

`H(q) = sum_internal_v m(v) h2(m(v0)/m(v))`,

with zero-mass terms omitted, and

`E[leaf depth] = sum_internal_v m(v)`.

These are useful linear-time diagnostics on an explicit tree. They separate
distributional entropy from expected codeword length and can check a
fair/deterministic split construction locally. They do not prove that the
splits have a consistent linear realization. Credit the classical recursion;
do not label this audit check a new entropy theorem.

Backward propagation of payoff/error indicators is another practical reuse of
classical probabilistic semantics. When only a few terminal quantities matter,
propagating those functions can avoid materializing every posterior. This is an
analysis choice with a potentially much smaller result representation; its
cost/precision advantage depends on the closure properties of the chosen
function family. A full QIF guarantee for all gains needs more information.

## What the inspected framework already implements

At the stated baseline, `framework/src/trapdoor_framework/execution.py` builds
one artifact per supplied node/backend and checks nominal ports and explicit
trusted recovery. It does not choose representations or fusions. `analysis.py`
retains a joint latent input law, samples each root representation once, and
reuses it on all edges; distinct root representation choices are conditionally
independent and uniform under the documented API. `ensembles.py` mixes joint
laws before computing information measures and exposes caller-specified public
context. `contracts.py`'s `Evidence` is descriptive metadata, not a verified
transported-law proof object.

These observations came from source and selected tests, not execution. A general
representation kernel, evolving hidden state, or arbitrary cross-root random
coupling is not already supplied merely by these interfaces. Existing shared
input and artifact controls should be preserved if later extensions are needed.

## Coverage and limits

The search used older foundations and fresh citation paths through 2026. It
followed HyCC to Viaduct/SEEC's planner comparisons; QIF refinement to the current
partially observable simulation paper; Lilac to Bluebell and 2026 probing
verification; and homophony to finite distribution matching and 2024 frequency
smoothing. Query families, inclusions/exclusions, and unsuccessful accesses are
retained in the structured record.

Remaining gaps: complete primary review of OPA/Silph/CostCO, approximate
probabilistic bisimulation and automata equivalence algorithms, full Yamamoto
1983 proof, recent distribution-matcher designs beyond the inspected report,
and constrained linear-code design for the coarsened-target question. Searches
for recent homophonic work returned substantial irrelevant material; that is a
retrieval limitation, not evidence that the literature ends here. No external
solver/library benchmarks, broad coding, or project tests were run because this
owned task changed only research records and public-source cache files.

The negative compiler assessment is a matched-formulation result. It does not
claim that every useful construction-specific compiler or finite-table
abstraction has already been developed.
