# Construction-aware acceptance allocation: primary-source overlap

Date: 2026-10-14. Selective fresh reading, not an exhaustive priority search.
Source inspection records and proposed additions/updates are in
[`allocation-source-additions.json`](allocation-source-additions.json). Nothing
was merged into `research/sources.json`. Archived sources were read only.

**Assessment:** neither finite decoder-region allocation, the Bayes objective,
seed rejection, nor an exact finite resource-allocation optimizer is established
as new. The strongest bounded candidate is a reproducible empirical study of
the tradeoff and failure of ideal laws in one pinned, noncryptographic native
evaluator. A negative result is a valid outcome. The specialized binary solver
can support that study without being advertised as a new general optimizer.

## Matched problem and concrete construction

Write `D=2^w`, choose positive integers `k_y`, and set `alpha_y=k_y/D`,
with `sum k_y=E<=D`. Member outputs decode correctly. The observer sees the
decoded tuple, using public decoder regions; additional artifact observations
require their own likelihood model. Under the stated independent uniform
nonmember-output model,

`A(k)=1-sum_y min(pi*p_y,(1-pi)*(k_y/D)^t)`.

Training counts `n_y` are distinct from query prior `p_y`. Independent uniform
candidate outputs would make seed success
`B(k)=product_y (k_y/D)^n_y`, with ideal expected trials `1/B`. Positive regions
are a correctness requirement, not an optional regularizer.

The selected pilot has two labels, `w=8`, `E=256`, `pi=1/2`, `t=2`, and
`B>=1/16`. Its three cases vary query prior then training composition:
`(p,n)=((1/2,1/2),(1,1))`, `((3/4,1/4),(1,1))`, and
`((3/4,1/4),(1,3))`. It reuses immutable historical `bernoulli::hash_map<H,D>`
evaluation with a new research-only bounded rejection builder and a facade
over pinned native FNV plus SplitMix code. This is not execution or repair of
the broken archived builders. Historical construction architecture and current
builder correctness are separate provenance questions.

## What the closest originals already supply

