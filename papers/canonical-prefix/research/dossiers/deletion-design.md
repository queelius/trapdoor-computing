# Decoder-aware deletion design: research dossier

Alexander Richard Towell — October 13, 2026; follow-up from `a0d6ee3`.

## Outcome and contribution boundary

The investigation supports an exact subspace formulation and a small-required-
rank algorithm. Two structural families reduce exactly to established coding
objectives. An asymmetric family requires decoder information beyond the entire
rank-loss curve, but the bounded experiments show no strict improvement over
the best TV attained among all distance-optimal stores. Historical novelty of
the formulation or algorithm remains unresolved. A native counterexample blocks
transferring the idealized result to physical storage deletion.

These are useful local derivations, controls and falsifiers. They do not yet
establish a new foundational theorem or a competitive native algorithm. The
[derivation](../derivations/deletion-design.md), [primary-source comparison](../reviews/2026-10-13-deletion-design-prior-art.md),
[experiment](../experiments/deletion-design/README.md) and
[native mapping](../reviews/2026-10-13-deletion-native-mapping.md) preserve the
proofs, exact configurations, negative results and practical boundary.

## Precise problem

Input consists of a complete binary prefix decoder with distinct leaf identities,
a supplied subspace `U <= F_2^L`, explicit indexed row slots with prescribed
leaves and affine restrictions, and deletion budget `t`. Choose one legal
representative `v_i` per slot and require `span(v_1,...,v_m)=U`.

Write `q_W` for the decoder pushforward of **Uniform(W)**. Minimize

`F_v(t) = max_{E subset [m], |E| <= t} TV(q_U, q_span(v_i : i notin E))`.

Duplicate vectors occupy separate deletable positions. Empty obligatory legal
sets are infeasible. A root-only decoder does not waive the spanning constraint.
Selecting any other subspace with the same law is a different, broader problem.
Native query sampling, merged semantic labels and physical-cell failures are
outside this probability model.

## Accepted mathematical results

For `W <= U`, put `b(W)=TV(q_U,q_W)`. The affine-leaf identity makes this the
baseline mass of leaves missed by W, so it decreases as W grows. Consequently,

`F_v(t) = max { b(W) : W <= U, #{i : v_i notin W} <= t }`.

Every actual survivor span is feasible. Conversely, removing all rows outside
an arbitrary feasible W leaves a span contained in W with at least its loss.
This proves equivalence to both indexed-deletion and surviving-flat evaluation.

A threshold `F_v(t)<=tau` is equivalent to placing at least `t+1` rows outside
each inclusion-maximal W satisfying **strict** `b(W)>tau`. Initial spanning
must be enforced separately. At positive thresholds the relevant spaces need
not be hyperplanes. For comb leaves `0,10,110,111`, rows `(1,3,7)` and `t=2`
have loss `3/8`; at threshold `1/4`, the maximal bad spaces include two lines
and a plane. Hyperplane-only cuts incorrectly accept this store.

Let `d=dim U`. Capping every nonzero vector's multiplicity at `t+1` preserves
all outside-count predicates and occupied span. A dynamic program over explicit
slots therefore returns the exact value and a legal witness with at most
`(t+2)^(2^d-1)` states per layer. It is FPT in `(d,t)` and polynomial for fixed
d with explicit slots and affine descriptions. Its subspace catalog and state
space are enormous at variable rank; binary-encoded capacities are not covered
by the explicit-slot running-time claim. The research implementation also
retains complete witness histories, adding an O(m) factor to history storage
and copying compared with predecessor pointers.

Finally, a polynomial-size comb with singleton affine restrictions embeds binary
minimum-distance decision. Existence of a law-changing deletion is NP-complete;
fixed-store zero-loss verification is coNP-complete. This imports established
coding hardness for **value evaluation**, not difficulty of returning the unique
legal tuple. It gives no hardness theorem for full unrestricted fibers or
positive thresholds bounded away from zero.

## Three structural families and competing explanations

| Family | Discriminating question | Result and decision |
| --- | --- | --- |
| Equal-depth singleton leaves | Does the optimizer reproduce generalized-weight rank-loss severity? | Yes: `F(t)=1-2^(-s_t)`, where `s_t=max{s:d_s(C)<=t}`. Retain as a known-work control. |
| Coarse leaf `1`, singleton zero-leading leaves, every row labeled `1` | Does this unequal-depth family add a decoder-specific optimization problem? | Before total deletion, `F(t)=(1-2^(-s_t))/2`; at total deletion, `1-2^(-d)`. Exactly coding design with an all-ones codeword. Close this novelty candidate. |
| Asymmetric comb, full or one-free-tail restrictions | Do complete rank-loss summaries determine loss, and does TV design beat every distance-optimal store? | Rank summaries fail; strict superiority was not found in the declared finite bounds. General positive-severity design remains unresolved. |

