# Decoder-aware deletion-design validation

Date: October 13, 2026. Baseline: `a0d6ee3` on
`codex/finite-trapdoor-framework`. **Accepted research checkpoint:** mathematical
and code reviews passed, the complete suite passed, all new retained experiments
were independently reproduced, and source preservation checks passed.

The [structured record](deletion-design-validation.json) contains exact commands,
timings, output, hashes, per-file coverage gaps and scope limits. The
[dossier](dossiers/deletion-design.md) assesses the scientific outcome. Correctness
within the model is supported; historical novelty remains unresolved.

## Environment and complete test run

The framework virtual environment used Python 3.11.15, pytest 9.1.1 and
Coverage.py 7.16.2. Standalone review probes also ran under Python 3.10.20.
The unchanged native bridge built with GNU C++ 13.3.0 and CMake 4.4.4, using
artifact pin `be92fa6f1ea982f0758851e830e3a9aee94ee357`.

From the isolated worktree root:

```bash
cmake -S framework/native -B /tmp/trapdoor-deletion-native-build
cmake --build /tmp/trapdoor-deletion-native-build -j2
TRAPDOOR_RIBBON_BRIDGE=/tmp/trapdoor-deletion-native-build/ribbon_bridge framework/.venv/bin/python -m coverage run --rcfile=research/deletion-design-coverage.ini -m pytest framework/tests research/experiments -q
```

Result: **400 passed, zero failures, zero skips**, pytest time 173.31 seconds.
This includes all framework unit/native integration tests and all six implemented
research studies. The new study contributes 17 tests. No production framework,
native source, manuscript or archived source changed.

## Full experiment reproduction

```bash
framework/.venv/bin/python -m coverage run --append --rcfile=research/deletion-design-coverage.ini research/experiments/deletion-design/run.py --profile full --output /tmp/trapdoor-deletion-final-results.json
cmp research/experiments/deletion-design/results.json /tmp/trapdoor-deletion-final-results.json
framework/.venv/bin/python -m coverage report --rcfile=research/deletion-design-coverage.ini -m
```

The full covered CLI completed successfully in 171.514 seconds and reproduced
the retained JSON **byte for byte**. The time is one instrumented run, not a
solver speedup comparison. Result SHA-256:
`ecf09c062b9121e35f1ae48198bf96a704864a75917a16995f23200f8e243ccf`.
Source hashes for the design, runner, tests and reused geometry are embedded
in that result and checked by the independent code reviewer.

| Check | Count |
| --- | ---: |
| Declared family/configuration cases | 124 |
| Candidate representative multisets | 13,575 |
| Stores spanning exactly required U | 8,625 |
| Independently enumerated indexed deletion subsets | 1,548,192 |
| DP transition attempts | 705,326 |
| Method disagreements | 0 |
| Cases with equal rank-loss profiles and unequal TV profiles | 19 |
| Case/budget pairs with ambiguous maximum-distance ties | 46 |
| Strict TV improvements over the best maximum-distance store | 0 |

The complete configurations, representative/deletion witnesses and both ends
of every maximum-distance tie range are retained. [Study documentation](experiments/deletion-design/README.md)
states the three families and finite limits. The original fixed-label full
results and source/test hashes still match their prior acceptance record;
that unchanged larger study was not unnecessarily rerun here.

## Coverage and untested boundaries

These numbers combine the fresh integrated suite and covered full new CLI.
They are raw statement and branch counts, avoiding confusion between branch
coverage and Coverage.py's combined percentage.

| Scope | Statements covered | Branches covered |
| --- | ---: | ---: |
| New `design.py` | 174 / 181 | 58 / 66 |
| New `run.py` | 170 / 176 | 59 / 66 |
| New study total | 344 / 357 | 117 / 132 |
| All research Python in this session | 1,717 / 1,766 | 527 / 570 |
| Framework Python | 877 / 904 | 259 / 280 |

The new study has 96.4% statement and 88.6% branch coverage. Remaining design
lines are malformed-input/type/width/threshold guards; the runner retains
assertion-failure paths and an unexercised no-feasible-store branch in its full
family analysis. Dedicated optimizer tests and independent randomized checks
do exercise infeasibility. Missing lines and branch endpoints are retained in
the JSON record. Coverage does not prove a theorem, priority or native law.
Native C++ coverage was **not measured**. Older study CLI-only branches may
have separate coverage in earlier validation records; those measurements are
not silently merged with this session.

## Independent proofs, code review and probes

