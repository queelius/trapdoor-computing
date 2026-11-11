# Distribution, recovery, and adaptation contribution audit

Date: 2026-10-13. Read-only review for the doctoral-prospectus audit. Repository paths below are relative to `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai` unless explicitly marked **original checkout**. No repository or archive files were changed.

The strongest concrete opportunity is a corrected, operational **Bayes-optimal acceptance-allocation problem with finite representation and storage constraints**. Its unconstrained solution is elementary, so novelty should attach, if established, to the constrained construction/algorithm and validated tradeoff. The headline joint-recovery result currently skips identifiability, and its realized experiment supplies trusted secrets to the estimator. Adaptive retuning is a research proposal, with a useful unresolved compatibility/storage problem; it is not an implemented or proved contribution.

## Exact reading coverage

“Full” below means the whole named text was inspected, not that every reference or empirical result was independently reproduced.

| Material | Coverage |
|---|---|
| Root `CLAUDE.md`; local guidance for cipher-maps, maximizing-confidentiality, adaptive-trapdoor, monograph; original library `src/cipher-maps/CLAUDE.md` | Full. Local claims of proof verification were treated as claims, not verification evidence. |
| `foundations/entropy-maps.md` | Full, 177 lines. Historical entropy allocation, hash-prefix construction, confusion matrices, Bayesian inference, seed/bucket search. |
| `papers/maximizing-confidentiality/main.tex` | Selective but extensive: lines 40–1220, 1372–1653, 1783–2250. Includes definitions, multiplicity, noise/Fisher information, joint leakage and lower bound, compression/finite-sample validation, granularity, recovery experiments, case study and conclusion. Not audited: preamble 1–39, FPR-specific 1221–1371, experiments 1654–1782, separate CSF variant. |
| `papers/cipher-maps/paper/cipher_maps.tex` | Selective: 1028–1172 acceptance predicates and leakage/length discussion; 1240–1275 storage derivation excerpt; 1696–1770 granularity; 1840–2150 coincidence, geometry and randomized defense; 2738–2780 integer-code frontier. Other sections located by search only. |
| `papers/adaptive-trapdoor/paper/main.tex` and five files under `notes/` | Full: main 82 lines; motivation 52, open questions 70, plan 51, preliminary results 62, related work 33. The manuscript is a skeleton with TODO sections. |
| `monograph/book/chapters/ch03-cipher-maps.tex`, `ch09-marginal-scale.tex` | Full, 317 and 207 lines respectively. |
| Existing `research/{novelty-assessment,related-work,theory-notes}.md` | Full; used to avoid recasting established homophonic allocation, finite QIF and marginal-entropy caveats as new findings. |
| `formalism/cross-paper-consistency.md` | Selective through line 170, including image-relative uniformity resolution C11. |
| `.papermill/state.md` in maximizing-confidentiality and adaptive-trapdoor | Full. Cipher-maps state: current-status/initial history portion only, not full history. |
| **Original checkout** `src/cipher-maps/experiments/realized_attack.py` | Full, 243 lines; implementation-level verification of which party's secrets the estimator receives. |
| **Original checkout** `src/cipher-maps/docs/archive/experiments-v0/online_adaptation.py` | Selective, lines 1–235 and search inventory. Historical provenance only; not run against the current library. |

No broad archive search, manuscript rebuild, library integration tests, or rerun of published large experiments was performed. This audit changes no implementation. Exact finite counterexamples and an independent small allocation enumeration were run successfully in `distribution-checks.py`; results are in `distribution-checks.json`.

## Ranked findings

### 1. Joint estimation needs identifiable labels or partitions; the realized attack currently gets trusted secrets

**Existing claim and evidence.** Maximizing-confidentiality `main.tex:1028` calls aggregation to the latent alphabet immediate for canonical outputs and says the noncanonical output partition can be learned. The proof at `:1057` supplies only the standard multinomial plug-in rate. This is a labeled-distribution estimation argument, not an identification argument. The threat model at `:386` places encoder/decoder secrets with the trusted party; the monograph makes the latent function's domain, codomain and rule private at `ch03-cipher-maps.tex:24`.

