# Composition correctness: bounded investigation

Date: 2026-11-15. Author identity: Alexander Richard Towell. Prepared with substantial AI assistance. This packet contains written arguments and exact finite checks, not formal verification, human review, a new probability theorem, or publication approval. Only this directory is owned by this investigation. The monograph is not edited here. Ready-to-apply canonical text and dependent cleanup instructions are in `replacement-prose.md`.

The product error bound survives when each stage's error is bounded under the distribution it actually receives, conditional on all earlier stages having been correct. Standalone uniform-average error rates do not supply that bound. Matching bit widths supply a total executable function, but do not supply compatible semantic interfaces.

## Question and stopping rule

Which explicit hypotheses justify `P(final error) <= 1 - product_i(1-eta_i)` for composed cipher maps? Distinguish semantic compatibility, input-distribution shift, dependence, and downstream masking. Compare the retained result with elementary probability and probabilistic program composition. Work is capped at two substantive rounds; both are recorded below. This packet does not investigate new cryptographic constructions or prove confidentiality.

## Round 1: diagnosis, sufficient conditions, and witnesses

Read root `AGENTS.md`, root `CLAUDE.md`, book `CLAUDE.md`, Chapter 4, Appendix A, the frontmatter correction, canonical formalism sections 1.3, 1A and 3, consistency item C-12, and the correction dossier README and change report. Exact source file hashes and the repository HEAD are in `source-pins.json`; local working files can differ from HEAD.

Chapter 4's proof uses the chain rule correctly, but its final inequality assumes an execution-conditional guarantee absent from the theorem statement and from Property 3's uniform-average guarantee. Its composability definition also identifies shared bit width with semantic compatibility. Appendix A confuses independence across different queried elements with independence across successive stages on the same execution. The spine's section 3.2 retains an equality despite section 3.3 and C-12 saying inequality; fresh representations alone do not correct latent input-distribution shift. These are correctness issues independent of the confidentiality corrections.

### Explicit probability experiment and semantic interface

Fix latent functions `f_i : X_(i-1) -> X_i`, and a finite chain of length `m >= 1`. Draw the initial latent input, representation randomness, any random builds, and any runtime randomness according to one declared joint law. Let `x_i=f_i(x_(i-1))` be the ideal latent trajectory and `T_i` the actual token after stage i. For fixed-build claims condition on the chosen artifacts; for claims averaged over builds include them in the joint law. An average-over-builds guarantee is not automatically a guarantee for each published artifact.

For each boundary choose disjoint semantic token classes `C_i(x)`, contained in the relevant token space. A token in `C_i(x)` means x and is in the input class to which the next stage's guarantee applies. A sufficient concrete realization is a shared boundary decoder `d_i` with `C_i(x)={t:d_i(t)=x}` and a downstream contract covering every such token. If the next stage only promises behavior on its encoder image, use `C_i(x)` contained in that image instead; merely having the previous decoder return x does not establish membership. Require initial `T_0 in C_0(x_0)` almost surely. At the final boundary require `T_m in C_m(x_m)` to imply trusted final decoding returns `x_m`.

A deterministic or probabilistic adapter may join distinct boundary codecs. An exact adapter must send every admissible producer token representing x into the consumer's admissible class representing x. Count approximate adapters as additional stages with their own conditional error budgets. There is no need to decode during untrusted execution; these semantic classes are a specification maintained by the trusted party.

Totality guarantees only that `T_i` exists. Equal token width guarantees only that the next table can be evaluated. Neither establishes the semantic-class condition, downstream coverage, representation uniformity, noise-output uniformity, or confidentiality.

### Retained theorem: conditional stage correctness

Let `G_0` be the sure event and

`G_i = intersection_(j=1..i) {T_j in C_j(x_j)}`.

Assume constants `eta_i in [0,1]` satisfy, for every i with `P(G_(i-1))>0`,

`P(T_i notin C_i(x_i) | G_(i-1)) <= eta_i`.       (H)

Then

`P(final decoding wrong) <= 1 - product_(i=1..m)(1-eta_i)`.

Proof. By the definition of conditional probability,
`P(G_i) >= (1-eta_i)P(G_(i-1))`. This inequality also holds if the right-hand prefix probability is zero. Induction gives `P(G_m) >= product_i(1-eta_i)`. Final error cannot occur on `G_m`; taking complements proves the claim. This is an elementary conditional-probability argument, not a new composition theorem.

(H) is the exact stage-wise hypothesis this proof needs. It is sufficient, not a necessary condition for the final numerical bound: masking can make the final result correct even when (H) fails. The weaker aggregate condition `P(G_m) >= product_i(1-eta_i)` also suffices, but offers less modular certification.

