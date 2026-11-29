# Exact fixed-subspace deletion design

This standalone finite study optimizes decoder-dependent total-variation loss
under indexed row deletions. Queries are uniform on the **logical representative
span**. The supplied subspace U must be spanned exactly. Every prefix leaf keeps
its identity, including leaves marked REJECT, and every repeated row keeps its
own deletion index. This does not model physical Ribbon storage or native query
sampling, and changes no production framework.

`design.py` reuses the immutable `Leaf`, `PrefixCodec`, `Subspace`, affine/rank
geometry and coordinate embedding in `../codec-geometry/run.py`. Bit zero is the
first prefix coordinate: the printed comb `0,10,110,111` has numeric prefixes
`0,1,3,7`. `AffineSlot(leaf, particular, directions)` denotes the affine set
`particular + span(directions)`, intersected with that leaf and supplied U. Slots
are obligatory. Forbidden leaves and empty intersections produce infeasibility;
zero choices are legal where their leaf permits them. All actual legal points
are retained. There is no rank-preserving candidate compression.

The public interfaces are:

- `Instance(codec, required, slots).choices`: exact legal representatives for
  each indexed affine slot.
- `direct_loss`, `realized_flat_loss`, `occupancy_loss`: exact worst loss after
  at most the given budget, with an actual survivor span and deleted indices.
  They respectively enumerate indexed deletions, generated survivor flats, and
  all subspaces of U. Budgets above the slot count are clipped.
- `maximal_bad_spaces(instance, tau)` and `threshold_holds`: inclusion-maximal
  subspaces with **strict** loss greater than tau, including lower-dimensional
  spaces. Thresholds are exact integers or Fractions.
- `optimize(instance, budget)`: exact minimum loss and a legal indexed row
  witness, or `value=None, rows=None` if infeasible. State and transition counts
  remain available for infeasible instances.

The multiplicity DP processes every slot independently. Its state stores each
nonzero vector's multiplicity capped at `t+1`; zero needs no coordinate. Occupied
vectors at terminal states must span exactly U. Capping at t would incorrectly
make t+1 duplicate rows deletable. The subspace catalog is formed in rank(U)
coordinates and embedded into the ambient width, so noncoordinate U is handled
without enumerating its entire ambient subspace lattice.

Legal-choice construction enumerates only the at most `2**rank(U)` words of U
and checks each shifted word's membership in the affine restriction by RREF
reduction. It never expands the ambient direction span. A guarded width-64
regression covers rank-zero U, noncoordinate rank-two U, affine shifts, leaf
intersection and optimizer witnesses without permitting oversized enumeration.

The saved full profile has three structural families, chosen after the quick
pilot to test orientation while keeping exact deletion enumeration bounded:

1. Equal-depth singleton codecs at widths 2, 3, 4, with three selected full-rank
   stores per width: a basis, basis plus its XOR, and doubled basis. These are
   known generalized-weight/rank-loss controls, not a novel construction.
2. Coarse leaf `1` plus every zero-leading depth-d singleton, with every stored
   label `1`: d=2..4 and m=d..d+4. All representative multisets are searched.
   Every store's complete severity profile is checked against
   `(1-2**(-rank_loss))/2` before total deletion, and `1-2**(-d)` after it.
3. Comb codecs at width 3 with full U and m=3..6, and width 4 with
   U=span(3,5,9), rank 3, and m=3..5. Each store-label specification contains
   one occurrence of every hit nonzero leaf: `(1,2,3)` or `(1,2,4)`. Every
   multiset of additional hit labels is included up to the row bound. Each
   specification is tested both with full tails and with only the first free
   tail bit allowed; remaining tail bits are zero. These are selected label
   families, not all possible label specifications or all prefix trees.

The quick profile uses width-2 controls and repeated-coarse m=2..4, width-3
comb m=3..4, and the width-4 noncoordinate comb at m=3, with both policies.