For canonical outputs, the observed matrix is the latent matrix **up to unknown row/column permutations**. That is enough to estimate permutation-invariant properties such as mutual information, but does not identify a named plaintext joint. For example,

\[
P=\begin{pmatrix}.4&.1\\.1&.4\end{pmatrix},\quad
P'=\begin{pmatrix}.1&.4\\.4&.1\end{pmatrix}
\]

have uniform marginals and TV distance .6. A hidden relabeling of the second output makes their observed laws identical. Under these two equally possible labelings, any estimator of the **labeled** joint has worst-case expected TV error at least .3 for every sample size. This objection does not apply if the target is explicitly the matrix modulo independent permutations.

Noncanonical outputs create a stronger failure than label naming. Let the public input be uniform on four tokens, and let **both public maps be the identity**. The first private output decoder is the first bit. The second private decoder is either the first bit or the second bit. Each decoder has two equally sized representation classes, each output token law is exactly uniform, and correctness is exact for the corresponding latent functions. Public artifacts and all token histories have the same distribution in the two worlds, but the latent joint is respectively diagonal with masses (.5,.5) or uniform on four pairs: latent MI is respectively 1 or 0 bits. TV between latent joints is .5. Thus no amount of these observations identifies even latent MI without a partition/decoder restriction. This is an abstract-map countermodel under the stated private-function model, not an attack claim about a more restrictive random-oracle implementation. If the intended theorem assumes a public latent function or identifiable codec family, it must state and use that condition.

The purported construction-level validation at `main.tex:1959`–`:1978` does not resolve this. In the **original checkout**, `src/cipher-maps/experiments/realized_attack.py:98`–`:103` evaluates the public map, uses `ts_x.seed` to unmask its output, and calls `ts_y.decode`. The attack receives `ts_x`, `ts_y1`, and `ts_y2` at `:106`, calls this helper at `:117`–`:118`, and then counts decoded latent pairs at `:126`. It verifies trusted decoded multinomial sampling, while the paper describes recovery by the untrusted machine. The helper's own docstring correctly labels it “Untrusted apply + trusted unmask + decode.”

Two additional limiting cases matter: (a) exact canonical MI equality and the decoder-based DPI inequality at `:1021`–`:1027` require exact correctness; “up to eta” at `:1045` does not prove the same inequalities with errors; (b) the universal downstream nonuniformity assertion at `:1035` and TV lower bound at `:1062` fail for a downstream projection onto an already uniform marginal. Deterministic processing can erase correlation. Also, `:1980`–`:1990` promotes empirical corruption bias to a universal eta recovery floor. A known invertible binary error channel with error .1 maps source probability .25 to .30 and can be deconvolved back to .25; an error upper bound alone supplies no nonzero asymptotic lower bound.

**Validity:** ordinary labeled multinomial rates and exact canonical MI invariance are sound under their conditions. Untrusted semantic/partition recovery and the universal downstream and eta-floor conclusions are unproved or false as stated.

**Novelty:** the \(\sqrt{m/N}\) rate is classical [R1]. The genuinely necessary reduction is missing. Joint-column inference is established prior work with explicit auxiliary-distribution and alignment assumptions [R5]. A precise identifiability theorem or impossibility classification could be useful, but this audit does not establish its priority.

### 2. The coincidence formula is correct for its rule; optimal defense requires a different, prior-dependent objective

**Existing claim and evidence.** The public-codec, exact-correctness coincidence theorem at core `cipher_maps.tex:1866`–`:1936` correctly computes the accuracy of declaring membership whenever every decoded output agrees on a non-bottom value. The geometric corollary at `:1974`–`:1984` optimizes that rule and permits concentration on one output, including zero acceptance for the others. The deployment advice at `:2002`–`:2008` extends this to choosing a defensive codec.

Let \(p_y\) be the conditional distribution of the member's latent output and \(q_y=\prod_{i=1}^t\alpha_i(y)\) the filler probability of the all-\(y\) observation. With member prior \(\pi\), the **Bayes-optimal accuracy from the decoded tuple** is

\[
A^*=1-\sum_y\min\{\pi p_y,(1-\pi)q_y\}.
\]

