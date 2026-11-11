# Joint correctness and composition contracts

Status: experiment design. Existing framework tests already show that a map with
uniform-input error `1/100` can have composite error one after an upstream map
concentrates on its failing input. Preserve that baseline and extend its question:
which reusable contract predicts a composition under its actual input and world law?

## Experimental controls

Compare exhaustive concrete execution with a joint transition-kernel oracle.
Include correlated inputs, shared nodes, shared construction seeds, repeated
evaluators, skewed pushforwards and two bit flips that cancel. Sample a world once
per execution and retain it through the graph. In general, composing kernels
conditioned on that world and then mixing differs from mixing each stage first.

Measure per-input and aggregate decoded errors, rejection behavior, observation
laws and approximation error. A summary is insufficient when two executions
sharing that summary have different future correctness or observation laws.
Construct such paired witnesses deliberately.

The expression `1-product(1-eta_i)` bounds the event that some local failure
occurs when each next-stage failure, conditioned on a correct prefix, is bounded
by `eta_i`. It is not automatically the exact final decoded error: later stages
can mask or cancel errors. Uniform-domain averages do not establish the needed
conditional bounds. Keep the exact assumptions attached to each claim.

## Theory and framework target

Probabilistic kernel composition is established; see `probabilistic-semantics1981`
and `hidden-markov2015` in the [catalog](../../sources.json). The candidate target
is a sufficient statistic or abstract state partition preserving both future
public observations and decoded correctness under admitted actions. Demonstrate
actual state reduction and agreement with the finite oracle before generalizing.

Before a novelty claim, compare with probabilistic bisimulation, lumpability,
abstract interpretation and QIF refinement. That literature pass remains open.
Avoid a new generic compiler until experiments establish which contracts and
state components must survive compilation.
