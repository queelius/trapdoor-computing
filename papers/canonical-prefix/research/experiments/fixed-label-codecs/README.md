# Exact fixed-label codec study

This standalone study enumerates prescribed label multisets, representative
choices, and complete row-deletion profiles. Every law is conditional on a
uniform draw from the span of the **indexed stored words**. These abstract
logical rows are not native Ribbon slots, query rows, or a claim about a native
build's word distribution. Repeated words retain distinct deletion indices.
The study changes neither the production framework nor manuscripts.

It reuses `Leaf`, `PrefixCodec`, `Subspace`, complete-tree/subspace enumeration,
and affine/counting laws from the adjacent [geometry study](../codec-geometry/README.md)
through one explicit file-based import. Leaves are distinct decoded labels;
reject metadata does not merge labels. Bit zero is the first prefix coordinate:
integer `2` at width three prints `010`. The root leaf, zero word, zero subspace,
and empty store are included. `Leaf.may_store=False` excludes its representatives
from permitted stores and from feasibility predicates.

## Policies, feasibility, and deletion budgets

The three representative policies are derived directly from each leaf:

- **Canonical:** the leaf prefix followed by zero padding.
- **One free tail bit:** the leaf prefix, up to `min(1, L - leaf.length)` free
  bits, and zero padding after that.
- **Arbitrary:** all completions of the leaf prefix to ambient width `L`.

`fixed_u_feasible` is a bounded exact span-state DP for arbitrary allowed sets,
selecting exactly one representative for each of at most four row slots.
`fixed_u_bruteforce` is a separate Cartesian oracle. Empty allowed sets make a
nonempty assignment infeasible even if the other slots already span the target.
`prefix_feasible` implements the verified full-tail prefix criterion from the
[fixed-label derivation](../../derivations/fixed-label-feasibility.md). It requires
every stored leaf to intersect the supplied subspace, enough rows for its rank,
and one rank inequality per distinct stored leaf depth. It does not apply that
criterion to canonical or one-free-bit restrictions.

`fixed_law_feasible` first establishes realizability by checking the exact
subspace-law catalog through ambient width four. For such a target, it applies
the witness-independent prefix criterion with minimum realization rank
`max(-log2(q_i))` over positive masses. The polynomial criterion relies on that
realizability promise: the bounded catalog check is not a general polynomial
inverse-law solver. For example, the law `(0,1)` on leaves `0,1` is rejected
because every linear span contains zero.

For a store `R` with `m` indexed rows, the exact profile is
`D_R(k) = max_{|D| <= k} TV(q_R, q_(R minus D))`, for `k=0,...,m`.
Every deletion removes indices, so removing one copy of a repeated word leaves
the other copy. For every comparable pair of ambient subspaces the sweep asserts
both identities independently of the store optimization:

- TV equals the baseline probability mass of leaves newly missed by deletion.
- TV is zero exactly when the projected rank at the deepest baseline hit leaf
  remains unchanged.

The first identity uses the complete affine partition. The second identifies
the first positive-TV deletion threshold with the corresponding projected-code
cogirth. Equal projected ranks alone do not determine a *nonzero* loss: the
saved depth-three witness retains words `100` and `110`, each with projection
ranks `(1,1,1)`, but their deletion losses are `1/4` and `3/8`.

All calculations use integers and `Fraction`, with common denominator `2^L`
inside the sweep. No floating point optimization or approximate comparison is
used. Codec-independent span indices, word multisets, and deletion spans are
cached once per width and row bound. Counting and affine laws agree for every
codec/subspace pair encountered.

## Exhaustive counts

The default CLI includes every ambient width zero through four, every complete
tree of maximum depth at most that width, and every raw word multiset of at most
four rows. These are distinct bounded ambient problems; shallower tree shapes
recur at larger widths.

| Width | Codecs | Raw word multisets | Codec/store pairs | Canonical feasible groups | One-free-bit feasible groups | Arbitrary feasible groups |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 5 | 5 | 5 | 5 | 5 |
| 1 | 2 | 15 | 30 | 20 | 20 | 20 |
| 2 | 5 | 70 | 350 | 160 | 178 | 178 |
| 3 | 26 | 495 | 12,870 | 4,271 | 5,622 | 5,769 |
| 4 | 677 | 4,845 | 3,280,065 | 831,416 | 1,403,207 | 1,507,415 |

A **feasible group** is one codec, one prescribed label multiset (retaining its
row count and multiplicities), and one exact baseline decoded law. It is not a
raw store count. Distinct representative multisets can collapse to the same
group, even if their spans or robustness differ. Canonical choices give one
store and one law per label multiset. At width four, the raw row-count counts
are `1,16,136,816,3876`, totaling 4,845; they are multiplied by 677 trees, not by
67 subspaces. Row permutations are deduplicated because they change neither
span nor deletion profile. Duplicates remain in the multiset.

At width four, **675,999** arbitrary feasible groups have no canonical
realization preserving the prescribed labels, and **104,208** have no realization
under the one-free-bit restriction. The full-tail fixed-law criterion matched
all **42,053,065** codec/label/catalog-law comparisons at that width, including
infeasible targets. The all-width total is **42,107,579** comparisons. Every
label multiset has a canonical store, so this checks all prescribed label
multisets, not only those supporting a noncanonical target.

