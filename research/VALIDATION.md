# Doctoral prospectus validation

This records the four-study checkpoint committed as `198228a`.
The later [fixed-label validation](FIXED-LABEL-VALIDATION.md) adds a fifth study,
new claim/source records and a fresh integrated test run. Counts below are this
checkpoint's historical measurements.

Validated **October 13, 2026**, in `codex/finite-trapdoor-framework`, extending
research checkpoint `ee60b6a` and framework base `079a6a5`. The earlier checkpoint
had 265 passing tests and two studies; the final run below validates the expanded
bundle. Production framework algorithms, pinned native sources, manuscripts,
archives and the original checkout were not modified in this increment.

The [machine-readable record](validation.json) preserves environment versions,
source/result hashes, test counts and coverage totals. Python 3.11.15, phobic
0.4.1, pytest 9.1.1 and coverage 7.16.2 were used. The configured native Ribbon
helper has SHA-256
`21eb6d5dc588f4581df6454ac31ac1c0e912961a06e4b69dbefa32f765a40d98`.

## Integrated tests and reproduction

Run from the worktree root with the framework environment and native helper built:

```bash
mkdir -p framework/build/research-20261013
TRAPDOOR_RIBBON_BRIDGE="$PWD/framework/build/native/ribbon_bridge" framework/.venv/bin/python -m coverage run --rcfile=research/coverage.ini -m pytest framework/tests research/experiments -q
for study in artifact-observation history-refresh codec-geometry observer-design; do
  framework/.venv/bin/python -m coverage run --append --rcfile=research/coverage.ini "research/experiments/$study/run.py" > "/tmp/trapdoor-final-$study.json" || exit 1
  cmp "/tmp/trapdoor-final-$study.json" "research/experiments/$study/results.json" || exit 1
done
framework/.venv/bin/python -m coverage report --rcfile=research/coverage.ini
framework/.venv/bin/python -m coverage json --rcfile=research/coverage.ini -o framework/build/research-20261013/coverage-final.json
```

**357 tests passed in 151.91 seconds, with zero failures and zero skips.** This
includes 245 framework tests, 20 earlier study tests, 23 codec-geometry tests and
69 observer-design tests. PHF/native integration was enabled. Each fresh covered
CLI process reproduced its saved JSON byte for byte. Exact comparisons use
rational probabilities; mutual information and descriptions of the continuous
relaxation use floating point.

| Saved result | Schema | SHA-256 |
| --- | --- | --- |
| [Artifact observation](experiments/artifact-observation/results.json) | 1 | `e2ad3c7a916951bdb44b83ad1dc71f36b13d9ebec6339ba4ba460ca38cc2db0d` |
| [History and refresh](experiments/history-refresh/results.json) | 1 | `27018f1363ada32de2526832ae49509db7ecd65194aecc2db37281af9e6478a8` |
| [Codec geometry](experiments/codec-geometry/results.json) | 1 | `779eb461d9a433b276065e0058fac434282d5e5b8740698480f9707e032db0ad` |
| [Observer design](experiments/observer-design/results.json) | 2 | `bc25da0a163c542d41ac0fea55e936ea0deb69342e51a16702ce2d61a7e96028` |

## Exact finite evidence

The codec study checks **45,359 tree/subspace pairs** at ambient width four:
677 complete prefix trees, 67 subspaces and 28,699 distinct codec/law pairs.
Across widths zero through four it checks 45,805 pairs; that sum includes tree
shapes repeated at different ambient widths. Both adapted-basis constructions
preserve every decoded point and the exact law. Independent canonical-subset
and subspace enumeration checks the minimum generator count. A rank-64 regression
exercises the polynomial affine-fiber construction without point enumeration.

The same study preserves fixed-label and forbidden-reject obstructions. Its
width-two search checks 105 ordered row tuples and finds six law-changing
canonicalizations. At width four, longest-hit greedy fails on 121 codec/law pairs,
and all-hit closure fails on 7,636. These refute broader shortcuts, not the
free-label theorem. Native Ribbon query laws are outside this enumeration.

The observer study independently checks **6,124 channels and 100,608 likelihood
rows**, with no formula or normalization mismatch, plus **477 positive finite
allocations** across five specified scenarios. The width-eight binary case with
`p=(1/2,1/2)`, `pi=1/2`, `t=2`, `E=256` and `n=(1,1)` has unconstrained positive
optimum `(75,181)` or its reversal, accuracy `46343/65536`. Requiring build
success `B>=6/25` leaves 51 feasible allocations and gives `(103,153)` or its
reversal, accuracy `48527/65536`.

