# Fixed-label follow-up validation

Validated October 13, 2026, from prospectus checkpoint `198228a` on
`codex/finite-trapdoor-framework`. The bounded follow-up is complete. This record
supersedes neither the historical [four-study validation](VALIDATION.md) nor the
[framework validation](../framework/VALIDATION.md); it records the additional
study and the freshly rerun integrated suite. Exact counts and hashes are in
[fixed-label-validation.json](fixed-label-validation.json).

## Tests and reproducibility

From the worktree root:

```bash
TRAPDOOR_RIBBON_BRIDGE="$PWD/framework/build/native/ribbon_bridge" framework/.venv/bin/python -m coverage run --rcfile=research/fixed-label-coverage.ini -m pytest framework/tests research/experiments -q
framework/.venv/bin/python research/experiments/fixed-label-codecs/run.py > /tmp/trapdoor-fixed-label-final.json
cmp /tmp/trapdoor-fixed-label-final.json research/experiments/fixed-label-codecs/results.json
```

The integrated suite passed **383 tests, zero failures and zero skips**, in
158.28 seconds, with the native bridge enabled. This includes 26 new study tests.
The full default CLI independently reproduced the retained JSON byte for byte.
The two standalone mathematical probes were also independently rerun and their
JSON outputs matched byte for byte. Their commands and limits are recorded in
the [theory probe](reviews/fixed-label-theory-checks.py) and
[independent mathematical review](reviews/2026-10-13-fixed-label-math-review.md).
The second probe writes beside its script; the parent reproduction used a copy
in `/tmp` to avoid replacing the retained report.

The full study covers complete binary prefix codecs at ambient widths zero
through four and word multisets of at most four indexed rows. It enumerates
**3,293,320 codec/store pairs** and compares the realizability-promised fixed-law
criterion with the exhaustive store catalog **42,107,579 times**, with zero
mismatches. These totals combine distinct ambient-width problems, including
shallow codecs repeated at larger widths. They are not counts of distinct
abstract tree shapes. See the [study README](experiments/fixed-label-codecs/README.md)
for policy-specific counts, digests, witnesses and exact counting conventions.

The result SHA-256 is
`65e8c1f5699bad067e399ce47d1d6f121da89192aa4113a2d9591ae7a91e5d5a`.
The study source SHA-256 is
`1ffa8a03674f7dd20cf9e4736dc34b648a5f244c0498694552562eee370d14d5`.
The machine-readable record also pins the reused geometry source, tests and
both independent probes. No production framework or native source was changed.

## Coverage and remaining gaps

After the integrated suite, a depth-three CLI was run under appended coverage:

```bash
framework/.venv/bin/python -m coverage run --append --rcfile=research/fixed-label-coverage.ini research/experiments/fixed-label-codecs/run.py --max-depth 3 > /tmp/trapdoor-fixed-label-covered-small.json
framework/.venv/bin/python -m coverage report --rcfile=research/fixed-label-coverage.ini
```

Its width-zero through width-three rows match the corresponding full result.
The separately reproduced full depth-four CLI was **not instrumented**.

| Scope | Statements covered | Branches covered |
| --- | ---: | ---: |
| New fixed-label study | 349/356 (98.03%) | 121/126 (96.03%) |
| All five research scripts | 1,379/1,409 | 412/438 |
| Framework Python | 877/904 | 259/280 |

The new script's seven uncovered statements serialize the crossing witness
found by the full sweep; that path executed in the uninstrumented reproduction.
Other uncovered branches concern optional profiles, cached feasibility and
witness selection. The unit tests independently check the crossing witness.
The earlier four study CLIs were not rerun under this follow-up's coverage, so
their CLI-entry coverage differs from the historical record. Native C++ coverage
was not measured. Standalone review probes are outside this coverage denominator.

## Independent review and interpretation

- [Mathematical review](reviews/2026-10-13-fixed-label-math-review.md): accepted
  all stated theorems within scope; no required correction. Its independent
  raw-XOR probes cover arbitrary allowed sets, prefix fibers, promised laws,
  deletions, code distance, and the parity family.
- [Code review](reviews/2026-10-13-fixed-label-code-review.md): accepted the
  implementation, independently checked 26 tests and the depth-three catalog,
  and audited six retained witnesses. The parent supplied the full-depth
  reproduction and integrated run above.
- [Primary-source comparison](reviews/2026-10-13-fixed-label-prior-art.md):
  identifies the general feasibility criterion with classical partial
  transversals/matroid intersection and first-positive-loss thresholds with
  coding theory. Seven source records retain their differing inspection depths.

The finite results and proofs concern uniform sampling from a **logical row
span**, with distinct prefix leaves. They do not establish native Ribbon query
laws or a new foundational theory. Supplied-subspace feasibility, feasibility
conditional on an already realizable law, and arbitrary-target inverse
realizability remain distinct problems.

Representative compression preserves feasibility but can worsen deletion
robustness. Equal surviving prefix ranks can produce different positive TV
losses. The one-free-tail-bit policy has a crossing Pareto pair in the finite
study; its stores share labels and law but have different spans. No crossing
was found for unrestricted representatives within the bounds, which is not a
general theorem. These findings motivate the narrower quantitative-deletion
target in the [updated dossier](dossiers/codec-construction.md).

## Records and preservation

The current ledger has **64 claims**: 10 prior-art results, 24 local results,
19 invalid or underspecified claims, six unresolved novelty candidates, and
five proposed extensions. The source catalog has **69 records**. The original
prospectus checkpoint's counts remain labeled as historical.

All research JSON files parsed successfully. Claim, source, track and direction
identifiers, local evidence paths, Markdown file links and retained source/result
hashes were checked for consistency.

All **1,344 inventoried source hashes** matched the corpus snapshot. The original
checkout's AGENTS.md hash and all 118 original Git status entries matched the
[preservation checkpoint](preservation.json). Archives, manuscript sources and
the original checkout were preserved. This follow-up adds research artifacts
and updates research records; it does not publish, push or spend money.
