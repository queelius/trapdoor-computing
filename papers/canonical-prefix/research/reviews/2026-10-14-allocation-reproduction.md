# Independent native allocation reproduction

Alexander Richard Towell. October 14, 2026.

**Result: the checked native scientific outputs agree exactly with an independent
Python implementation.** This reproduces the frozen finite construction,
allocation oracle, measured constructions and decoded-query controls. It does
not establish novelty, cryptographic security, practical efficiency or
generalization beyond the declared population. Native wall times were not
independently rerun.

## Independence and provenance

The [checker](allocation-native-reproduce.py) was implemented and its complete
independent allocation results were produced before reading native result data.
It imports only the Python standard library; it neither imports nor reads the
experiment algorithms. Inputs were the
[frozen specification](../construction-aware-allocation-spec.md), mathematical
derivation, configuration, saved streams and immutable `hash_map.hpp` and
`hash.hpp` snapshots. Snapshot SHA256 values match the specification. The saved
64 pairs of 128 candidate-index streams match regeneration using
`random.Random(20261014)` exactly.

The checker independently implements FNV-1a and the SplitMix64 finalizer, the
big-endian key/base-word transformation, 256-seed bank, eight-bit truncation and
declared biased transform. It independently computes training correctness,
actual feasibility, all seed-pair query laws, uniform-surrogate proposals,
actual-bank repairs, native optima, transfer controls and bounded builds.

For pair scoring, it uses Python integer bitsets. Each unordered pair receives
multiplicity two unless both seed indices agree. This enumerates the exact
ordered-with-replacement law, including equal seeds. All Bayes arithmetic inside
the pair loop is integer arithmetic with denominator `2*4096`; a `Fraction` is
created after the accumulated sum. The complete likelihood table and diagonal
overlap formulas agree for every scored pair. Zero-success banks have no
successful law, and remain infeasible.

The [saved reproduction](allocation-native-reproduction.json) includes all
independently generated seed values, training/query words, successful seed sets,
exact risk fractions, method proposals/repairs, candidate histories and expected
serialized artifacts. It records checker/input and compared output SHA256
values. Native result data are compared only after independent computation.
The initial compared output directory is
`research/experiments/construction-aware-allocation/results/`; its inputs and
scientific output fingerprints are retained in `native_comparisons` for later
comparison with a reviewed rerun.

The final reviewed outputs in
`research/experiments/construction-aware-allocation/results-reviewed/`, committed
at `780ab34` from reviewed source `0292b53`, were also checked using a fresh
independent computation. **The same complete scientific comparison passed.**
The initial comparison history and its SHA256 fingerprints remain in the JSON.
All compared raw matrices, pair files, allocation tables, build records, streams
and configuration have identical fingerprints between the two runs; `study.json`
changed with the additional reviewed accounting metadata. The table below
applies to both comparisons. Native wall times were not independently repeated;
this reproduction validates the primitive-call counts in measured build records
and does not independently validate the new aggregate timer accounting.

## Exact comparison scope

| Checked quantity | Count | Result |
| --- | ---: | --- |
| Native raw matrix words, including duplicated query rows in separate training-load banks | 4,197,376 | Byte-for-byte match |
| Native bank/allocation records | 1,020 | Exact match |
| Stored ordered-pair diagonal count records | 950,107 | Byte-for-byte match |
| Zero-success bank/allocation records | 85 | Explicit infeasibility verified |
| Scenario-level allocation objectives and pooled/ensemble diagnostics | 1,530 | Exact rational match |
| Scenario-level ordered pairs, counting the shared bank once per applicable prior | 1,790,419 | All scored |
| Main method proposals, selected cuts and repairs | 30 | Exact match |
| Unrepaired transfer selections | 15 | Exact match |
| Unique measured batches | 20 | All compared |
| Measured bounded builds | 2,560 | All attempts and accepted indices match |
| Failed measured builds | 41 | Preserved, including all 128 attempts |
| Successful serialized artifacts | 2,519 | All 16-byte payloads match |
| Complete measured-pair joint tables | 1,241 | Exact match |

All training, successful-verification, query and primitive-hash call counts in
the measured build records also match. A successful raw evaluation costs two
pinned hash primitive calls. Early training rejection is charged through the
first incorrect key; repeated stream entries remain repeated work. Candidate
prefixes are saved independently, although native records expose their attempt
count and selected index rather than a duplicated candidate-history list.

The measured shared-artifact control agrees with the first artifact's one-map
query law and charges one build and one 16-byte artifact. It remains available
when the first construction succeeds and the second fails; this does not create
a usable main two-artifact tuple. Failed main tuples retain null joint laws.

The full ensemble law, pooled Bayes accuracy, successful-seed marginals,
same-key variance gap and success-conditioning shift were checked separately.
No measured marginal products were substituted for a fixed-pair law.

## Independently recovered allocation outcomes

| Mode | Scenario | Actual feasible cuts | Optimal k | Mean fixed-pair accuracy | Gain over repaired uniform |
| --- | --- | ---: | ---: | ---: | ---: |
| Unbiased | Balanced | 217 | 182 | 0.706197205 | 0.039357739 |
| Unbiased | Skew query | 217 | 223 | 0.614177105 | 0.134802113 |
| Unbiased | Reversed training | 124 | 140 | 0.738410950 | 0.004714675 |
| Biased | Balanced | 197 | 121 | 0.706425474 | 0.010284519 |
| Biased | Skew query | 197 | 190 | 0.614237679 | 0.068727300 |
| Biased | Reversed training | 67 | 82 | 0.752529621 | 0 |

Exact fractions are in the JSON; displayed decimals are rounded. The frozen
`1/64` finite-effect gate is met by unbiased balanced, unbiased skew-query and
biased skew-query comparisons. It is not met by the other three comparisons.
The oracle is an exhaustive finite-population comparator with extra query-law
information, rather than a new scalable optimization algorithm. Both modes use
the same uniform-cardinality ideal proposals; the biased analytic formula is a
diagnostic and does not become an additional optimization baseline.

## Reproduction and limits

From the repository root:

```bash
python3 research/reviews/allocation-native-reproduce.py \
  --results research/experiments/construction-aware-allocation/results-reviewed
```

To compare a saved independent computation without regenerating it, add
`--compare-only`. A second fresh independent computation matched the first
exactly in seed bank, raw words, every allocation/method record and candidate
history. Bounded zero-success, finite Jensen-gap and continuous-rounding controls
also pass. Native measurements are compared as data; this checker does not
execute the C++ binary or reproduce its observational timings. It does not
replace the native unit/integration suite, coverage review, source audit or
independent ideal-optimizer mathematical audit.

There were no native scientific discrepancies. During checker development, an
analytic expected-count assertion was corrected, unconditional raw frequencies
were consolidated into histograms to avoid repeated scans, and the shared-control
check was corrected to retain a successful first artifact after a failed second
build. These corrections did not change the independently recovered allocation
oracles; final full comparison and fresh scientific recomputation passed.
