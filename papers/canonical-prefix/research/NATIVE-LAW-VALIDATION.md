# Native-law deletion validation

Date: October 13, 2026. Baseline: `c61df92b13ad2877596450f20c1646746f1bc05a`.
Worktree: `codex/finite-trapdoor-framework`. The
[structured record](native-law-validation.json) contains exact execution logs,
source/result hashes, coverage gaps, independent-check outputs and preservation
checks. Scientific interpretation is in the [dossier](dossiers/native-law-deletion.md).

## Acceptance result

- **437 unit and integration tests passed; zero failures or skips.** The new
  native-law study contributes 37 tests. The unchanged native bridge was enabled.
- The complete native CLI independently reproduced the retained full result
  **byte for byte**, while instrumented for Python branch coverage.
- 268 build outcomes include 266 successes and two explicitly unsupported empty
  rebuilds. There are no nonempty failures or retries in the scientific fixtures.
  Retry/exhaustion paths have separate native integration tests.
- All 17,432,576 queries per full run matched native lookup, physical XOR and
  the unchanged bridge. The same 65,536 nonmember keys were used for every state.
- All 40 source-hash entries in the result match. The full result SHA-256 is
  `8f8e6df5d9707f8ed44a63a70a6d52fda5cd6769bf552adb9f5f3dfebac40c51`.

The first integrated run had 433 passes and four failures caused by a generic
`run` module import colliding with observer-design. Tests now load this study's
runner under a unique name without replacing another module. Independent normal
and deliberately preloaded combined runs each pass 106 tests; the complete
suite then passes all 437. The failed run and correction remain in the record.
Earlier review also corrected zero-key artifact rejection and a clipped Fourier
inequality. No scientific result was altered by the test import correction.

## Environment and reproducible commands

Recorded environment: framework Python 3.11.15, system Python 3.10.20,
pytest 9.1.1, coverage.py 7.16.2, CMake 4.4.4 and GNU C++ 13.3.0 at
`/usr/bin/c++`. The native pin is
`be92fa6f1ea982f0758851e830e3a9aee94ee357`. Compiler identity is stored in the
result; another compiler path may change provenance bytes without changing laws.

From the worktree root, with the existing framework test environment:

```bash
cmake -S research/experiments/native-law-deletion -B research/experiments/native-law-deletion/build -DCMAKE_BUILD_TYPE=Release
cmake --build research/experiments/native-law-deletion/build -j2
export TRAPDOOR_RIBBON_BRIDGE="$PWD/research/experiments/native-law-deletion/build/framework_native/ribbon_bridge"
framework/.venv/bin/python -m coverage run --rcfile=research/native-law-coverage.ini -m pytest framework/tests research/experiments -q
framework/.venv/bin/python -m coverage run --append --rcfile=research/native-law-coverage.ini research/experiments/native-law-deletion/run.py --profile full --output /tmp/native-law-reproduced.json
cmp research/experiments/native-law-deletion/results.json /tmp/native-law-reproduced.json
framework/.venv/bin/python -m coverage report --rcfile=research/native-law-coverage.ini
```

The recorded integrated run used an already-built unchanged bridge at
`/tmp/trapdoor-deletion-native-build/ribbon_bridge`; the commands above build
the same source locally alongside the helper. The runner also checks the bridge
built alongside that helper. Passing `--profile quick` changes the query law
to 256 keys and reduces deletions; it is an integration control, not the full result.

Final covered suite duration was 176.387 seconds; the covered full CLI took
192.951 seconds. Exact command vectors and outputs are in the structured record.
Coverage data goes under ignored `framework/build/`; reproduction outputs use
separate temporary paths to preserve the retained scientific evidence.

## Coverage inspection

This is a fresh complete suite followed by the full native-law CLI. Earlier
unchanged study full CLIs were not rerun solely to inflate coverage.

