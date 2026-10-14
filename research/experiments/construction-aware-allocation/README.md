# Construction-aware finite allocation study

This standalone experiment instantiates the unchanged historical
`bernoulli::hash_map` evaluator with a new research-only hash facade and bounded
rejection builder. It studies the observer and finite bank in
[`../../construction-aware-allocation-spec.md`](../../construction-aware-allocation-spec.md).
It makes no security, random-oracle instantiation, scalable optimization, or
historical novelty claim. FNV/SplitMix is noncryptographic.

## Reproduce

From the repository root, with CMake 3.20+, a C++23 compiler on a platform with
at least 64-bit `size_t`, Python and pytest:

```sh
cmake -S research/experiments/construction-aware-allocation -B research/experiments/construction-aware-allocation/build -DCMAKE_BUILD_TYPE=Release
cmake --build research/experiments/construction-aware-allocation/build -j2
python research/experiments/construction-aware-allocation/run.py --output /tmp/allocation-reproduction
python -m pytest research/experiments/construction-aware-allocation/tests -q
```

The native executable is `build/allocation_native` inside this experiment. The
runner can instead accept `--native /absolute/path/to/allocation_native`.
Output directories must be empty. No external data or Python dependencies beyond
pytest for tests are required. Native compilation has no network dependencies.
Frozen inputs and streams were committed as `41498cc` before native outcomes.
Pinned evaluator commit/blob and both exact source hashes are in `config.json`
and each production run's `sources.json`. The snapshots are byte-for-byte copies;
new adapter/builder logic is exclusively in `native/allocation_native.cpp`.

## Saved data and exact objectives

`study.json` records six scenario/mode comparisons, all selections and repairs,
15 no-repair transfer comparisons, exact expectations, measured work, dependence
controls, and execution aliases. `allocations/<mode>/<scenario>.json` contains
all 255 cuts, including zero-success cuts. Probabilities and accuracies are exact
rational records `{numerator, denominator, value}`; `value` is a display float.
Decisions use the rational fields. The full ordered-pair objective averages
accuracies calibrated to each fixed pair, including equal seeds. The accuracy
of the pooled ensemble law is a separate diagnostic.

Each `banks/<mode>-n<n0>-<n1>/` contains:

- `raw-matrix.u16le`: 256 seed-major rows, each the label-ordered training outputs
  followed by keys 1024 through 5119; each raw output is a uint16 little-endian.
- `allocations.jsonl`: ascending cuts, successful bank indices, full aggregate
  joint counts, diagonal-risk integer numerators, and pair byte offsets.
- `ordered-pair-diagonals.u16le`: for each cut, the ordered pairs of ascending
  successful indices, row-major including equal seeds; each record is
  `n00,n11`, both uint16 little-endian. This suffices for every fixed-pair Bayes
  accuracy and its histogram; the raw matrix reconstructs full joint laws.
- `native-work.json`: bank hash evaluations, actual training predicates, query
  predicates, ordered pairs and popcounts. Banks are shared only across the two
  scenarios with identical training counts; this reuse is explicit.

For p0=r/4, pi=1/2, U=4096 and M successful seeds, the mean fixed accuracy is
`1 - sum_min_r/(8*U*M*M)`, where each ordered pair contributes
`min(r*U,4*n00)+min((4-r)*U,4*n11)`. Python independently sums every saved pair's
score and checks the native aggregate. Native/Python hash agreement is checked
for every training key/seed, sparse queries for every seed, and all queries for
eight distributed seeds. Native popcount enumeration uses the shared query key;
independent replica seeds do not imply product marginals. The saved variance gap
is `E_x eta_x(y)^2 - (E_x eta_x(y))^2`.

Each unique measured allocation has `builds/<id>/request.bin` and
`records.jsonl`. The binary request is big-endian mode uint8, E, k, n0, n1,
pair-count uint16, followed by first then second 128-byte bank-index streams for
each pair. Every capped failed build is retained. Repeated draws incur fresh
training evaluation; the native builder never reads bank files or caches
candidates. Successful candidates are verified by a new complete training pass.
Artifacts are the specified 16-byte version/width/mode/reserved/E/k/seed format.
Duplicate methods/scenarios refer to the same saved execution with aliases and
saved batch counts. This reduces experiment execution, not candidate work.

