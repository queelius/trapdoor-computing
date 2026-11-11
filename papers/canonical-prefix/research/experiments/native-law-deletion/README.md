# Native finite query laws after deletion

This standalone research study builds through the unchanged pinned
`lapidary::ribbon_retrieval<32>` public API and checks every consequential query
against the unchanged framework bridge. It preserves a native law mismatch at
unchanged logical span and measures how useful conditional-window and parity
certificates are on two predeclared layout families. It changes no production
framework, native header, manuscript, or archived source.

## Reproduce

From the repository root (CMake 3.20+, C++23 compiler, Python 3.10+):

```sh
python research/experiments/native-law-deletion/run.py --profile full --output research/experiments/native-law-deletion/results.json
python -m pytest -q research/experiments/native-law-deletion
COVERAGE_FILE=research/experiments/native-law-deletion/.coverage python -m pytest -q research/experiments/native-law-deletion --cov=research/experiments/native-law-deletion --cov-report=term-missing
```

`--profile quick` uses only the first 256 two-byte strings and long deletions
0,31,63. It exercises the runner and bridge in CI; it makes a different finite
law claim. Use a separate `--output` path to preserve the full report. Repeated
runs are byte-identical on the same compiler and sources; no timestamp or build
path enters the report. The compiler's configured absolute executable path is
provenance and may differ across hosts.

The full profile contains 268 build outcomes: six original artifacts, every
single deletion of each of four 64-row artifacts, every single deletion of each
of two two-row artifacts, and both empty rebuilds. All successful states query
the same uniform universe of all 65,536 two-byte strings. Tagged member keys
have length greater than two, so the universe remains disjoint even from deleted
members. These deterministic fixtures are not independent construction samples.

## Construction and decoding

Requested seeds 42,43, maximum attempts 50, and key scan cap 200,000 are fixed.
Key selection scans `native-law-{layout}-{requested_seed}-{integer}` and matches
native starts in requested order under the *first RNG draw*, preserving scan
counts and all original indexed keys/values in `configurations`.

- Short artifacts use two repeated `0x80000000` values. Keys are selected to
  occupy opposite starts 0,1 when rebuilt individually with 65 physical rows.
  The two-row artifact itself has 66 rows, so its geometry differs. All subsets
  of cardinality at most two are rebuilt; empty input is recorded as failure.
- Long artifacts use 64 logical rows, epsilon 2, and the fixed value sequence
  `(index mod 8) << 29`, with each rank-three combination repeated eight times.
  Diffuse targets are `floor(index * 129 / 64)`. Concentrated targets are
  `index mod 32`. Initial physical row count is 192; deletion rebuilds have 189
  rows. Initial first-attempt concentration implies physical words after index
  94 are zero. Every rebuild is measured afresh; initial concentration is never
  assumed to survive the changed start modulus.

The fixed complete comb decoder has leaves `0,10,110,111`, inspecting MSB bits
31,30,29 of each uint32. Leaf identity is retained. Values and decoder stay fixed
through deletion, and repeated rows retain distinct indices.

## What the helper proves and records

`native_probe.cpp` reads/writes a strict length-delimited `NLD1` binary protocol.
The `build`, `rows`, and `diagnose` modes expose only public builder/serialization/
lookup operations plus a literal copy of the deterministic native row formula.
Fingerprinting calls the pinned upstream function. The helper reconstructs the
XOR of serialized physical words and asserts equality to public native `lookup`
for **every** query. Python then checks equality to the unchanged `TFR1` bridge
for **every** successful artifact and **every** declared query.

The native requested seed initializes `std::mt19937_64`; the successful query
seed is a draw from that generator. Attempt indices are recovered by matching
that exact draw. Empty builds fail before any attempt; nonempty exhausted
builds report the configured cap. Adapter and helper reject empty/duplicate
member keys, invalid options and malformed native layouts. Epsilon is finite
and in [0,100], attempt cap in [0,1000], and diagnostic rows at most 1,000,000;
these are research input bounds, not changes to the native builder. Separate
integration tests exercise a genuine first-attempt failure and second-attempt
success with distinct member keys; this is not an additional study family.

`results.json` retains physical words, artifact digests, indexed deletions,
requested/successful seeds, retries, exact per-start/output counts, compiler
identity, native pin, and SHA256 of all pinned headers, helper, adapter, laws,
runner and native bridge. It retains aggregate counts instead of roughly 17.4
million individual query records. Full query observations are exhaustive for
this finite universe; no sampling interval is appropriate.