Write actual conditional failure rates `q_i=P(G_i^c | G_(i-1))` where the prefix has positive probability. With `M=P(final decoding correct and G_m^c)`, the exact accounting identity is

`P(final decoding wrong) = 1 - P(G_m) - M`.

If all prefix probabilities are positive, `P(G_m)=product_i(1-q_i)`. If one is zero, use the prefix recurrence rather than undefined conditionals. Equality with the advertised product bound requires both saturation `P(G_m)=product_i(1-eta_i)` and `M=0`. When all survival factors are positive, saturation means every `q_i=eta_i`. No masking alone is insufficient when the budgets are loose.

### Ways to discharge the hypothesis

1. **Direct execution-law certificate.** Measure or prove (H) under the declared joint input/build law. Finite exhaustive counting certifies the finite model only; empirical estimates need uncertainty bounds.
2. **Uniform conditional kernel bound.** For every admissible correct-prefix history and reachable input state, the conditional probability that the next transition leaves the correct semantic class is at most eta_i. Averaging over histories proves (H). This stronger hypothesis accommodates adaptive choices. For a completely deterministic fixed map at a fully specified token, failure is zero or one; a nontrivial pointwise probabilistic bound needs remaining randomness or a distributional, rather than tokenwise, contract.
3. **Independent relevant success events.** Mutual independence of the actual stage-success events with the correct marginal bounds is sufficient. Pairwise independence is insufficient for arbitrary chain length. Independence of different input elements is a different assertion. Distinct seed names establish nothing, and independent seeds still require per-input/representation guarantees and appropriate independence from the stage's input. A pointwise-over-input guarantee averaged over an independent downstream build proves an average-over-builds bound when upstream selection is independent of that build; it need not hold after fixing the build.
4. **Transfer a reference guarantee.** Let `mu_i` be the reference law used to certify average failure eta_i, and `nu_i` the actual law entering stage i conditional on `G_(i-1)`. Both laws must include the semantic input, token, and any build/hidden state influencing the same evaluation kernel. With failure function `r_i` in `[0,1]`, if `TV(nu_i,mu_i)<=delta_i`, then `E_nu r_i <= eta_i+delta_i`; insert `min(1,eta_i+delta_i)` into (H). Proof: for finite laws, the signed mass difference against a bounded function is at most the total positive signed mass, namely TV. Alternatively `nu_i <= c_i mu_i` pointwise gives `E_nu r_i <= c_i eta_i`. No support domination or distance control means no such transfer. These are ordinary probability inequalities.

Freshly rerandomizing the representation may repair the conditional token law given a latent value. It does not ensure the latent value has the reference distribution, or erase dependence on a reused build. If the execution law factors as `r(y)q(c|y)` and the reference as `pi(y)e(c|y)`, then

`TV(r q, pi e) <= TV(r,pi) + sum_y r(y) TV(q(.|y),e(.|y))`.

Insert the intermediate distribution `r(y)e(c|y)` and apply the triangle inequality. Thus latent-law shift and representation-law shift are distinct costs. The relevant r and q are conditioned on earlier success, not just unconditional pushforwards.

### Explicit finite counterexamples

All table witnesses in `config.json` are total deterministic maps; probabilities are exact rational source masses. They concern correctness only. Relabeling finite tokens with a secret permutation preserves these calculations but does not by itself establish any privacy claim.

| Witness | Standalone errors | Final error | Invalid advertised product |
|---|---:|---:|---:|
| Latent distribution shift | 0, 1/4 | 1 | 1/4 |
| Representation distribution shift | 0, 1/2 | 1 | 1/2 |
| Incompatible codecs of identical width | 0, 0 | 1 | 0 |
| Disjoint failures / survival conditioning | 1/4, 1/4 | 1/2 | 7/16 |

**Latent shift.** Tokens and semantic values are `{0,1,2,3}`, with identity codecs. The first latent and concrete map is the constant zero. The second latent map is identity; its table sends 0 to 1 and fixes 1,2,3. Its uniform standalone error is 1/4, but every chained input is its failing value 0. Independent unused seed variables could be adjoined without changing this counterexample.

**Representation shift.** The intermediate latent value is always 0 and has two valid encodings, tokens 0 and 1; the decoder maps both to 0. The first map always outputs token 0, correctly. The second latent map returns 0, but its table sends token 0 to token 2 (decoded as 1) and token 1 to token 0 (decoded as 0). Uniform standalone representation error is 1/2; chain error is one. Both stages agree on token meanings. The remaining two-bit tokens have arbitrary total table entries as recorded in the configuration.