All off-diagonal/bottom observations identify filler; on diagonal \(y\), the optimal decision compares the two prior-weighted probabilities. The paper's rule is Bayes-optimal precisely when \(\pi p_y\ge(1-\pi)q_y\) for every represented \(y\). At balanced prior and homogeneous Shannon allocation \(\alpha=\varepsilon p\), this condition holds. It need not hold for other concentrated partitions. This formula is a lower bound on a stronger attacker's accuracy if additional public information is available.

A finite, realizable example: \(p=(.99,.01)\), \(\alpha=(1/1024,1023/1024)\), \(t=2\), \(\varepsilon=1\). Both output regions are nonempty and realizable by width-10 range partitions. Coincidence accuracy is .5009756, but Bayes accuracy is .9949995. The bad codec nearly defeats the designated rule while leaking membership to the likelihood rule.

**The unconstrained correction is elementary.** At balanced prior with homogeneous instances, minimizing \(A^*\) is maximizing \(\sum_y\min(p_y,\alpha_y^t)\), subject to \(\sum\alpha_y=\varepsilon\le1\). Set caps \(c_y=p_y^{1/t}\). Since \(\sum c_y\ge1\), any over-cap mass can be moved into unused caps without reducing the objective. On the capped simplex the objective is \(\sum\alpha_y^t\). Sort caps descending and fill the largest caps completely, followed by one residual and zeros. For every \(k\), any feasible allocation's largest-\(k\) sum is at most
\(\min(\varepsilon,\sum_{i\le k}c_{(i)})\), attained by this greedy vector. It majorizes every feasible allocation, so convexity proves optimality for \(t\ge1\). This is a standard majorization application, not grounds for claiming a new foundational theorem.

For binary uniform \(p\), \(t=2\), \(\varepsilon=1\), the continuous optimizer is \((1/\sqrt2,1-1/\sqrt2)\), with accuracy \(1/\sqrt2\); uniform acceptance and the fully concentrated limit each give .75. The independently enumerated width-8 optimum is \((181,75)/256\), accuracy .7071381.

**Feasibility is the research boundary.** In the uniform-raw-output acceptance-region model, exact correctness for every represented value with \(p_y>0\) requires \(\alpha_y>0\). A continuous optimizer with zeros may therefore supply only an unattainable supremum. Width-\(n\) arbitrary regions require \(\alpha_y=k_y/2^n\) with positive integer \(k_y\); single-prefix codecs require \(\alpha_y=2^{-\ell_y}\), finite lengths and Kraft feasibility (`:1117`–`:1128`). For two positive labels and total acceptance one, a single-prefix codec permits only lengths (1,1), so the continuous binary optimum is unavailable in that family. The surrogate storage/expected length cost \(L(\alpha)=-\sum p_y\log_2\alpha_y\) diverges at zero acceptance (`:1140`, `:1264`). It must be distinguished from a proved lower bound for every retrieval representation.

**Validity:** the rule-specific theorem is correct under its stated idealizations. The Bayes formula and capped relaxation above follow directly; exact checks reproduce the examples. Unqualified concentration advice does not solve best-attacker defense or enforce representation feasibility.

**Novelty:** the elementary likelihood and majorization arguments are not a defensible novelty claim. The finite-code/space-constrained optimum, constructive algorithm and resulting membership-risk frontier are candidates only. The present core experiment at `:2739`–`:2779` studies a different TV/length objective; it does not solve this Bayes objective. This bounded search did not establish novelty for the constrained problem.

### 3. Secret-preserving adaptation has a concrete legacy-representation obstruction; generic drift estimation is already developed

**Existing claim and evidence.** Adaptive-trapdoor `paper/main.tex:44`–`:49` previews intended results, while `:53`–`:77` remains TODO. `notes/open-questions.md:8`–`:16` explicitly says current experiments rebuild all secrets and requires old `(x, rep)` keys to remain valid after retuning. The historical `online_adaptation.py:31`–`:37` confirms rebuilding; `:161`–`:175` accumulates full-history plaintext counts, and `:193`–`:200` rebuilds using new multiplicities. Retuning cadence alone cannot eliminate stale-distribution bias from those accumulated counts.

