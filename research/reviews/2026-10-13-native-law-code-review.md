# Independent code review: native-law deletion study

Date: 2026-10-13. Internal independent review agent.

## Verdict

Reviewed: `research/experiments/native-law-deletion/{CMakeLists.txt,native_probe.cpp,native.py,laws.py,run.py,test_native_law_deletion.py,README.md,results.json}` in the research worktree, against baseline `c61df92`, the native-law implementation plan and mathematical derivation. The native headers and production framework were also compared with the baseline; neither changed. The final full-results SHA-256 is `8f8e6df5d9707f8ed44a63a70a6d52fda5cd6769bf552adb9f5f3dfebac40c51`.

### No issues found

No remaining correctness, security, or design finding reached confidence 80. Accept this implementation as a bounded fixed-artifact, finite-query-law study. Its failure to meet the predeclared 1/8 target is an experimental finding, not an implementation defect. Do not extend this acceptance to all query keys, random construction guarantees, future RHS assignments, adaptive queries, or production security.

The diagnostic helper uses public builder, seed, serialization, deserialization and lookup APIs. Its copied start/coefficient calculation matches the pinned literal row formula and calls the upstream fingerprint. Actual XOR output is checked against native lookup; the runner additionally checks every declared query against the unchanged bridge. Requested seeds, successful RNG draws, retry indices, empty input and nonempty failure states are distinguished. Original indexed rows are retained, repeated RHS values remain separately deletable, and the fixed two-byte query universe is disjoint from every original training member.

The law calculations recompute geometry for every rebuilt artifact, check physical/logical span identity and local output support, weight starts by actual query counts, and retain signed geometry cancellation. The g/R/b/B terms, Fourier/mixed bounds, affine-decoder indicator coefficients and transfer bounds match the derivation. Square-root bounds use rational upward rounding. Comparison with the support-only ceiling and the separate 1/8 target is correct. Configuration generation stays within the two declared families and two requested seeds.

The initial zero-key serialized-layout mismatch with the unchanged bridge was corrected during review in both the C++ helper and Python parser, with a regression test. Bounded key-selection exhaustion and nonempty retry behavior now also have direct tests. These are resolved findings, not outstanding objections.

### Verification performed by this reviewer

- Final focused suite: `python3 -m pytest -q research/experiments/native-law-deletion/test_native_law_deletion.py` — **37 passed**.
- Standalone quick CLI: 24 build outcomes, 22 successful artifacts and two explicit empty failures; every successful quick query checked by the helper and unchanged bridge. The quick run exercised the same runner with a distinct 256-key law; the full evidence is retained.
- Independent raw-XOR checker: **1,000** deterministic random physical-layout/finite-coefficient laws on arbitrary 32-bit bases, rank at most three. Direct XOR counts and independently formed tail closures agree with P, Q, uniform-span TV, weighted conditional discrepancy, forced-zero mass and Fourier terms. Raw, mixed and decoder bounds hold. This checker imports the implementation to compare it with independent calculations; it is not a wholly implementation-independent proof.
- Independent rounding checks: **1,000** positive rational squares satisfy `sqrt_upper(q)^2 >= q`.
- Native nonempty all-zero RHS case: succeeds and has all-zero outputs and certificate zero.
- Separate genuine retry fixture: requested seed 44, attempt one fails, attempt two succeeds with actual seed `4128681134126209196`; cap-one failure, cap-two success and member lookup agree. This test fixture is not an added experiment family.
- Protocol audit: all **55** proper truncated prefixes of a valid build request rejected; trailing bytes, wrong magic, NaN epsilon, invalid geometry, excessive count and zero-key serialized artifact rejected.
- Full-report retained-count audit: all **266** successful artifact hashes, physical/logical spans, P/Q laws, raw/decoded distances and **260** transfer comparisons agree with independent counting. All source SHA-256 entries match the frozen source files. This audit rechecks retained counts; it does **not** independently execute all 266 full native query runs.
- README fixture maxima and pass counts agree with full results: each diffuse fixture passes the raw/decoded strict target on 62/64 deletions; both short fixtures pass on 0/2; both concentrated fixtures pass on 0/64.
- Parent's unchanged-TFR1 boundary probe matches all three seed-42 artifact hashes, seeds, row counts, raw laws and decoded transfer losses. Deleting index 0 changes the law by `5697/65536`; deleting index 1 changes it by `11119/65536`. The survivor-law gap is `1051/4096`; half-gap lower bound is `1051/8192`. Its two-leaf decoder is injective on the rank-one support, so this comparison with the study's four-leaf decoder is valid.

### Limits of this review

Full independent execution of all 266 native states and integrated coverage belong to the parent review. No C++ branch-coverage claim is made. Python statement coverage or combined branch observations must not be described as the fraction of actual native branches exercised. The certificates derived from measured parity counts are conditional structural diagnostics for the realized artifacts, not a proof of uniform small bias for the native hash. Source and artifact hashes establish reproducibility of this snapshot, not upstream cryptographic provenance beyond the repository's retained pinned-source records.

### Review evidence

Run the Python checkers from the repository root after building the helper. The independent checker optionally accepts a repository-root argument. The parent copied the following review evidence into this directory without changing the checker calculations. The scripts write their rerun JSON to `/tmp`; compare it with these retained records:

- `native-law-independent-review.py`, `native-law-independent-review.json`
- `native-law-report-audit.py`, `native-law-report-audit.json`
- `native-law-protocol-audit.py`, `native-law-protocol-audit.json`

The reviewer changed no repository files.

### Integrated import-isolation follow-up

The parent integrated run exposed a real test-harness defect: four native-law tests used generic `run` imports and could receive an observer-design runner already cached in `sys.modules`. The worker corrected the tests to load `native-law-deletion/run.py` explicitly as `research_native_law_deletion_runner`, and passed that uniquely named module through a session fixture to all four affected tests. The fix leaves the preexisting `run` module intact and changes no scientific implementation or result file. This finding is resolved.

The reviewer independently ran the combined observer-design and native-law suites: **106 passed**. A second combined run first loaded observer-design under the generic `run` name, then executed both suites: **106 passed**; `sys.modules['run']` still referred to the original observer module afterward. These checks cover the actual cached-module trigger as well as ordinary combined collection.

The final reviewed test SHA-256 is `b30e451961be1bd0902967cbd57bf8a2a1203d8750b39ae72f170158adfe3e68`. Full results retain SHA-256 `8f8e6df5d9707f8ed44a63a70a6d52fda5cd6769bf552adb9f5f3dfebac40c51`; all scientific source hashes remain matched. Acceptance stands, with no outstanding finding at confidence 80 or greater.
