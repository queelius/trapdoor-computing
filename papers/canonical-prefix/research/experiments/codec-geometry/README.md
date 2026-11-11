# Exact codec geometry

This standalone study constructs canonical leaf-word spans with the same decoded
law as a supplied subspace, then verifies the construction exhaustively through
ambient width four. It accompanies the
[canonical-realizability derivation](../../derivations/canonical-realizability.md).
It does not modify the production framework or any manuscript.

## Assumptions and interfaces

`PrefixCodec` is a complete finite binary prefix tree. Each `Leaf` is a distinct
decoded label; two reject leaves remain distinct even if both have `REJECT`
metadata. Completeness and prefix freeness are validated exactly. The root leaf,
ambient width zero, the zero subspace, and the empty generating set are allowed.
Bit zero is the first prefix coordinate. Printed words show that coordinate first:
the printed prefix `01` is integer `2`, and its width-four canonical word is `0100`.

`Subspace` stores a canonical reduced basis over GF(2). The claimed law always
assumes an exactly uniform query word on this explicitly supplied subspace.
`counting_law` enumerates every point; `rank_law` independently solves prefix
constraints and counts affine-fiber dimensions. Both return exact `Fraction`
values. A nonempty leaf fiber has mass `2^(-rank(prefix projection))`.

The unrestricted construction may change the entire stored label multiset and
assumes enough distinct keys to supply its rows. `Leaf.may_store` records a
separate storage constraint. A returned construction exposes
`uses_forbidden_leaves`; a mathematical witness using such a leaf is not a
permitted deployment. The theorem does not apply to merged semantic labels with
one canonical representative per merged label.

`adapted_canonicalization` scans all source points by descending decoded depth and
tests independence on the original points. `fiber_canonicalization` instead
solves each leaf's affine intersection, feeding one particular point and its
translates by kernel-basis directions into elimination. Those translates are
actual points of the leaf class; kernel directions alone need not be. The latter
construction is polynomial in the explicit leaf list and input basis size and
does not enumerate source points. A rank-64 regression exercises that boundary.
Both constructions expose the linear pointwise map and its canonical image.

`minimum_realization` projects to the deepest hit leaf before canonicalizing.
For every realizable law checked here, its number of nonzero canonical generators
is exactly `k = max(-log2(q(v)))` over positive masses. Exhaustive enumeration
independently checks this minimum over both all ambient subspaces and all spans
of canonical leaf subsets. When `k=0`, the empty store realizes `{0}`; a deployment
that requires a nonempty store may use a zero canonical row.

These constructions require a witnessing subspace. They do not decide inverse
realizability or synthesize a witness from an arbitrary proposed probability
vector. Actual Ribbon queries, finite hash entropy, physical slot constraints,
and confidentiality require different experiments.

## Exhaustive results

Each row enumerates every complete tree with maximum depth at most the stated
ambient width and every subspace of that ambient vector space. Distinct laws are
counted separately per codec, retaining every leaf identity.

| Ambient width | Trees | Subspaces | Pairs verified | Distinct codec/law pairs | Rank reduced |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 | 0 |
| 1 | 2 | 2 | 4 | 3 | 1 |
| 2 | 5 | 5 | 25 | 16 | 7 |
| 3 | 26 | 16 | 416 | 258 | 76 |
| 4 | 677 | 67 | 45,359 | 28,699 | 4,069 |

Both constructions preserve every decoded point, have equal-sized linear-map
fibers, preserve the exact uniform image law, and satisfy every depth-flag basis
condition in these checks. The point-scan, affine-fiber, and explicit minimum
constructions have the same rank-reduction counts in this bounded study.
Canonical-subset enumeration finds exactly the same laws and minimum ranks as
enumeration of all subspaces. The checks across widths total **45,805 pairs**;
shallower trees recur in larger ambient spaces, so this is not a disjoint total
of abstract tree shapes.

`results.json` contains exact rational masses and six explicit witnesses:

- **Fixed repeated label:** leaves `00,01,1`, rows `10,11`, and canonical rows
  `10,10` give laws `(1/4,1/4,1/2)` and `(1/2,0,1/2)`. The unrestricted witness
  introduces the previously unstored label `01`.
- **Fixed distinct labels:** leaves `0,10,11` and rows `01,10` also lose their law
  when their labels are preserved but representatives are canonicalized.
- **Forbidden reject:** making `01` a reject leaf forbidden from the store in
  the first example prevents every permitted canonical-subset realization.
- **Longest-hit greedy:** choosing longest hit canonical words until rank `k`
  is reached fails. At width four there are 121 distinct codec/law pairs where
  this particular greedy rule changes the law; none fail through width three.
- **All-hit closure:** spanning all canonical hit leaves can create mass in
  previously unhit leaves. It fails for 18 distinct codec/law pairs at width
  three and 7,636 at width four.
- **Dimension reduction:** a four-dimensional source and two independent
  canonical rows can have the same law.

The fixed-label search checks all 105 ordered row tuples of lengths zero through
two across all five width-two codecs. Six tuples change their law under
label-preserving canonicalization; four of those tuples have distinct row labels.
Every failure requires two rows and at least three leaves. Row order is counted
in this bounded search even though it does not affect the span. The derivation
gives the general one-row argument and the depth-minimality explanation.

## Reproduction and validation

Run from the repository root using the existing framework environment:

```bash
framework/.venv/bin/python research/experiments/codec-geometry/run.py --max-depth 4 --output research/experiments/codec-geometry/results.json
framework/.venv/bin/python -m pytest -q research/experiments/codec-geometry/test_codec_geometry.py
framework/.venv/bin/python -m coverage run --branch --source=research/experiments/codec-geometry --omit='*/test_*.py' --data-file=research/experiments/codec-geometry/.coverage -m pytest -q research/experiments/codec-geometry/test_codec_geometry.py
framework/.venv/bin/python -m coverage report --data-file=research/experiments/codec-geometry/.coverage -m
```

The CLI prints JSON when `--output` is omitted. `--max-depth` accepts zero through
four; smaller values shorten the unrestricted sweep. The separate fixed-label
search always uses width two and at most two rows, and the explicit witnesses
include width-four examples regardless of the sweep bound. Enumeration and JSON
ordering are deterministic; probabilities serialize as numerator/denominator
objects. Two independent full CLI runs produced byte-identical output.

Validation: **23 study tests pass**. The full depth-four check is part of the
ordinary suite; its first uninstrumented run took about 25 seconds. Branch
coverage records **461/478 statements (96.44%)**, **160/178 branches (89.89%)**,
and **94.66% combined**. Remaining gaps are defensive invariant-failure paths,
an unreachable dependent-source-basis branch for valid constructions, and CLI
file-output/entry-point lines exercised in subprocess tests but not collected by
this coverage invocation. No tests deliberately manufacture invalid internal
proof certificates to trip those defensive assertions.

`PROGRESS.md` records the observed RED/GREEN steps and integration-test context.
Finite enumeration validates these input classes and bounds; generality comes
from the separately reviewed derivation, and no priority or novelty claim is made.
