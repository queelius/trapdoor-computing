# Direction 3: representation and noise contracts for compilation

Status: bounded proposal with exact counterexamples; no compiler optimizer or
general confidentiality calculus has been implemented in this prospectus phase.

## Question and possible contribution

For a pure finite cipher-map DAG with bounded conditionals, can a compiler
certify decoded correctness and the legality of representation conversions while
minimizing a specified table-construction cost over a finite set of fusions?
Inputs must include carriers/decoders, representation kernels, the applicable
input law or pointwise correctness contract, and declared public observations.

A useful result could be a contract-sensitive planner with a soundness theorem,
a complexity parameter and a reproducible advantage over standard planners.
The framework alone, familiar type abstractions or another graph DP are not
established original contributions.

## Closest work

[Mitchell and Plotkin](https://www.cs.cmu.edu/~crary/819-f09/MitchellPlotkin88.pdf)
provide classical abstract-type foundations. [Constant-time verification](https://www.usenix.org/system/files/conference/usenixsecurity16/sec16_paper_almeida.pdf)
separates execution from observables. [HyCC](https://encrypto.de/papers/BDKKS18.pdf)
already optimizes representations and conversion costs with a DAG-width dynamic
program; [Conclave](https://www.cs.bu.edu/fac/best/res/papers/tpmpc18.pdf) already
propagates trust and moves computation frontiers. The target must add useful
finite-table, transported-law and inactive-noise obligations under matched costs.

## Distinguishing regressions

The [types audit](../reviews/2026-10-13-types.md) gives exact finite witnesses:

- A singleton latent type with two target representations satisfies decoded
  naturality, yet moving rekeying through byte equality changes the Boolean
  result. Legal rewrites need an observation contract.
- A sound rekeying selects a representative on which a downstream map fails.
  Uniform-representation error `.01` becomes error `1`; average error contracts
  need the actual pushforward input law.
- A mux trained only on valid triples has no obligation on an invalid inactive
  arm. Totality alone does not establish that it discards the noise correctly.
- Reachable tuples and repeated/shared inputs can make full-product table costs
  loose. Effects, divergence and arbitrary loops are outside the initial fragment.

Earlier framework tests already demonstrate shared-input error dependence. These
are requirements for a compiler, not evidence that the compiler exists.

## Falsifier and next bounded goal

Build an exhaustive legality oracle for at most six finite DAG nodes, using the
four regression families above. Compare full fusion, separate primitives and
an adaptation of representation-assignment DP. Report entries/bytes, build work,
execution work and decoded error. Add observer-specific risk only after the
published artifacts and execution observations are actually represented.

Reject any certificate with a finite correctness/observation counterexample.
Drop independent novelty if the algorithm is standard representation assignment
with renamed costs and no additional guarantee or measured capability. Never
optimize summed log orbit sizes as a proved disclosure bound.

Closures additionally need protected execution state; downloaded secret-capturing
code has no automatic confidentiality. Rekeying cannot revoke retained copies.
The historical phrase-retrieval semantic-error floor is a useful later application
control, but a general capability runtime, adaptive engine and production compiler
are outside this bounded next goal.