`timings.json` and `builds/*/native.timings.jsonl` contain observational wall times
separately. They are not deterministic scientific data. Shared-host measurements
are not quiet timing experiments. The executable hash also depends on toolchain;
source hashes and every scientific result are deterministic for identical inputs.

## Baselines and limits

Uniform, probability-proportional, continuous balanced-membership-prior
relaxation, and ideal exact discrete proposals all retain the ideal uniform raw
mass surrogate in both modes. Every baseline is projected onto its mode's actual
finite-bank feasible set using nearest cut, smaller-cut ties. Raw proposals,
infeasibility, distances and actual B are saved. Biased transfer controls retain
the unbiased selected cuts without repair. The continuous lower bound uses
80-digit Decimal algebra; its rounded integer is exact thereafter. Ideal
integer optimization uses exact rational products and scores. A log-concave
product interval is found with O(log E) comparisons, then at most six integer
crossing/endpoint candidates are independently checked against exhaustive search.
Those ideal helpers use the full raw range R=E; E<R rejection tests are separate.

The native exhaustive query oracle is expensive preprocessing and is charged
separately from baseline optimization and actual construction. It is a finite
oracle, not a scalable new optimizer. Its measured artifact space is the same
32 bytes per successful pair as the main baselines. The reused-artifact control
has one build, one 16-byte artifact and one lookup per key; its costs are reported
separately, and it is not an equal-cost main competitor. Query identity, raw
words, metadata and visible construction failure are outside the tuple observer.
Failures and attempts are reported separately. No scenario or bank enlargement
is permitted by the frozen specification.

## Accounting review and preserved runs

The initial production evidence is retained unchanged in `results/`. The reviewed
run in `results-reviewed/` adds checked native output streams, rejects any change
to the entire frozen structured config/draw contract before producing outputs,
splits native bank training/query hash calls, and charges independent verification
hash calls and wall time separately. `total_pipeline_seconds` includes validation,
source hashing, native oracle work, Python verification, analysis, optimization,
measured execution and scientific serialization; writing the timing file itself
is excluded. The comparison file records any scientific differences from the
initial run. Per-artifact training/verification and joint lookup timings are in
each batch's separate timing log.

The baseline methods are eligible to select cuts using training-side bank
information alone. This study's execution prepares the complete query oracle for
all methods so their finite risks can be compared. Reported pipeline timings
therefore do not estimate a standalone baseline's runtime. Shared-host timing is
observational; no speedup comparison across languages or cached work is made.
The frozen guard validates canonical structured JSON hashes from commit `41498cc`,
so whitespace changes are permitted while any parameter/draw deviation fails.

## Frozen outcome

Lower mean fixed-pair Bayes accuracy is better for the measured tuple observer.
The exact oracle's gain over repaired uniform meets the declared 1/64 useful
finite threshold in three of six comparisons:

| Mode | Scenario | Uniform accuracy | Native accuracy | Native cut | Gain over best other baseline |
| --- | --- | ---: | ---: | ---: | ---: |
| Unbiased | Balanced | 0.745555 | 0.706197 | 182 | 0.000068 |
| Unbiased | Skew query | 0.748979 | 0.614177 | 223 | 0.000106 |
| Unbiased | Reversed training | 0.743126 | 0.738411 | 140 | 0 |
| Biased | Balanced | 0.716710 | 0.706425 | 121 | 0.010285 |
| Biased | Skew query | 0.682965 | 0.614238 | 190 | 0.000484 |
| Biased | Reversed training | 0.752530 | 0.752530 | 82 | 0 |

No gain over the best repaired non-native baseline reaches 1/64. The uniform
comparison therefore supports a bounded allocation effect while known baseline
proposals and feasibility repair account for most of it. It does not support a
novel or practical optimizer. With shared-bank reuse, native preprocessing costs
8,394,752 hash primitive calls, 435,829 training predicates, 98,455,552 query
predicates, 950,107 ordered pairs and 60,806,848 popcounts. Independent Python
verification and analysis are additional measured phases.

Twenty unique measured batches retain 41 failed artifacts: one in the biased
repaired reversed-training batch and 20 each in its transferred cuts 128/140.
Repeated method aliases do not create extra physical builds. Failure histories
remain explicit in requests and records; no failed build is decoded as rejection.
See `production-comparison.json`, `coverage.md` and the parent's independent
reproduction/review for evidence and limits.