Of the channel checks, 5,221 are incompatible with the allocation model's uniform
raw-output support assumption. They are **not** generically impossible channels.
Schema 2 executes total maps `(0,1,0,0)` with nonempty decoder classes and zero
nonmember probability for one valid label. The correction was independently
reviewed; all allocation optima are unchanged. Private-decoder witnesses are
separate observation models, not evidence against a fixed public decoder.

The earlier artifact study verifies all six AND configurations with exact
correctness. Ordered tables plus execution disclose the full two-bit input;
physical canonicalization with a uniform joint codec reduces posterior guessing
to `1/2`, with approximately `0.811278` bits of information. Artifact-only views
reveal no information about the independently sampled input. Its fiber oracle
checks 92 surjections, two priors, 159,438 key/input cases and 16,244 posterior rows.

The history study enumerates 64 shared-key and 256 independent-key GF(4) cases.
Each epoch alone reveals zero information; shared-key pairs disclose the two-bit
secret, while independent-key pairs reveal zero information in the stated model.
These controls do not establish general protocol or cryptographic guarantees.

## Coverage and independent review

Coverage combines the integrated suite with the four sequential CLI runs:

| Python scope | Statements exercised | Branches exercised |
| --- | --- | --- |
| Artifact observation | 178/178 | 38/38 |
| History and refresh | 83/83 | 18/18 |
| Codec geometry | 462/478 | 161/178 |
| Observer design | 314/314 | 78/78 |
| All research scripts | 1,037/1,053 (98.48%) | 295/312 (94.55%) |
| Existing framework | 877/904 (97.01%) | 259/280 (92.50%) |

Codec gaps are defensive invariant failures, a dependent-basis branch excluded
by valid constructors, and subprocess file-output coverage. Existing framework
gaps concern defensive/error and demo paths. Native C++ coverage was not measured.
Coverage establishes execution, not proof or novelty. Both new studies record
failing regressions before implementation/fixes in their progress ledgers.

- [Independent mathematical review](reviews/2026-10-13-canonical-independent.md)
  accepts the canonical theorem under its explicit hypotheses. Its separate
  [oracle](reviews/canonical-checks.py) was rerun, including all depth-four pairs
  and 512 seeded deeper cases; [results](reviews/canonical-checks.json) are saved.
- [Independent code review](reviews/2026-10-13-code.md) accepts both studies after
  resolving the support-scope defect. It independently checked 192 deeper codec
  cases, 33 Cartesian allocation searches and 60 capped-polytope vertex cases,
  then reran the corrected observer suite and schema-2 reproduction.
- [Scientific review](reviews/2026-10-13-scientific.md) accepts the working
  prospectus. Its parameter and identifier findings were corrected; the dated
  final follow-up confirms that evidence integration is complete and finds no
  material reporting inconsistency.
- The [distribution audit's independent arithmetic](reviews/distribution-checks.py)
  reproduces its [saved output](reviews/distribution-checks.json). Five family
  audits retain source locations, negative results and reading limitations.

These are independent internal reviews, not external peer review, institutional
approval or historical-priority clearance.

## Record consistency, preservation and limits

The coverage map has **48 family reading records** for 1,344 selected files and
1,186 byte-distinct contents. This is representative family coverage, not reading
of every version or notebook. The ledger contains **56 claims**: 9 prior-art,
18 local results/models, 19 invalid/underspecified, 5 novelty candidates and
5 proposed extensions. The source catalog contains **62 records**, including
three author-provenance entries; inspection depth varies explicitly by source.

Claim/source/track/direction identifiers, local evidence paths, reading paths,
Markdown file links and JSON syntax were checked. `git diff --check` passed.
The [preservation record](preservation.json) verifies all 1,344 source hashes,
the existing original AGENTS.md and the original checkout's already-dirty Git
status: zero missing or changed inventoried sources.

No new native-law experiment, measured construction-cost comparison, external
competitor implementation or exhaustive novelty review is claimed. Those gaps
and the next bounded experiments are explicit in the
[doctoral prospectus](doctoral-prospectus.md). No publication, push or paid
service was performed.