There is a simple feasibility obligation. Suppose stable encoding emits \(\mathrm{enc}(x,r)\), active indices at time \(t\) are \(0\le r<K_t(x)\), and all previously emitted tokens must remain valid **inputs for evaluation by the rebuilt explicit-key map**. In the worst case all active representatives have been emitted. The retained set must then contain \(0\le r<\max_{s\le t}K_s(x)\), with cardinality at least \(\sum_x\max_{s\le t}K_s(x)\). Moving a budget-ten allocation from (9,1) to (1,9) requires eighteen retained keys. If accepted and active supports must coincide while their total budget stays fixed, monotonic validity rules out any nontrivial change in the multiplicity vector.

This is a key-cardinality obligation for that explicit representation contract, not a universal physical-memory lower bound. A scheme can separate active sampling from accepted legacy support, expire/version tokens, or change its representation. Standalone decoding of old output tokens is a weaker obligation than preserving their validity as inputs to a rebuilt function. The proposed API must choose which contract it provides.

Under an ideal uniform-within-class sampler, \(\delta_t=\mathrm{TV}(D_t,K_t/B)\), and immediately
\[
\delta_t\le\mathrm{TV}(D_t,\widehat D_t)+\mathrm{TV}(\widehat D_t,K_t/B).
\]
An off-the-shelf drift-estimation risk therefore transfers to the first term; that transfer alone is not a new adaptation theorem. R3 establishes minimax discrete-distribution estimation under drift, and R4 adapts window selection to unknown drift/support behavior.

**Validity:** the manuscript is a proposal. The legacy-cardinality observation and the risk decomposition are valid under the explicit assumptions above. Current rebuild experiments do not validate secret-preserving retuning or public-history security.

**Novelty:** generic online estimation and cadence are crowded. A joint problem of legacy validity, finite allocation budget, update cost and the history visible to the untrusted party may have substance. No theorem, implementation or priority claim for that joint problem is established here.

### 4. The claimed universal validation cost confuses full-law estimation, testing, and trusted aggregation

**Existing claim and evidence.** Maximizing-confidentiality `main.tex:1474`–`:1484` applies the empirical-distribution error scale \(\sqrt{M/N}\), where \(M=\sum K\), then `:1487`–`:1496` promotes it to a necessary \(\Omega(M/\delta_0^2)\) query cost for any validation procedure. An estimator upper bound does not establish that universal lower bound.

For a trusted evaluator who knows the multiplicity classes and assumes the uniform-within-class sampler is correct,
\[
\delta=\tfrac12\sum_x\sum_{r<K(x)}|D(x)/K(x)-1/M|
=\mathrm{TV}(D,K/M).
\]
Thus \(\widehat\delta_T=\mathrm{TV}(\widehat D,K/M)\) has absolute error at most \(\mathrm{TV}(\widehat D,D)\), whose expectation is at most \(\frac12\sqrt{(m-1)/N}\) for \(m=|X|\), independently of \(M\) [R1]. This checks the specified sampling model; it does not discover arbitrary within-class implementation bias. Those two validation duties should be separated.

Even without private groups, testing exact uniformity against a fixed TV gap is cheaper than learning an arbitrary full distribution: Paninski's sparse uniformity test has sample scale \(\sqrt M/\delta_0^2\) at constant error [R2]. This is a hypothesis-testing result, **not** a claim that arbitrary tolerant estimation of an unknown delta has the same cost. Neither distinction is captured by the paper's universal formulation.

**Validity:** the empirical full-alphabet estimator and its observed square-root behavior are plausible under iid sampling. The extrapolation to all validation procedures is false. The structured identity is exact and checked numerically.

**Novelty:** the improved trusted estimate is a direct application of standard distribution estimation, not a new theorem. A useful evaluation protocol could separately certify the sampler, estimate source drift, and report confidence for delta; priority remains unestablished.

### 5. Fisher dilution is per observation; the bandwidth-normalized recovery claim needs a different factor

