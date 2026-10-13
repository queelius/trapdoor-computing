# Direction 2: observer-aware acceptance allocation

Status: corrected theory and exact finite optimization pilot. A substantive
construction/algorithm contribution and its novelty remain unestablished.

## Precise question

For a public codec, exact member correctness, output prior p, membership prior
pi and t independent nonmember outputs, choose finite acceptance-region sizes
to minimize the best observer's membership accuracy. Which tradeoffs survive
positive representation support, finite width and a construction budget?

For the allocation model, assume each nonmember raw output is uniform over
the `2^w` words. Choose positive integers k_y with total E at most `2^w`, giving
`alpha_y=k_y/2^w`. Training-label counts n_y determine the ideal seed-trial
success `B=product_y alpha_y^n_y` under independent uniform candidate outputs.
Impose an exact rational lower bound on B. Query prior p and training frequencies
are separate quantities. `1/B` assumes independent candidate seeds and is an
ideal search-work surrogate, not measured native build time.

The general channel formula below does not require uniform raw outputs. In that
broader model, zero nonmember probability for a label does not imply an empty
decoder class; the study includes an executed total-map counterexample.

## Closest work under matched assumptions

Bayes vulnerability is established [QIF](https://cs.au.dk/~askarov/lbs-course/2017/reading/fossacs09.pdf);
decision-specific gains are established [generalized leakage](https://meals-project.eu/sites/default/files/gleakage_0.pdf).
Generic finite release design also has a decision-pair LP formulation in
[Bell et al. (2026), §3.4](https://arxiv.org/html/2603.04199v1).
The local product filler law and integer regions restrict that release family.
The resulting resource-allocation problem must be compared with established
[nonlinear knapsack methods](https://doi.org/10.1016/j.cor.2010.07.010), not
presented as new merely because its costs arise from a codec.

Entropy/membership storage results also overlap [Bloom maps](https://arxiv.org/pdf/0710.3246).
Single-prefix and arbitrary range partitions are different feasible families:
two positive prefix classes filling the whole space force lengths `(1,1)`;
an arbitrary finite range partition can realize uneven dyadic masses.

## Corrected result and tested evidence

The [distribution audit](../reviews/2026-10-13-distribution.md) derives

`A* = 1 - sum_y min(pi*p_y, (1-pi)*alpha_y^t)`.

This is optimal for the declared decoded tuple. Extra artifact observations can
increase attack accuracy. The manuscript's rule accepts every valid coincidence;
it is optimal only when member likelihood dominates at every such outcome.
At balanced prior, `p=(.99,.01)`, `alpha=(1,1023)/1024`, `t=2`, that rule scores
about `.500976`, while Bayes accuracy is about `.9949995`.

The unconstrained balanced-prior relaxation has an elementary capped-majorization
solution. It is a useful baseline, not a new foundational optimizer. Zero-size
regions can make its optimum infeasible for a correct codec.

The [exact study](../experiments/observer-design/README.md) compares the formula
with full joint likelihood tables and optimizes positive integer allocations.
For binary uniform p, membership prior `pi=1/2`, t=2, width eight, total
acceptance budget `E=256` and training counts `n=(1,1)`, the unconstrained positive optimum is
`(75,181)/256`, accuracy `46343/65536`. Requiring `B >= 6/25` moves the optimum
to `(103,153)/256`, accuracy `48527/65536`. These are exact finite pilot results,
not an asymptotic algorithm or a measured backend advantage. Ties and additional
scenarios are retained in the saved results.

A separate private-decoder control shows that identical public identity maps
and token histories can hide different latent joint distributions, even MI zero
versus one. The existing realized-recovery script calls trusted decoding; it
does not establish untrusted recovery. These controls concern identifiability
under a different observer and are not pooled with the public-codec experiment.

## Contribution target, falsifier and next experiment

Seek a constructive finite-code allocation method with an exact or approximate
optimality guarantee and measured build/space/attack tradeoffs. Compare it with
uniform allocation, probability-proportional allocation, the continuous bound,
and a standard discrete optimization baseline on the same feasible set.

Falsifiers: the reported Bayes score differs from full-channel inference; the
chosen regions violate correctness/width constraints; actual costs erase the
advantage; or known algorithms provide the same guarantee and capability.
Changing the observer, allowing an unavailable decoder, or averaging over hidden
build randomness cannot rescue a failed fixed-observer claim.

Next, implement one concrete finite range-codec allocation with two or three
labels and compare measured construction work against B. Add shared/biased
filler-output controls to expose independence failures. Complete a focused
backward/forward literature search for this exact constrained problem before
making a contribution claim. Public-only latent recovery is a separate bounded
follow-up, requiring specified auxiliary information and an identifiable target.