| Python scope | Statements | Branches |
| --- | ---: | ---: |
| Framework | 877/904 | 259/280 |
| All seven implemented research studies | 1,973/2,035 | 639/698 |
| New native-law study | 268/269 | 114/128 |
| New law calculations | 77/77 | 41/44 |
| New native adapter | 98/99 | 37/46 |
| New runner, including full CLI | 93/93 | 36/38 |

The missing adapter statement rejects an invalid requested seed/attempt cap.
Other partial branches cover malformed response magic/counts/geometry, bridge
failure, invalid law inputs, scanning past the first selection chunk, and a
successful deletion after an unsuccessful initial build. Native request parsing,
empty builds, malformed layouts, cap exhaustion and genuine retry behavior have
direct checks. Coverage does not claim every defensive branch was exercised.

**Native C++ statement/branch coverage was not measured.** Python coverage is
not a proxy for it. Native assurance here consists of integration tests, strict
protocol checks, independent source review, and exhaustive query agreement for
the declared artifacts. No production source changed.

## Independent mathematical and implementation checks

The [mathematical review](reviews/2026-10-13-native-law-math-review.md) accepts
the corrected conditional certificate and construction-specific calculations.
Its checker independently verifies 3,072 raw layout/law cases, 12,288 sparse-mask
checks, 510 native-width one-row laws, 326 reduced shared-hash support cases and
18 union-mask checks. The derivation's separate checker verifies 8,768 layout/law
cases and 56 one-row feature laws. These synthetic checks are distinct from
native builder tests and do not establish native hash quality.

The [code review](reviews/2026-10-13-native-law-code-review.md) independently
checks 1,000 raw-XOR laws, 1,000 rational square-root bounds, native zero/retry
cases, 55 proper truncated request prefixes and additional malformed protocols.
A standalone retained-count audit checks all 266 artifact hashes/laws and 260
transfer comparisons. The parent additionally reruns all native queries, closing
the distinction between auditing retained counts and reproducing native outputs.

The [boundary probe](reviews/native-law-boundary-probe.py) uses only the
unchanged TFR1 bridge and the prior adapter, not the new diagnostic or law helper.
It independently reproduces the three seed-42 artifacts, their query laws and
the `1051/4096` gap between one-row survivors. Its two-leaf decoder is injective
on the rank-one support and agrees with the study's comb there.

All six checker outputs were independently rerun and matched their saved JSON
byte for byte. Examples, from the root after building the native helper:

```bash
python3 research/reviews/native-law-theory-checks.py --output /tmp/native-law-theory-checks.json
python3 research/reviews/native-law-review-checks.py
python3 research/reviews/native-law-boundary-probe.py "$TRAPDOOR_RIBBON_BRIDGE" --output /tmp/native-law-boundary.json
python3 research/reviews/native-law-independent-review.py
python3 research/reviews/native-law-report-audit.py
python3 research/reviews/native-law-protocol-audit.py
```

The mathematical review checker writes its adjacent deterministic JSON; the
three code-review checkers write their corresponding JSON under `/tmp`. The
structured validation stores hashes and expected outputs for every checker.
Independent internal reviews are not external peer review or novelty clearance.

## Preservation and interpretation limits

All **1,344 inventoried source files** match the prior SHA-256 snapshot, with no
missing files. Original AGENTS.md and the original checkout's Git status match
the preservation record. Native headers, framework, formalism, manuscripts and
archives are unchanged. Research work was local: no push, publication, external
contact or spending occurred.

The conditional certificates improve support-only ceilings, but the predeclared
structural `1/8` target fails. Exact diffuse deviations nevertheless meet it for
every tested deletion; certificate slack is not an actual threshold violation.
The results concern a fixed finite query law and emitted artifacts, not random
construction guarantees, all nonmembers, adaptive traffic or privacy. Measured
parity counts do not establish a predictive algorithm or a new general theorem.
The dossier and updated prospectus specify the next bounded control and allow
an inconclusive outcome.