**Existing claim and evidence.** Maximizing-confidentiality `main.tex:718`–`:733` gives \(I_M\le\rho^2 C I_P\) and claims an unbiased-estimator variance multiplier of order \(\rho^{-2}/C\), while `:687`–`:695` frames the experiment as adding fillers to a fixed number of real queries. The score calculation at `:757`–`:776` is valid for one mixture observation under regularity and a parameter-independent filler law. Cramér–Rao yields an absolute variance lower bound, not a comparison against the variance of any arbitrary pure-data estimator.

There is also a sharper elementary bound. With \(M=\rho P+(1-\rho)U\), \(C=\max P/U\), and known fixed \(\rho,U\),
\[
I_M\le\frac{\rho^2 C}{1-\rho+\rho C}I_P\le\rho I_P.
\]
This follows by bounding \(P/M\) inside the exact Fisher-information sum. Information cannot increase beyond the experiment in which the real/filler indicator is revealed.

For a sharp local example, take \(P_\theta(1)=1/2+\theta\), uniform filler, and evaluate at \(\theta=0\). Per-observation FI is exactly reduced by \(\rho^2\). Holding the number \(n_0\) of real observations fixed produces \(n_0/\rho\) mixed observations, so total FI is reduced by \(\rho\), and the efficient unbiased variance inflation is \(1/\rho\). At \(\rho=.1\), this is tenfold variance inflation with tenfold bandwidth, rather than hundredfold inflation. If total observation count is fixed instead, the quadratic factor applies. The iid-mixture calculation also does not automatically cover a protocol conditioning on exact real/filler counts.

**Validity:** the per-observation inequality is sound; the interpretation conflates sampling budgets and overstates what Cramér–Rao proves. The exact Bernoulli example verifies the difference.

**Novelty:** Fisher-information privacy and estimator-variance formulations predate this manuscript [R6]. R6 concerns additive-noise design, not this exact hidden-mixture protocol; it should not be cited as proving the mixture inequality. The sharper factor here is an elementary specialization, with no priority established.

## Primary-source comparison ledger

Targeted web search was performed on 2026-10-13, followed by downloading and reading the papers themselves as PDF text. Queries covered exact titles, “distribution drift minimax estimation,” homophonic frequency smoothing, joint-column inference, and Fisher-information privacy. This is a bounded comparison, not a systematic priority search or completed backward/forward citation review. A Lacharité–Paterson FSE PDF was inaccessible; its abstract was not counted as a read primary paper. The inspected-source sections and primary URLs are recorded below; downloaded working copies are not part of the repository evidence bundle.