[Mathematical review](reviews/2026-10-13-deletion-design-math-review.md) accepted
occupancy, maximal-bad cuts, the cap DP, coding reductions and the restricted
hardness scope. A clarification distinguishes evaluating the optimum from
returning a unique supplied tuple. The accepted derivation hash is
`bf5090903b5695ae2d6e93d4d0739d231e1b6baa60060cd4226e714865d6eb5d`.

[Code review](reviews/2026-10-13-deletion-design-code-review.md) initially rejected
ambient affine-span enumeration before intersection with U. A guarded regression
failed safely on the old code; the revised implementation enumerates U alone
and uses affine membership reduction. Re-review accepted it after width-256
rank-zero and 1,225 exhaustive membership comparisons, all study tests and
225 additional randomized instances. Full-history witness copying is disclosed
as an O(m) overhead relative to the theorem's pointer implementation.

The theory author's independent checker covers 13,255 codec/store pairs,
60,225 occupancy comparisons, 209,345 cut checks, 109,675 nested-law checks,
2,485 affine-slot optimum checks and 8,747 coding-reduction checks. The separate
mathematical reviewer uses another raw-XOR implementation, including 10,484
cap-equivalence tuples and four explicit cap-at-t counterexamples. Neither
imports production geometry or optimization. The code reviewer's two additional
probes reuse the runner's independent raw-XOR baseline and disclose that boundary.

All five retained probe reports reproduced byte identically in the parent run:

```bash
python3 research/reviews/deletion-design-theory-checks.py --output /tmp/trapdoor-deletion-theory-parent.json
cmp research/reviews/deletion-design-theory-checks.json /tmp/trapdoor-deletion-theory-parent.json
cp research/reviews/deletion-design-review-checks.py /tmp/trapdoor-deletion-review-parent.py
python3 /tmp/trapdoor-deletion-review-parent.py
cmp research/reviews/deletion-design-review-checks.json /tmp/trapdoor-deletion-review-parent.json
python3 research/reviews/deletion-design-code-review-randomized.py --root "$PWD" --output /tmp/deletion-design-code-review-randomized-parent.json
cmp research/reviews/deletion-design-code-review-randomized.json /tmp/deletion-design-code-review-randomized-parent.json
python3 research/reviews/deletion-design-code-review-membership.py --root "$PWD" --output /tmp/deletion-design-code-review-membership-parent.json
cmp research/reviews/deletion-design-code-review-membership.json /tmp/deletion-design-code-review-membership-parent.json
python3 research/reviews/deletion-native-probe.py /tmp/trapdoor-deletion-native-build/ribbon_bridge > /tmp/trapdoor-deletion-native-parent.json
cmp research/reviews/deletion-native-probe.json /tmp/trapdoor-deletion-native-parent.json
```

The mathematical reviewer script writes beside its own file, hence the temporary
copy. The native report records the absolute bridge path; use the displayed
build path for byte-identical comparison. Source/result SHA-256 values for every
probe are saved in the structured validation record.

## Native relevance and limits

The [native audit](reviews/2026-10-13-deletion-native-mapping.md) proves span
equality for successful nonempty logical rebuilds from the pinned solver and
member checks. It does not prove uniform query sampling. Its probe distinguishes
logical deletion/rebuild, physical zeroing, invalid raw omission and accepted
physical compaction. Compaction preserves a rank-one span yet forces constant
nonzero output, at TV `1/2` from the uniform-span reference for the post-state.
The all-keys argument is exact; 257 observed nonmembers corroborate it.

That altered state is not builder-emitted and no erase API is claimed. The
initial finite query counts are empirical, and the reported `1/2` is not an
empirical before/after TV. All-deleted logical rebuilding is unsupported by
the native bridge. A native robustness theorem needs independently justified
query-law deviations uniformly over the relevant successful rebuilds.

## Records, preservation and completion boundary

The ledger contains **74 claims**: 10 prior-art, 33 local results/models,
20 invalid or underspecified, 6 unresolved novelty candidates and 5 proposed
extensions. There remain only three selected research directions. The catalog
has **83 source records**, including three author-provenance records. Sixteen
fresh inspections add fourteen works and refresh two existing records. Reading
depth and inaccessible original texts are explicit in the primary-source report.

All 1,344 inventoried source hashes matched; no files were missing or changed.
The original AGENTS.md hash and original 118-entry Git status matched
[preservation.json](preservation.json). Research changes stay in the isolated
worktree. No publishing, pushing, contact or spending occurred.

This checkpoint completes the bounded investigation with supported local
theorems/algorithm, exact known-work reductions and unresolved historical novelty.
It does not claim a dissertation contribution or a native robustness guarantee.
The next bounded goal is a useful native-law transfer bound, or a reproducible
failure finding, under logical deletion and rebuild.