**Semantic incompatibility.** Both latent functions are bit identity and both concrete tables are bit identity. The first codec is `enc_1(x)=x`, `dec_1(t)=t`; the second is `enc_2(x)=1-x`, `dec_2(t)=1-t`. Both are exact on their own encoded inputs. Composition sends x to token x, which the final decoder reads as `1-x`. Bit width and populated supports agree perfectly; semantic classes do not.

**Conditioning even without a latent pushforward shift.** Let both latent functions be identity on uniform `{0,1,2,3}` with identity codecs. The first table changes only 0 to 1; the second changes only 2 to 3. Both standalone rates are 1/4 and the ideal intermediate law is still uniform. The chain fails on `{0,2}`, so its error is 1/2. Conditional on the first stage succeeding, the second fails with probability 1/3. The conditional bound gives exactly `1-(3/4)(2/3)=1/2`. Calling the product an improvement over the union bound without stronger hypotheses is invalid: the actual failure events here are disjoint and the union bound is sharp.

**Masking with independent errors.** Two independent bit-flip stages each flip with probability 1/4 while approximating identity. Any-error probability is `7/16`; final error is exactly one flip, `3/8`; the `1/16` two-flip probability is masked. This illustrates why independence does not justify equality for final error. With three pairwise-independent failure bits `(U,V,1 XOR U XOR V)` from two fair independent bits, at least one failure always occurs, whereas the product of the marginal success probabilities is `1/8`. Mutual, rather than pairwise, independence is needed to infer the product from marginals. The latter observation is proved by its four outcomes and tested in Round 2.

## Round 2: adversarial checks, exact experiment, and source comparison

Round 2 challenged the hypothesis using same-width/different-codec maps, conditioning on upstream survival, absorbing failures versus masking, zero-probability prefixes, and rates zero or one. The finite harness also exhausts all 256 pairs of total one-bit concrete maps and one-bit latent maps with identity codecs; it checks the prefix product recurrence, the final-error bound, and exact masking accounting. The four configured witness scenarios are independent integration tests through the same evaluator. Input validation tests cover malformed laws and table/interface dimensions. The pairwise-independence witness and reference-distribution TV transfer are checked separately. Coverage reports describe Python execution coverage, not proof coverage. Recorded results are in `results.json`, `tests.log`, `coverage.txt`, and `coverage.json`. All 11 tests passed. `exact.py` reached 100% statement and branch coverage (80 statements, 34 branches). The fixed-table worked example checked all 2,000,000 input representations and counted exactly 79,004 failures.

### Comparison with primary prior art