For each policy and feasible group, the study computes every distinct loss
profile and retains its Pareto frontier, minimizing all budgets together.
`results.json` records counts and a deterministic SHA-256 digest of the ordered
frontier catalog rather than storing millions of profiles. Each digest hashes
newline-terminated compact JSON records `[codec_index, labels, scaled_law,
scaled_pareto_profiles]`, in codec enumeration order and sorted label/law order.
Each width uses denominator `2^L`. The code API `codec_records` retains exact
profiles and one row witness per profile/span pair for any chosen codec.

`minimum_tv_by_budget` additionally tabulates the distribution of the minimum
achievable `D_R(k)` across feasible groups with at least `k` rows. For a crossing
frontier, minima at different budgets can require different stores; the
histogram does not promise one store attaining every marginal minimum.

## Selected obstructions and robustness witnesses

The smallest canonical gap retained by deterministic width/leaf-count/row-count
ordering uses leaves `0,10,11` and rows `01,10`. It has law `(1/2,1/4,1/4)`;
canonical rows with the same labels have law `(1/2,1/2,0)`. A separate regression
preserves the prior repeated-label example: leaves `00,01,1`, two rows decoding
to `1`, arbitrary representatives `10,11`, and canonical representatives `10,10`.
The smallest one-free-bit gap occurs at width three, on leaves `0,10,110,111`:
rows `001,110` yield `(1/2,0,1/4,1/4)`, unavailable under that restriction.

On leaves `0,10,11`, stores `00,10,11` and `01,10,11` have identical label
multisets, the same rank-two span, and baseline law `(1/2,1/4,1/4)`. Their
profiles are `(0,1/4,1/2,1/2)` and `(0,0,1/2,1/2)`. At width four, **104,133**
feasible arbitrary groups contain different robustness profiles; every one
also contains a differing pair with the same span.

There is exactly **one** group with crossing Pareto profiles under the
one-free-bit policy through these bounds. On leaves `00,010,0110,0111,1`, fix
labels `(00,0111,1,1)` and law `(1/4,1/8,0,1/8,1/2)`:

| Stored representatives | `D(1)` | `D(2)` | `D(3)` | `D(4)` |
|---|---:|---:|---:|---:|
| `0000,1000,1100,0111` | 1/8 | 5/8 | 3/4 | 3/4 |
| `1000,1000,0010,0111` | 1/4 | 1/2 | 3/4 | 3/4 |

No arbitrary-policy group had a crossing frontier in this finite sweep. That
absence is not a theorem, and the restricted-policy crossing prevents reducing
the whole-profile objective to independent budget minima in general.

The saved affine-compression witness fixes four rows at leaf `1` in width three,
with the other leaves `000,010,001,011` all distinct singletons. The full class
`{100,110,101,111}` permits a four-word circuit spanning all of `F_2^3`, with
`D(1)=0`. Replacing the class by the actual affine spanning-point set
`{100,110,101}` preserves feasibility but forces best `D(1)=1/4`. Thus the
geometry study's affine-fiber compression must not silently be used to optimize
deletion robustness. The bounded `constrained_profiles` oracle checks the full
allowed sets and supplies the witness.

## Reproduction and validation

```bash
framework/.venv/bin/python research/experiments/fixed-label-codecs/run.py --output research/experiments/fixed-label-codecs/results.json
framework/.venv/bin/python -m pytest -q research/experiments/fixed-label-codecs/test_fixed_label_codecs.py
framework/.venv/bin/python -m coverage run --branch --source=research/experiments/fixed-label-codecs --omit='*/test_*.py' --data-file=research/experiments/fixed-label-codecs/.coverage -m pytest -q research/experiments/fixed-label-codecs/test_fixed_label_codecs.py
framework/.venv/bin/python -m coverage report --data-file=research/experiments/fixed-label-codecs/.coverage -m
```

Both bounds accept integers zero through four; omitting `--output` prints JSON.
Output contains baseline and source hashes, exact rational witnesses, histogram
counts, and catalog digests. It contains no runtime-dependent timestamp or
timing. The final complete sweep took **133.30 seconds**, peak RSS **45,204 KiB**.
The final artifact SHA-256 is
`65e8c1f5699bad067e399ce47d1d6f121da89192aa4113a2d9591ae7a91e5d5a`.
Observed RED/GREEN steps are recorded in [PROGRESS.md](PROGRESS.md).

**26 bounded tests pass.** They independently enumerate literal XOR sets,
decoded words, ordered stores, allowed-set products, and indexed deletion
subsets through small widths. A focused single-codec depth-four regression
checks the crossing frontier; ordinary tests do not repeat the full sweep.
Branch coverage is **348/356 statements (97.75%)**, **119/126 branches (94.44%)**,
and **96.89% combined**. Uncollected lines are the full-sweep crossing-witness
serialization and the CLI subprocess entry point; remaining branches include
cached import/profile reuse and an optional witness argument. The complete CLI
does execute the crossing serialization. The parent runs the integrated
framework suite and independently reproduces the final artifact.

These finite checks support the stated input bounds. General prefix feasibility
and zero-TV invariants have separate derivations; no scientific novelty or
general robustness solver is claimed.
