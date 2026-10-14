# Fixed geometry and coupled deletion certificates

This standalone study compares genuine 192-to-189 native rebuilding with a
192-cell control for exactly the four long configurations preserved in
`native-law-deletion/results.json`. It changes no native header, production
framework, old study, manuscript or archive. The full law is uniform on all
65,536 two-byte strings, disjoint from every original member key. The decoder
has distinct MSB prefix leaves `0,10,110,111`.

## Reproduce

From the repository root, using CMake 3.20+, C++23 and Python 3.10+:

```sh
python research/experiments/fixed-geometry/study.py --profile full
python -m pytest -q research/experiments/fixed-geometry
```

`--output /tmp/fixed-geometry.json` keeps the retained reports unchanged.
`--skip-benchmarks` reproduces deterministic scientific evidence without timing
trials. `--profile quick` uses only 256 two-byte queries and deletion indices
0,31,63: it tests integration under a different finite law and must not replace
the full report. Each output has companion `-certificates.json` and, unless
skipped, `-benchmarks.json` files. Scientific reports omit timestamps, runtime
paths and wall-clock measurements; benchmark records are nondeterministic.

The old report is checked against its independently validated digest before
configurations are loaded. The unchanged builder/diagnostic and framework bridge
are compiled read-only in this study's own build directory. Its adapter is
loaded under a unique module name. The new coefficient helper takes the actual
returned native seed directly, including after a retry; it never assumes that
the requested seed or first RNG draw is the successful query seed.

## Geometry and stages

Original builds use epsilon 2 and emit 192 words. Single-deletion default
builds use epsilon 2 and emit 189 words. Fixed controls use
`epsilon=(192-n+0.5)/n`, inside the floor interval for 192 emitted words, with
`n=63` surviving indexed rows. Every size is checked against the genuine builder;
no serialized physical state is edited to force geometry. Failed builds and
changed actual seeds remain explicit outcomes. The full study requests
`4*(1+64+64)=516` states, sharing each original across its two regimes.

A mapper identity consists of returned seed, emitted row count, query-law digest
and pinned row formula. One coefficient bank per identity is shared across both
fixture layouts and all deletions. Its per-start 63 bitplanes derive only from
query fingerprints and literal native coefficients. Cached
`J_s(h)=N^-1 sum_{q:S(q)=s} (-1)^(h dot C_tail(q))` values use bitplane XOR and
popcount, with zero-weight starts contributing zero. No artifact output counts
are passed into either certificate API.

All artifact words, certificates, needed masks/parities and transfer expansions
are saved in the prospective certificate snapshot before any nonmember output
oracle. The typed sealed-study validation interface verifies that file's hash.
Afterward, every native query result is compared with the unchanged framework
bridge, exact signed Fourier reconstruction is checked against native decoded
counts, member correctness is checked and raw per-start oracle counts are saved.
The original/default artifacts and full counts must equal the preserved prior
study. Failed originals leave successful deletion states recorded while their
before/after comparisons are explicitly unavailable.

## Exactly two methods

Approach A uses the prior `g/R/B` decomposition, raw Fourier energy,
exact-window geometry plus residual energy, decoder-indicator refinement and
before/after triangle transfer. All needed residual parities come from the
coefficient bank. The prior conditional-output-TV term is excluded because it
requires artifact output counts.

Approach B expands each local leaf indicator after reducing its augmented
binary prefix constraints. Duplicate and dependent constraints are aggregated;
inconsistent systems contribute zero. Within a shared mapper it subtracts
before/after coefficients before absolute values. It retains both the leaf-sum
bound and the seven-subset refinement, with the latter aggregating leaf
coefficients before absolute values. Changed mappers fall back to A, with no
cross-mapper cancellation. The final certificate is the minimum of A and B.
Exact signed evaluation of these same coefficients is a standard Fourier
baseline, not an additional certificate method or novelty claim.

Capped B values certify the scalar prediction error
`abs(TV(P0,PE)-TV(U0,UE))`. If ideal spans differ, they need not upper-bound the
uncapped signed-error-measure norm, which can exceed one. The study retains that
norm separately. The predeclared target stays 1/8 simultaneously for every
successful declared single deletion in each fixture/regime. Actual target
violations and certificate failures are distinct outcomes.

The difference-word rank and changed-cell count are structural diagnostics.
For the actual shared mapper, single deletion is checked to have difference
rank at most one. The independent theoretical proof and build-only matrix probe
are in the parent's research review records; this diagnostic is not a third
certificate.

## Cost accounting

`results-benchmarks.json` separates cold native feature hashing, protocol
serialization/IPC and bitplane construction; initial certificate evaluation;
withheld native/bridge validation; and two repeated algorithm evaluation passes.
Each of A, B and exact Fourier has its own initially empty bank with identical
mapper-long reuse across both layouts. Cache hits/misses, bitplane XORs,
popcounts, protocol bytes and resident/transient memory estimates are recorded.
Process peak RSS includes scientific records and temporary feature transports;
Python object estimates omit allocator overhead. Native child peak RSS and C++
branch coverage are not measured.

The matched fixed192 comparison pays original baseline bounds/prefixes/laws
once, then every method reuses its baseline equally and evaluates the same
successful shared-mapper fixed deletion keys in warm passes. A includes artifact
geometry/envelopes and conservatively also prefix preparation. B independently
recomputes ideal laws and prefix models, caching the original model once with
its first cost charged; its timing is its own subset bound, excluding the final
minimum with A. Exact Fourier includes prefix preparation and no unnecessary
ideal-span computation. The direct baseline times actual public C++ lookup and
exact raw map aggregation, with process overhead recorded separately.