| Original and inspected location | Concrete overlap | Boundary under the pilot assumptions |
| --- | --- | --- |
| [Jendal, Kuhn and Massey (1990)](https://www.isiweb.ee.ethz.ch/archive/massey_pub/pdf/BI316.pdf), §3, paper pp.4–5 / PDF pp.4–5 | Fixed-width word space partitioned into disjoint classes; integer homophone counts proportional to source probabilities; uniform encoding within each class. | Frequency flattening differs from binary membership accuracy under a public decoder. Arbitrary finite masses are nevertheless an established coding family. |
| [Smith (2009)](https://cs.au.dk/~askarov/lbs-course/2017/reading/fossacs09.pdf), §5 Definitions 1–3, paper pp.296–297 / PDF pp.9–10 | Posterior guessing vulnerability is the sum over observations of the largest prior-weighted channel probability. | The local closed form substitutes one particular member/nonmember channel. Extra observations or dependent repetitions change that channel. |
| [Khouzani and Malacaria (2018)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7513200/), §§2.3–4, Equation (7), Propositions 3–4 | Prior-aware leakage minimization with prohibited input/output pairs and an expected utility threshold; convex channel optimization includes min-entropy. | Their channel variables form a convex family with affine constraints. Product tuples, finite masses, and nonlinear seed budgets restrict the pilot's feasible channels; their convexity theorem does not transfer to this parametrization. |
| [Bell et al. (2026), v1](https://arxiv.org/html/2603.04199v1), §3.4 Equations (13)–(15) | Finite releases can encode optimal legitimate/adversarial decision pairs, subject to linear obedience constraints; risk becomes an LP. | That recoding can leave the admissible codec family. Their exact finite-release result is a comparator, not an optimizer for fixed-width product channels. |
| [D'Ambrosio and Martello (2011)](https://www.lix.polytechnique.fr/~dambrosio/Hdr_Claudia.pdf), reprinted original, PDF pp.214–215 / journal pp.505–506, §1 and §2 selectively | Separable, possibly nonconvex integer resource allocation; tabulated profits/costs and construction heuristics already exist. | The original has one capacity constraint and nondecreasing costs; the local sum constraint plus decreasing logarithmic seed cost is not that model unchanged. Their heuristic is not an exact guarantee. |
| [Ghassemi-Tari, Hendizadeh and Hogg (2018)](https://journalcjast.com/index.php/CJAST/article/download/1790/3580/3595), §§3–4, pp.4–7 | Exactly one finite alternative per class, multiple resources, depth-first branch-and-bound, and profit/resource dominance. | This is the stronger optimizer-family match after the reduction below. The paper's do-nothing alternative is not a positive-support codec choice; no unmodified algorithm-performance guarantee is imported. |
| [Talbot and Talbot, Bloom maps (2007 preprint)](https://arxiv.org/pdf/0710.3246), §2 Theorem 1 proof; §3 constrained allocation, PDF pp.3–5 | Value-frequency-dependent false-positive allocation and cross-entropy storage cost; optimal filler proportions equal training-value frequencies in the counting bound. | Their `p` describes stored label frequencies. The pilot separately supplies a query prior and optimizes membership accuracy. Simple Bloom maps also allow misassignment, unlike exact member correctness here. |
| [Esposito, Graf and Vigna, RecSplit (2020)](https://arxiv.org/pdf/1910.06416), §§4–5.2 | Search an enumeration of independent random hash functions; retain a successful index; success counting yields reciprocal expected trials and geometric index encoding. | RecSplit requires bijections or prescribed counts, not fixed per-key label correctness. Its splitting probability includes a multinomial factor; that factor must not be added to the pilot's prescribed-label `B`. |
| [Lehmann, Sanders, Walzer and Ziegler (2025)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol351-esa2025/html/LIPIcs.ESA.2025.109/LIPIcs.ESA.2025.109.html), §1 Definition 1, Equation (1), §1.1, Theorem 7 | General seed-search/encoding over Bernoulli processes explicitly separates inspected trials from stored seed bits. | Its independent-process assumption is idealized. Full Consensus has a conditional good-event performance guarantee; this pilot uses ordinary bounded rejection, not Consensus. |

Short inspected excerpts: Jendal et al. call counts “proportional to the
probability”; Smith calls vulnerability “the complement of the Bayes risk”;
the 2025 seed-search paper assumes “uniformly random and independent hash
functions”. These phrases identify overlap, not proof of native assumptions.

Fresh D'Ambrosio–Martello access closes the earlier record's blocked full-text
gap: the author's HDR contains the original article, not merely a survey
summary. The Darmstadt 2021 MMKP download instead returned an anti-bot page;
its inaccessible algorithm was not used as evidence. Cloudflare's same-named
`entropy-map` was inspected enough to distinguish its fingerprint MPHF seed
search from this decoder-region construction; the name is not a novelty match.

## Exact finite optimizer reduction: an explicit overlap argument

The following is our direct mapping of the stated model, not a claim that any
source prints the cipher-map objective. For every label `y` and admissible
integer `k`, introduce a binary alternative `z[y,k]`, choosing exactly one per
label. Its reward and two resource consumptions are

`r[y,k]=min(pi*p_y,(1-pi)*(k/D)^t)`,
`a[y,k]=k`, `c[y,k]=-n_y*log(k/D)`.

Maximize `sum r*z`, with `sum a*z<=E` and
`sum c*z<=-log B_min`. This is finite multiple-choice multidimensional
knapsack with nonnegative resource coefficients. Contiguous positive choices
make the `<=E` and `=E` optimum values equal: distribute any unused budget;
each reward is nondecreasing and seed success cannot decrease. That saturation
argument must be reconsidered for restricted prefix-length choices or other
construction costs. Tabulation has `O(|Y|E)` alternatives, exponential in the
bit length of `E`; it is not a polynomial-size reduction in width `w`.

The reduction does not justify rounded-log feasibility tests: `log(k/D)` can
be irrational and near-threshold rounding can change the feasible set. Keep
the exact rational product comparison as the acceptance certificate. Exact
enumeration, branch-and-bound, and Pareto-state dynamic programming are
standard baselines; a codec-specific implementation does not create algorithmic
novelty by changing coefficient meanings.

For the selected binary specialization, the product constraint has an interval
of feasible integers because its logarithm is concave in `k`. Between the two
likelihood caps, overlap is a convex sum of power terms, so maxima occur at
interval endpoints or integers adjacent to cap breakpoints. This is an
elementary structural specialization. It can explain a bounded-candidate
optimizer and comparison with all 255 positive allocations. The literature
search has not established original priority for that specialization, and the
local project should not claim it from absence of an identical formula.

## Native randomness, storage and observer boundaries

The historical [Entropy Maps post](https://queelius.github.io/post/entropy-map/)
already describes single-seed and bucketed search for hashes that decode every
training key correctly. Its `Algorithms` and `Two-level hash function
evaluation` sections were freshly inspected using direct HTTP and structured
HTML extraction, after the web tool omitted that tail; they also occur in the
local foundations copy. The live page lists a 2024 date and 2026 update, so this
review does not backdate every current algorithm sentence to 2024.
The current [author LaTeX source](https://raw.githubusercontent.com/queelius/bernoulli_data_type/master/papers-latex/entropy-maps-paper/main.tex)
was freshly read selectively for §Implementation Algorithms. It confirms the
existing architectural family, not every theoretical claim in that manuscript.

For a single ideal Bernoulli process, success `B` gives expected tested seeds
`1/B`; after a cap `L`, success probability is `1-(1-B)^L` and expected tested
seeds is `(1-(1-B)^L)/B`. These are elementary controls, not measurements of
hash evaluations or wall time. Early termination within a trial changes the
number of native evaluations. A finite seed field and its serialized metadata
cost are also not automatically `-log2 B` bits. The 2025 SSEP formulation
already distinguishes optimal seed encoding from storing the first-success
geometric index, so a new space claim must charge the actual representation.

[RFC 9923 (February 2026)](https://www.rfc-editor.org/rfc/rfc9923.html),
§§1.2–1.4 and §2, identifies FNV as noncryptographic and describes diffusion
limitations. [Steele, Lea and Flood (2014)](https://gee.cs.oswego.edu/dl/papers/oopsla14.pdf),
Introduction and §8, describe SplitMix as a finite-state deterministic PRNG
and explicitly exclude cryptographic uses. Combining these components does
not establish independent uniform hash outputs. The pilot is a computational
data-structure experiment, not evidence for one-way trapdoor confidentiality.

A successfully selected fixed native seed can induce a biased or dependent
nonmember law, even if the pre-selection ideal model was uniform. An ensemble
average over constructed seeds cannot substitute for the fixed public artifact's
joint decoded tuple law. The training-conditioned seed ensemble, finite query
population, query distribution, and independence between separate maps must all
be specified. Replicate identifiers from a seeded pseudorandom generator do not
prove mathematical independence. Neither Bayes/QIF nor ideal seed-search
sources rescue a score computed from the wrong joint law.

## Bounded contribution and decisive comparisons

The usable candidate is: **for a pinned binary range codec and declared
decoded-tuple observer, quantify how a query-aware allocation changes observed
attack accuracy and bounded native construction work relative to uniform and
training-proportional allocations, while auditing ideal versus fixed laws.**
This is an empirical candidate, not established publication novelty.

Compare all methods on the same positive finite masses, member-correctness
requirement, seed cap, hash facade, and charged metadata. Include an exhaustive
finite optimizer as the guarantee control. Changing `p` while retaining `n`,
then changing `n` while retaining `p`, distinguishes observer design from
construction efficiency. Report failure rates and tested seeds/evaluations,
not only successful-build averages or `1/B`. If optimized ideal masses fail
to improve native observer accuracy, or realistic costs erase gains, preserve
that result. A useful explanation of the discrepancy is stronger than asserting
novelty for the already-known ingredients.

No primary source inspected here was shown to solve the exact pilot's native
FNV-plus-SplitMix conditioned finite-query law. That is a coverage statement,
not an absence-of-prior-art claim. Broader parameter families, cryptographic
hash replacements, richer observers, or asymptotic claims need a new matched
analysis and literature pass.
