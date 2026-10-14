# Fixed-geometry certificate validation

Completed October 14, 2026 from baseline `0f02543`, research worktree
`codex/finite-trapdoor-framework`. The [structured record](fixed-geometry-validation.json)
contains commands, outputs, coverage gaps, hashes and preservation evidence.

**452 tests pass with no failures or skips.** A separate covered full run
reproduces all 516 genuine artifacts, output counts, parity values and
certificates exactly. Both internal reviews accept the stated scope. Coupled B
certifies every one of 256 fixed controls within 1/8, while the measured
implementation is slower than matched exact Fourier and native evaluation.

## Reproduction contract

Run from the research worktree. The prior study's frozen result digest is checked
before loading its four long configurations. Build and execute the new study:

```bash
framework/.venv/bin/python research/experiments/fixed-geometry/study.py \
  --profile full --output /tmp/fixed-geometry-results.json
```

This emits three separate files: scientific results, a prospective certificate
snapshot, and benchmark records. Arithmetic is deterministic; the snapshot also
includes runtime-dependent object-memory estimates. All certificates
are saved before the native nonmember output oracle is enabled. Both methods
consume physical words and coefficient-side parities. Exact Fourier evaluation
and native output enumeration validate the result after the snapshot is sealed.
Use `--skip-benchmarks` for a deterministic full replication; the `quick` profile
is an integration check with a smaller population and cannot reproduce the
scientific conclusion.

The direct C++ timing includes native lookup and output aggregation. Report its
kernel timing separately from process and serialization time. A, B and exact
Fourier have independent cold banks and reuse each mapper across fixtures.
Compare identical artifact subsets, charging original-state work and all bank
preprocessing. Python certificate timings versus native C++ timings do not prove
a language-independent complexity advantage.

## Independent construction and algebra

```bash
python3 research/reviews/fixed-geometry-build-probe.py \
  --output /tmp/fixed-geometry-build-probe.json
python3 research/reviews/fixed-geometry-theory-checks.py \
  --output /tmp/fixed-geometry-theory-checks.json
```

The build probe uses ordinary full-width elimination and training coefficients;
it evaluates no nonmember law. The theory checker uses synthetic finite laws,
exact fractions and brute-force canonical solving independently of study code.
Both retained JSON outputs have already reproduced byte for byte. Neither is
a substitute for the full native-law experiment or independent review.

## Unit, integration and coverage

After configuring the study's native targets, enable the unchanged native bridge
while running the complete framework and research suites:

```bash
TRAPDOOR_RIBBON_BRIDGE="$PWD/research/experiments/fixed-geometry/build/framework_native/ribbon_bridge" \
  framework/.venv/bin/python -m coverage run \
  --rcfile=research/fixed-geometry-coverage.ini \
  -m pytest framework/tests research/experiments -q
framework/.venv/bin/python -m coverage run --append \
  --rcfile=research/fixed-geometry-coverage.ini \
  research/experiments/fixed-geometry/study.py --profile full \
  --skip-benchmarks --output /tmp/fixed-geometry-covered-results.json
framework/.venv/bin/python -m coverage json \
  --rcfile=research/fixed-geometry-coverage.ini \
  -o /tmp/fixed-geometry-coverage.json
```

Coverage measures Python statements and branches. Native integration is exercised
through the public builder and lookup API; native C++ branch coverage is a
separate measurement and must not be inferred from Python percentages.

The independent integrated run passed 452 tests in about 238 seconds; the covered
full CLI took about 465 seconds. The 15 new study tests include actual-seed
mapping, dependent affine constraints, seal tampering, native layout rejection,
original-build failure accounting and matched baseline reuse.

| Scope | Statements covered | Branches covered |
| --- | ---: | ---: |
| Framework Python | 877/904 | 259/280 |
| All research Python | 2,586/2,697 | 842/950 |
| New fixed-geometry study | 622/662 | 211/252 |

Remaining new-study gaps are mostly invalid-input, corrupted-response and
invariant-failure guards, plus full benchmark CLI dispatch and import guards.
Normal full scientific paths and quick benchmark accounting are covered. The
native source itself remains uninstrumented; no numerical threshold is imposed.
Old unchanged full study CLIs were not repeated for this coverage measurement.

## Exact reproduction and portable evidence

The retained scientific result hash is
`0e5b62571fd9a1181ccb42b93683e3f3f7cbca1341bb83190964c7d32fc805d2`;
the prospective snapshot hash is
`e3c3a00fccfe7e038d4b9ba505eb20fa450744330c7c57471cb9b1987ac927c9`.
The covered parent run has different whole-file hashes. A complete structured
comparison identifies **exactly twelve differing memory estimates** in the
snapshot: three fields for each of four coefficient banks. All arithmetic,
physical words, sources, cache-operation counts and coefficient values agree.
The result JSON differs only in its correctly linked snapshot digest.

The [difference record](reviews/fixed-geometry-reproduction-differences.json)
preserves every differing path and value and the exact normalization used for
comparison. No mathematical or native result is omitted. Treat whole-file hashes
as provenance of those recorded runs, not a cross-runtime byte-equality promise.
The build probe, author theory checker and independent mathematical checker all
reproduce their retained JSON byte for byte.

All 48 scientific source hashes match. All 260 original/default artifacts and
full per-start counts match the prior study; all 256 fixed artifacts match the
independent full-width build probe. Internal independent review recomputed every
B bound and the complete nonzero mask-set equality, and checked benchmark sums
and workloads. Timings were not independently rerun; their arithmetic and scope
were independently audited. The shared-host timing record supports only the
reported absence of an advantage in this implementation.

## Preservation

The original checkout and its existing `AGENTS.md` remain unchanged. The corpus
snapshot has 1,344 files across both recorded roots; all hashes have been
rechecked. Prior experimental outputs and pinned native sources are preserved.
Only research records and the new standalone experiment are extended.

The ledger now has 87 claims across the five evidence categories; the source
catalog has 88 records and the prospectus retains three directions. All claim
source IDs and evidence paths are checked. The [dossier](dossiers/fixed-geometry.md)
and [next-goal draft](next-goal.md) distinguish the completed finite result from
remaining research. Nothing was published, pushed or purchased.