| Source | Relevant result and assumptions | Relation to this packet |
|---|---|---|
| Corrigan-Gibbs, Devadas, Kalai, Zeldovich, MIT 6.S060, *Probability Review*, 2021, sections 1.3-1.4, [course handout](https://6s060.csail.mit.edu/2021/handouts/Probability-Review.pdf) | Chain rule uses conditional event probabilities; union bound sums probabilities of events on one probability space without independence. | The retained theorem is a direct application. Standalone errors measured under other laws cannot be substituted for those event probabilities. |
| Barthe, Gaboardi, Gregoire, Hsu, Strub, *A Program Logic for Union Bounds*, ICALP 2016, Definition 2 and Figure 1, [publisher DOI](https://doi.org/10.4230/LIPIcs.ICALP.2016.107), [primary PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.107/LIPIcs.ICALP.2016.107.pdf) | Validity bounds failure for every starting memory satisfying the precondition. The sequential rule matches the first postcondition to the second precondition and adds budgets. | Its statewise condition is stronger than an average on a special reference law. Semantic token classes serve the analogous interface obligation. This is a comparison about correctness composition only; it imports no privacy definition. |
| Barthe, Espitau, Gaboardi, Gregoire, Hsu, Strub, *A Program Logic for Probabilistic Programs*, ESOP 2018, Figure 3 and section 6.2, [author-hosted paper](https://cs-people.bu.edu/gaboardi/publication/BartheEtAl18esop1.pdf) | Ellora uses assertions about state distributions; its sequence rule carries the intermediate assertion between commands. It embeds the union-bound logic. | The complete incoming law, including correlations, is a natural compositional specification. Our elementary finite statement does not provide Ellora's general logic, loop rules, proof assistant, or completeness result. |

These sources establish that the product/union-bound mathematics and distribution-aware program composition are prior art. The useful local contribution is correction of this manuscript's assumptions and a reproducible set of witnesses. This limited search is not a comprehensive novelty survey; no novelty is claimed for the formulas or witnesses.

### Concrete recommendation for the clean book

Retain a short proposition titled **Correctness under conditional stage bounds**, with the semantic-interface paragraph and hypothesis (H) immediately before the displayed product. Retain the three-line prefix-probability proof. Call the result an elementary application of the conditional-probability chain rule. State separately that total tables compose as functions on tokens. Do not claim that all four cipher-map properties, especially distributional properties or confidentiality, follow from totality.

Keep Property 3's existing standalone average definition if it serves the book, but label its reference input and representation laws and distinguish its rate from the execution-conditional budgets used in the proposition. Add the four-point latent-shift example directly after the proposition to prevent readers from identifying them. Put representation shift and codec incompatibility in a worked interface example or exercise with answers. Appendix A should state that across-element Bernoulli independence does not imply across-stage independence; remove the claim that changing equality to inequality is a new refinement.

For the three-stage worked example, use the explicit synthetic fixed-table construction below, and say it illustrates correctness accounting, not hiding. With certified conditional budgets `(0.01,0.02,0.01)`, the error bound is exactly `19751/500000 = 0.039502`, and success is at least `0.960498`. Round these only with an approximation sign. Describe the table entries as **upper bounds on error**, rather than measured errors or exact equalities.

**Worked construction with fixed maps.** The latent value is a bit v and every latent function is identity. A token carries `(v,r_1,r_2,r_3,b)`, where each `r_i` is an integer from 0 to 99 and b is a bad flag. Encode v by sampling all three r's independently uniformly and setting b=0. The decoder returns v when b=0 and bottom otherwise. Stage i keeps v and the r's and sets b to one if it was already one or `r_i < a_i`, with `(a_1,a_2,a_3)=(1,2,1)`. This is a total fixed table on a finite domain; embed in a fixed-width bit space by making unused encodings map to a chosen bad token. Each stage's standalone uniform-representation error is `a_i/100`. Prior survival restricts only earlier r's, so the next r remains uniform; (H) follows. The bad flag is absorbing, hence final error equals `1-(99/100)(98/100)(99/100)`.

The experimental flag model enumerates the eight equivalence classes determined by whether each r_i is below a_i, with their exact multiplicities divided by `100^3`; an additional test exhausts all 2,000,000 `(v,r_1,r_2,r_3)` input representations of the fixed maps. The bad flag and value are visible in this illustrative encoding, so no confidentiality or cryptographic implementation claim is made. Replacing the flag with XOR flips yields the masking control. This construction is authored for this packet as an instructional example, not taken from a cited cipher-map implementation.

Back-port the same assumption repair to spine Property 4, section 1A's cross-stage inference, section 3's equality and rerandomization paragraphs, and any chapter dependency. C-12's resolved status currently tracks only the equality-to-inequality issue and should not be read as closing the conditional-distribution gap. The stale Chapter 4 notes claiming the spine still uses ambient uniformity also need a separate editorial cleanup; no source edits are made here.

## Reproduce

From this directory:

```bash
python3 -m unittest -v test_exact > tests.log 2>&1
python3 exact.py > results.json
COVERAGE_FILE=.coverage python3 -m coverage run --branch --source=exact -m unittest test_exact
COVERAGE_FILE=.coverage python3 -m coverage run --append --branch --source=exact exact.py > /dev/null
COVERAGE_FILE=.coverage python3 -m coverage report -m > coverage.txt
COVERAGE_FILE=.coverage python3 -m coverage json -o coverage.json
```

No third-party dependency is needed to run experiments or tests; coverage.py is optional and was already installed. There is no sampling seed: every reported finite probability uses integer counts or Python `Fraction`. `config.json` records complete tables, decoders, initial laws and standalone reference laws. `source-pins.json` records the source assessment provenance. Tests are limited to this packet; unrelated repository integration tests and manuscript builds are not claimed because no implementation or LaTeX was changed.

## Outcome, limits, and publication readiness

The bounded investigation is complete after two rounds. Retain the conditional correctness proposition, its elementary proof and a fully specified worked example; withdraw any implication from standalone average rates alone. There is no remaining mathematical gap in this finite-chain proposition. Applying it to a real cipher-map construction still requires certified compatible interfaces and execution-conditional distributions, including build selection, repeated/adaptive queries and any adapters. Fresh-query ensemble assumptions must be checked before transferring to fixed tables. Long-running loops and unbounded stopping are outside this finite-m theorem.

This packet is suitable as internal correction evidence. Before publication integrate the corrected statements and dependencies, pin the final source/artifacts, rebuild and inspect the monograph, settle its licensing and author approval, and cite primary prior art. A separate DOI for these elementary composition corrections is not recommended; include them in the coherent monograph correction/reproduction packet if that work is authorized for archival release. No deposit, commit, push, or publication was performed here.