## Exact laws and certificate scope

`laws.py` uses exact fractions throughout. It computes the actual law P, the
actual-start-weighted mixture Q of uniform forced-head/tail-span cosets, and U,
the uniform logical/physical span. It validates equal logical/physical spans
and that each counted output belongs to its physical local coset. It reports
TV(P,U), TV(Q,U), weighted conditional TV(P_s,Q_s), the weighted tail-rank bound,
forced-zero window mass, and finite support/divisibility floors.

For every nonzero functional on the rank-at-most-three span, it derives the
forced-head sign, signed zero-tail geometry g, needed tail-parity residual R,
actual output bias b and envelope B=min(1,|g|+R). Needed tail parity is recovered
exactly from per-start output counts; independent fair native coefficients are
never assumed. Reported exact energies are sums of g²,b²,R²,B². Square-root
upper bounds use integer arithmetic and a rational ceiling at denominator
10^12, never a rounded-down floating approximation. The minimum certificate
combines the weighted rank/conditional bound, Fourier envelope bound and
TV(Q,U)+sqrt(sum R²)/2. It is capped by the elementary support-only ceiling
1−1/|W|, and separately records improvement over that ceiling.

A decoder certificate derives each leaf indicator's Fourier coefficients from
its actual membership in W. This is the prefix-leaf annihilator bound without
an independently maintained lookup table. Its bound is clipped by the raw
certificate; raw and decoded transfer uncertainties are reported separately.

For every successful deletion E, the runner checks exactly
`|TV(P0,PE) − TV(U0,UE)| <= delta0 + deltaE`, and the analogous decoded relation.
It reports the certificate uncertainty and whether it improves the support-only
transfer ceiling. The predeclared strict target is total uncertainty at most
1/8 for every declared successful deletion. This is a diagnostic threshold,
not an application risk tolerance. The conditional-window and Fourier facts
are standard, with proofs/review and primary-source attribution in
`research/derivations/native-law-deletion.md` and the native-law review records.

## Findings and limits

Both original short stores and their one-row survivors have the same rank-one
logical span. Under requested seed 42, the start-zero survivor emits the stored
value on 32,549/65,536 queries, while the start-one survivor emits it on
49,365/65,536. Requested seed 43 gives 32,549/65,536 versus 49,189/65,536. This
builder-emitted discrepancy persists after decoding and cannot be explained by
ideal uniform-span deletion loss, which is zero.

The initial concentrated seed-42 state forces output zero on query-start mass
33,117/65,536 and has raw TV 28,825/65,536; seed 43 gives forced-zero mass
2,019/4,096 and raw TV 3,589/8,192. Rebuilds change layout and are not physical
cell deletions. The diffuse family mixes much better, but the raw 1/8 transfer
target holds for only 62 of 64 single deletions in each requested-seed fixture.
All 266 successful artifact certificates improve their elementary support-only
ceiling, and all 260 successful deletion transfers improve its transfer ceiling.
Nevertheless the universal strict target fails across these declared families.

The worst transfer certificate uncertainties and strict-target pass counts are
listed below. Every fraction is exact, including the safely rounded-up rational
square-root bounds. The decoder refinement modestly improves concentrated
certificates and does not rescue any declared strict-target failures.

| Fixture | Worst raw uncertainty | Worst decoded uncertainty | Raw passes | Decoded passes |
|---|---:|---:|---:|---:|
| short seed42 | 13835/32768 | 13835/32768 | 0/2 | 0/2 |
| diffuse seed42 | 4112582638537/32000000000000 | 4112582638537/32000000000000 | 62/64 | 62/64 |
| concentrated seed42 | 17122133456429/32000000000000 | 33898414694529/64000000000000 | 0/64 | 0/64 |
| short seed43 | 6863/16384 | 6863/16384 | 0/2 | 0/2 |
| diffuse seed43 | 8445434012051/64000000000000 | 8445434012051/64000000000000 | 62/64 | 62/64 |
| concentrated seed43 | 34874110239967/64000000000000 | 1077863233307/2000000000000 | 0/64 | 0/64 |

These are fixed-artifact finite-domain conclusions. They establish neither a
construction-average guarantee nor an all-keys, adaptive-query, privacy or
security theorem. Empty rebuilds remain explicit failures outside conditional
successful-artifact bounds. Low rank alone cannot supply the proposed strict
certificate uniformly over this deletion family. Any broader positive theorem
needs additional layout or needed-parity premises, not a claim that native
start and coefficient hashes are independent.