All-state totals for A/exact (516 states) and B (only applicable paired controls)
are different workloads; cross-method comparison uses the matched fixed table.
Cold parity misses are charged in first passes. The recorded amortization treats
bank startup as a real cost and reports no break-even if warm evaluation is
already slower than C++ enumeration. Timings are implementation measurements,
not a language-independent complexity theorem: Python exact fractions and C++
lookup differ, and other unrelated host workloads may introduce noise.

## Validation and retained findings

The focused regression suite covers affine consistency/dependence, arbitrary
uint32 bases, rank zero, zero-weight starts, mapper-scoped caches, independent
raw-XOR toy laws, genuine emitted geometry, retries and exhaustion, native member
correctness, stage tampering, frozen provenance and original-build failures.
The malformed benchmark protocol regression cleanly rejects row/word-count
mismatches before native deserialization. `EXECUTION.md` records observed
red/green failures and review fixes. Full findings and hashes follow below.


The full run succeeds on all **516 requested states**, with no retry or build
failure. There are four actual mapper groups: two successful seeds, each with
189/192 rows. All 256 fixed controls share the original mapper and pass the
coupled B certificate at the unchanged 1/8 target. Approach A alone passes
none of those fixed controls; its before/after triangle loses useful coupling.
The maximum B bound is `8343/131072` (about 0.06365), below 1/8. This is a
simultaneous guarantee for these frozen successful artifacts and this query law,
not an all-keys or construction-average theorem.

| Fixture | Fixed B maximum | Fixed actual error maximum | Default actual error maximum |
|---|---:|---:|---:|
| diffuse seed42 | 8343/131072 | 469/32768 | 1193/65536 |
| concentrated seed42 | 91/2048 | 679/32768 | 8373/32768 |
| diffuse seed43 | 8235/131072 | 925/65536 | 1501/65536 |
| concentrated seed43 | 3075/65536 | 365/16384 | 16269/65536 |

The 128 default concentrated deletions all actually violate the 1/8 target.
Default diffuse deletions have no actual violation, but A certifies only 62/64
in each seed fixture. All ideal span laws are unchanged here, so ideal decoded
loss is zero and the recorded prediction error is the actual decoded TV change.
All fixed difference-word ranks are at most one; 23 fixed word vectors remain
identical. All 256 fixed-control artifact digests match the parent's independent
build-only probe, which did not query nonmembers.

The measured matched warm pass over 256 fixed deletions takes 10.013 s for A,
14.549 s for B and 4.768 s for exact Fourier. Actual C++ native lookup with raw
aggregation takes 0.861 s; its two-trial process time divided by two is about
5.706 s for those deletions, including transport/startup. B pays another 3.076 s
for two cold mapper banks. Thus this implementation has **no measured evaluation
advantage or C++ break-even**; exact signed reconstruction is cheaper than B.
This positive certificate result and negative measured cost result are both
retained. Two timing passes, a shared host, Python Fraction overhead and different
aggregation implementations prevent a general performance theorem.

The final B banks contain 57,781 cached J values and 918,559 bitplane XOR
operations. On the same two fixed192 mappers, A and B each use an estimated
32,586,564 bytes of Python objects; exact Fourier uses 32,636,100 bytes.
A/exact totals of approximately 66.2/66.3 MB include four mapper groups and do
not establish a memory advantage for B. Peak whole-process RSS is 936,480 KiB,
including large prospective/report structures and JSON serialization; it is
not the coefficient-bank footprint alone.

Retained report SHA256 values:

- `results.json`: `0e5b62571fd9a1181ccb42b93683e3f3f7cbca1341bb83190964c7d32fc805d2`
- `results-certificates.json`: `e3c3a00fccfe7e038d4b9ba505eb20fa450744330c7c57471cb9b1987ac927c9`
- `results-benchmarks.json`: `9d99712e9676a5d84d288444ef426179009961e486952ee52fce8db3135addb6`
- Preserved prior results: `8f8e6df5d9707f8ed44a63a70a6d52fda5cd6769bf552adb9f5f3dfebac40c51`

`results-certificates.json` is 77,119,333 bytes, preserving masks, signed J values,
prospective bounds and difference expansions; `results.json` is 16,330,454 bytes,
preserving raw per-start native counts and exhaustive comparison assertions.
The timing report is 1,459,501 bytes and is deliberately not byte-reproducible.

The parent's covered full reproduction agrees on every artifact, count, parity,
bound and operation count. Whole-file hashes differ because the prospective
snapshot includes twelve runtime-dependent Python object-memory estimates;
the scientific result consequently links a different valid snapshot digest.
The [explicit comparison](../../reviews/fixed-geometry-reproduction-differences.json)
records every difference. The retained hashes identify the recorded run, not a
cross-runtime byte-equality promise. See the complete
[validation](../../FIXED-GEOMETRY-VALIDATION.md) for the 452-test suite and coverage.


The deterministic operation audit is more informative than timing alone:
`coefficient-reuse-audit.json` verifies **identical nonzero needed-mask sets**
for A, B and exact Fourier over the original/fixed192 states. Each needs 57,781
`(start,mask)` parities and 918,559 bitplane XORs to fill the shared fixed-mapper
union. Exact Fourier has only 258 extra zero-mask cache entries, requiring no
bitplane XOR. Thus this finite fixture study shows no coefficient-bank-work
saving for the coupled bound over exact evaluation, although the coupled bound
is a valid predictive certificate. The audit uses retained prospective masks,
difference expansions and regenerated prefix coefficients; no output counts.

Worker focused coverage: 15 tests pass, covering 606/659 Python statements
(91.96%) and 209/250 branches (83.6%). Most remaining paths are invalid-input or
corrupted-response guards, CLI entry paths and full-only old-count checks.
The parent independently owns complete framework/eight-study coverage and full
CLI reproduction; those broader records supersede this focused snapshot.