| ID and verified metadata/primary URL | Actual sections read | Overlap and limit |
|---|---|---|
| **R1.** Yanjun Han, Jiantao Jiao, Tsachy Weissman (2015), *Minimax Estimation of Discrete Distributions under ℓ1 Loss*, IEEE Transactions on Information Theory 61(11), 6343–6354. [Author preprint, arXiv:1411.1467](https://arxiv.org/pdf/1411.1467). | §I-A, empirical upper bound/Theorem 1, Theorem 2 and corollaries describing minimax regimes; not full proof appendices. | Classical labeled-alphabet estimation rates. It does not turn unknown private decoder classes into known observations. |
| **R2.** Liam Paninski (2008), *A coincidence-based test for uniformity given very sparsely-sampled discrete data*, IEEE TIT 54(10), 4750–4755; DOI 10.1109/TIT.2008.928987. [Author-hosted paper](https://sites.stat.columbia.edu/liam/research/pubs/sparse-unif-test.pdf). | Introduction; Lemmas 1–2; Theorem 3 and upper-bound argument; Theorem 4 and randomized-alternative lower bound; Theorem 5 selectively. | Matching sparse uniformity testing scale distinguishes testing from full distribution estimation. It does not prove a general tolerant-delta estimation rate. |
| **R3.** Alessio Mazzetto, Eli Upfal (2023), *Nonparametric Density Estimation under Distribution Drift*, ICML, PMLR 202, 24251–24270. [Proceedings](https://proceedings.mlr.press/v202/mazzetto23a.html), [author preprint](https://arxiv.org/pdf/2302.02460). | §§1–4.4: regular drift definition, Theorem 4.2, variance/drift propositions, lower-bound construction and online Theorem 4.9/proof sketch. Not full appendices or smooth-density §5. | Minimax discrete drift estimation, including rate of order \((m\Delta)^{1/3}\) in its regular online setting. No legacy-token validity or public-update privacy model. |
| **R4.** Alessio Mazzetto (2024), *An Improved Algorithm for Learning Drifting Discrete Distributions*, AISTATS, PMLR 238, 4159–4167. [Paper](https://proceedings.mlr.press/v238/mazzetto24a/mazzetto24a.pdf), [metadata](https://proceedings.mlr.press/v238/mazzetto24a.html). | §§1–2 including Theorem 2.1; §3 strategy, Algorithm 1 and Propositions 3.1–3.3; not full proof appendix. | Adaptive window/complexity selection without known drift/support parameters. Generic automatic retuning needs comparison here; cipher representation compatibility is outside its problem. |
| **R5.** Vincent Bindschaedler, Paul Grubbs, David Cash, Thomas Ristenpart, Vitaly Shmatikov (2018), *The Tao of Inference in Privacy-Protected Databases*, PVLDB 11(11), 1715–1728; DOI 10.14778/3236187.3236217. [Primary paper](https://www.vldb.org/pvldb/vol11/p1715-bindschaedler.pdf). | Threat-model discussion; §§4.1–4.2 and 5.1–5.3, including likelihood-based inference and dependent-column recovery. | Joint information strengthens inference given auxiliary distributions/alignment. §5's known auxiliary joint and recovered dependent-column mapping expose exactly what the local plug-in proof omits. Not a theorem that arbitrary private partitions are learnable. |
| **R6.** Farhad Farokhi, Henrik Sandberg (2019), *Ensuring Privacy with Constrained Additive Noise by Minimizing Fisher Information*, Automatica 99, 275–288; DOI 10.1016/j.automatica.2018.10.012. [Author preprint](https://arxiv.org/pdf/1808.09565), [publisher](https://www.sciencedirect.com/science/article/pii/S0005109818304862). | Introduction, §2 assumptions and Proposition 1, unbiased/biased estimator distinction, privacy-policy formulation and remarks. Not full optimal-noise/PDE or dynamic-system sections. | Prior FI-based privacy and Cramér–Rao reasoning. Its additive-noise mechanism differs from query-source mixtures, so exact mechanism overlap is limited. |

## Narrow next theorem/experiment

First repair the empirical evidence boundary: expose only the public map and ciphertext history to the recovery estimator, and include canonical relabeling and noncanonical repartition controls. Report labeled-joint error, error modulo permutations, and observable-cipher-law error separately. A test that calls a trusted decoder cannot establish the desired untrusted recovery claim.

For a positive contribution, formulate **one finite Bayes-allocation problem**: fix full-support \(p\), number of instances \(t\), width \(n\), integer acceptance budget \(E\le2^n\), and feasible storage allowance \(L_{\max}\). Choose positive integers \(k_y\) with \(\sum k_y=E\) and \(-\sum p_y\log_2(k_y/2^n)\le L_{\max}\) to minimize
\[
1-\tfrac12\sum_y\min\{p_y,(k_y/2^n)^t\}.
\]
The first theorem should give a constructive optimizer or approximation guarantee for a precisely chosen codec family, compared against the capped continuous relaxation. Begin with exhaustive small-alphabet verification, including the width-8 binary optimum above and skewed priors where coincidence and Bayes rules diverge. Measure actual construction/storage costs separately from the surrogate. This is narrow, falsifiable and attached to an existing mechanism. Whether its algorithmic or cryptographic formulation is novel remains unresolved and requires a dedicated primary-source search before a prospectus novelty claim.

## Integration clarification

The positive-alpha feasibility condition above uses the uniform-raw-output region model: alpha is region cardinality divided by the raw alphabet size. For a generic exact finite map, a represented label may have zero nonmember output probability even though its decoder class is nonempty. The final code review identified this distinction in the study diagnostic; the corrected study keeps arbitrary channel support separate from uniform-region realizability.