The [full pilot](../experiments/deletion-design/results.json) covers 124 cases,
13,575 candidate multisets, 8,625 spanning stores and 1,548,192 indexed deletion
subsets. Direct enumeration, flat/occupancy evaluation and DP optima agree.
The runner records 705,326 DP transitions; these are work counts, not a timing
or matched speedup claim. Bounds and slot policies are explicit in its README.

Nineteen cases contain equal complete rank-loss curves with unequal severity.
For full U at width three and comb labels `(0,1,2,3)`, stores `(2,1,3,7)` and
`(4,1,3,7)` both have rank-loss curve `(0,1,1,2,3)`, but their losses are
`(0,1/8,1/4,1/2,1/2)` and `(0,1/4,1/4,1/2,1/2)`. All eight feasible stores
in this case have minimum distance one. Across the pilot, 46 case/budget pairs
have such ambiguous distance ties, and zero have a strict distance conflict.
Comparing against a convenient poor tie-break would overstate the contribution.

Other rejected shortcuts are retained: feasibility-only representative compression
can worsen robustness; ordinary span-induced leaf coverage is not submodular;
capping at t loses the distinction between t and t+1 copies. No unsupported
approximation guarantee is inferred from matroid sparsification or set coverage.

## Closest prior work and novelty assessment

[Bentert et al.](https://arxiv.org/abs/2506.22010) minimize cardinality subject to
full-rank survival in an oracle matroid. Their choices, input representation and
objective differ from prescribed binary affine slots and positive decoded TV.
Their rational-representation hardness cannot establish the needed binary claim.
The fresh review traces bulk robustness, regular-matroid Space Cover/rank
reduction, and a directly verified 2026 forward citation. It also compares recent
basis interdiction, generalized weights, unequal error protection and decoder-
sensitive expected loss under their actual assumptions.

The occupancy formulation is close to complement-of-flat weight preservation;
its exact deletion threshold and affine-choice design constraints require more
than multiplicative sparsification. Unequal protection and decoder-sensitive
valuation are established ideas. Their existence prevents presenting the general
principle of importance-sensitive robustness as new. The particular finite
formulation and cap DP are elementary, independently reviewed derivations whose
priority has not been settled. Search gaps are recorded as gaps, not evidence
of originality. Sixteen source inspections add fourteen distinct works to the
catalog, refreshing two existing entries.

## Concrete construction and failure-model limits

Successful nonempty pinned Ribbon builds have equal logical RHS and physical
solution-word spans: elimination uses XOR combinations with zero free variables,
and member correctness supplies the reverse inclusion. Logical deletion followed
by a successful rebuild is therefore a defensible **span** mapping. It does not
prove a uniform native query law; logical keys and physical cells are different
objects, and rebuilding can change layout and seed.

The native probe builds a rank-one 65-cell artifact. Compacting a final zero
cell and adjusting layout metadata yields an accepted 64-cell state with the
same span, yet every query returns its sole nonzero word because the pinned
64-cell window forces the low coefficient bit. Its decoded law is at TV `1/2`
from the uniform-span reference. This is an accepted altered state, not an erase
API or a state produced by the builder. The `1/2` measures post-state reference
error, not the empirical before/after change. Invalid metadata, zeroing and
logical rebuild controls are retained separately.

If actual raw pre/post laws are within `delta_0, delta_E` of their respective
uniform-span references, decoder contraction and the TV triangle inequality
bound the error in predicted deletion loss by `delta_0+delta_E`. An adversarial
guarantee needs a bound uniform over all relevant surviving builds. Establishing
such a useful bound is a prerequisite for a native robustness claim.

## Independent review and reproducibility

The [independent mathematical review](../reviews/2026-10-13-deletion-design-math-review.md)
accepts the proofs within their model. Its separate raw-XOR checker and the
theory author's checker have both been independently reproduced. Code review
found ambient-space enumeration before intersection with U; a regression and
required-space membership implementation address that scaling defect. Final
review, test totals, coverage and reproduction hashes are recorded in
[deletion-design validation](../DELETION-DESIGN-VALIDATION.md). These are internal
independent reviews, not external peer review or certification of priority.

## Next bounded research goal

Validate the native-law contract for **logical deletion and rebuild** at low
output rank. Fix one pinned backend, finite nonmember query universe, codec,
key/build distribution and at most two justified layout families. Exhaust the
declared queries and small indexed deletion budgets, preserving successful and
failed builds. Compare native laws with local-window and uniform-span controls;
attempt a useful bound on `sup_E delta_E` or retain a counterexample showing
why the transfer bound is vacuous. Do not conflate physical compaction with
training-row deletion. Finish with one tested conditional bound or a bounded
mismatch report and independent review. Further large combinatorial searches
wait for a specific structural question or a validated backend use case.