The independent baseline uses raw XOR closure, direct numeric prefix counting,
Cartesian choices and every indexed deletion subset. It does not call the
shared Gaussian elimination, loss, occupancy or DP helpers. Identical affine
slots use combinations with replacement once; different restrictions on the
same leaf stay separate, even when intersection with U happens to make their
legal sets equal. This symmetry reduction changes neither feasibility nor loss.
Every independent spanning store gets its full direct severity and rank-loss
profiles. For each budget, the DP optimum is compared with that enumeration;
the DP witness is checked by all three production evaluators and all smaller
catalog loss thresholds. Small tests separately check all three evaluators
across every feasible store in a literal width-3 fixture.

The full results cover 124 cases, 13,575 candidate multisets, 8,625 spanning
stores and 1,548,192 indexed deletion subsets, with zero disagreements.
There are 705,326 DP transition attempts across all cases and budgets. These
are deterministic work counts, not wall-time speedup claims. `states_per_layer`
includes the initial state; `feasible_terminal_states` counts spanning states;
`transitions` counts each state/allowed-choice attempt, including merged ones.
`candidate_multisets` counts candidates before the exact-U filter. Baseline
work counts include every indexed subset even when several yield the same span.

There are 19 cases with two stores having identical complete rank-loss curves
but different decoded severity. For example, full-tail width-3 comb labels
`(0,1,2,3)` admit `(2,1,3,7)` and `(4,1,3,7)`, both with rank-loss curve
`(0,1,1,2,3)`. Their severity curves are respectively
`(0,1/8,1/4,1/2,1/2)` and `(0,1/4,1/4,1/2,1/2)`.

Distance-only comparisons include the **best and worst** severity among all
maximum-minimum-distance stores. In the same comb case all eight spanning
stores have distance 1, while their severity at one deletion ranges from 1/8
to 1/4. Across the bounded study there are 46 case/budget pairs with ambiguous
distance ties, and zero strict conflicts where every maximum-distance store is
worse than the TV optimum. Tie ambiguity does not establish strict objective
incompatibility; absence of a strict conflict here is only a finite observation.

For the literal comb rows `(1,3,7)` at two deletions, loss is 3/8. At threshold
1/4 the maximal bad spaces are span(3), span(7), and span(2,4). Hyperplane-only
cuts accept this store incorrectly. The standalone theorem derivation explains
occupancy and the coding reductions in `../../derivations/deletion-design.md`.
These computations do not establish historical novelty or unrestricted-fiber
hardness. The repeated-coarse objective reduces to existing generalized-weight
optimization for codes containing the all-ones word.

The DP is exponential in required rank r and budget t: at most
`(t+2)**(2**r-1)` states per layer. The entire subspace lattice also grows
exponentially in r squared. This implementation retains a full immutable
history tuple per state for clarity, rather than the predecessor pointers in
the theorem: its history storage adds O(m) per retained state and copying adds
O(m) per transition in the worst case. Thus the theorem's pointer implementation
operation bound is not a claim about this runner. Precomputed flat incidence
and descending-loss scoring reduce scans without changing the state model.
Caches retain explicit finite geometry, so this is a small-rank research
algorithm, not an unrestricted scalable solver.

From the repository root:

```bash
pytest -q research/experiments/deletion-design/test_deletion_design.py
coverage run --data-file=/tmp/deletion-design.coverage --source=research/experiments/deletion-design -m pytest -q research/experiments/deletion-design/test_deletion_design.py
coverage report --data-file=/tmp/deletion-design.coverage -m
python3 research/experiments/deletion-design/run.py --profile quick --output /tmp/deletion-quick.json
python3 research/experiments/deletion-design/run.py --profile full --output /tmp/deletion-full.json
cmp research/experiments/deletion-design/results.json /tmp/deletion-full.json
```

`results.json` stores exact masses as `[numerator, denominator]`, the complete
configuration, indexed witnesses, baseline tie ranges, and SHA-256 hashes of
`design.py`, `run.py`, tests and reused geometry. It omits timestamps and a
self-hash, allowing byte-for-byte reproduction. Source changes require
regenerating it. The 17 study tests pass; statement coverage is 96% for design,
90% for the runner and 95% across the study, with most missed lines comprising
validation or failure guards and the subprocess CLI entry.
