# Independent code review: fixed-subspace deletion design

Date: October 13, 2026. Baseline: `a0d6ee3`.
**Verdict: ACCEPT; no unresolved findings with confidence at least 80%.**

The reviewer was independent of the implementation worker and read-only in the
repository. The parent retained this report and the reviewer's temporary probe
files after receiving the final review. Scope was `experiments/deletion-design/`,
its tests, README and full results against the implementation plan, derivation
and independent mathematical review. The parent owns integrated testing and
full-profile reproduction, reported in [validation](../DELETION-DESIGN-VALIDATION.md).

## Resolved scaling defect

Initial review found that `_choices` enumerated the ambient affine-direction
span before intersecting required U (confidence 99%). With width 64, U={0}
and an unrestricted affine slot, the sole legal representative is zero, yet
the implementation would attempt to construct `2^64` words. This contradicted
the small-required-rank implementation claim despite correct finite outputs.

The fix enumerates only `required.words` and checks affine membership by
descending-pivot RREF reduction. Enumeration is bounded by `2^rank(U)` with
polynomial membership overhead. A guarded regression failed on the old
implementation without attempting the enormous allocation, then passed. It
covers width-64 rank-zero and noncoordinate rank-two U, translations, dense
directions, leaf constraints and actual optimizer witnesses.

Independent focused checks verified membership against raw XOR sets for every
subspace and word at widths 0–4: **1,225 comparisons**. A width-256 unrestricted
affine slot with rank-zero U now returns the zero witness in one transition.
See [membership probe](deletion-design-code-review-membership.py) and
[retained output](deletion-design-code-review-membership.json).

## Correctness and scope

Obligatory indexed slots, repeated-row deletion indices, forbidden leaves,
empty fibers, rank-zero instances and exact required spanning are preserved.
The `t+1` cap preserves occupancy threshold predicates and positive support.
Strict bad-space cuts include higher-codimension maximal spaces. Indexed,
realized-flat and all-subspace evaluators return attainable deletion witnesses.

The 124-case generator exhausts its declared configurations. Identical-slot
symmetry reduction preserves feasibility and loss; different restrictions remain
separate. Coding controls handle total deletion separately. Distance comparisons
retain both extremes among optimal-distance ties. Every retained configuration
and optimum/deletion witness was checked.

The README correctly limits the model to logical uniform-span sampling. It
also discloses full-history tuples: O(m) history storage per retained state and
O(m) copying per transition, beyond the theorem's predecessor-pointer bound.
No practical general-rank scalability or measured speedup is established.

## Independent randomized checks

The [checker](deletion-design-code-review-randomized.py) uses the runner's
separate raw-XOR/prefix-counting baseline rather than production geometry or
DP helpers. It is independent of those production methods; it is not a third
entirely separate implementation of the runner's baseline. The mathematical
review has its own independently written raw-XOR checker.

- Seed `7313026`: 150 cases, widths 0–4, required rank at most 3, at most four
  slots, arbitrary translated affine restrictions, forbidden leaves, budgets
  through m+2 and four thresholds. All 707 optimum/witness comparisons,
  744 evaluator checks and 992 threshold checks passed.
- Seed `918110`: 75 guaranteed-feasible cases, widths 1–4, required rank at
  most 3 and at most five slots. Enumeration produced 1,424 legal tuples and
  1,188 spanning tuples. All 262 optimum/witness comparisons and 786 evaluator
  checks passed.

The parent separately reran both review scripts and obtained byte-identical
JSON. They accept `--root <repository>` and `--output <json-path>`; seeds,
counts, limits and source hashes are retained in their outputs.

## Tests and final hashes

All 17 study tests pass, including the bounded CLI regression. Reviewer-only
coverage with branch measurement rounds to design 94%, runner 89%, study 94%;
statement coverage is design 96%, runner 90%, study 95%. These are targeted
test-run measurements. Final integrated/CLI coverage is separately recorded.

Final source hashes matched the retained results:

| File | SHA-256 |
| --- | --- |
| `design.py` | `73817998d3e2ee93a9ab83ad2ce89dfaa45d206999c8e3a54e0789d50400303a` |
| `run.py` | `062c3fb035219ba4e068e260cb7436416ef139c31dca18b1253b136ac8cfe2fa` |
| `test_deletion_design.py` | `9ea6f5c68f2cb5869a70da4a25a2c9bee1af85a56dbd5ca9fd0e88a58d5cd13f` |
| `results.json` | `ecf09c062b9121e35f1ae48198bf96a704864a75917a16995f23200f8e243ccf` |

Verified totals: 124 cases, 13,575 candidates, 8,625 spanning stores, 1,548,192
indexed deletion subsets, 705,326 DP transitions, 19 rank-profile
counterexamples, 46 distance-tie ambiguities, zero strict distance conflicts
and zero method disagreements. This review establishes neither historical
novelty nor actual native output laws.
