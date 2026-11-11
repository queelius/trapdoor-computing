# Fixed-geometry execution ledger

Plan: `research/fixed-geometry-plan.md`; baseline `0f02543`.
Ownership is restricted to this new study directory. No historical study,
framework, native header, manuscript, archive or original workspace was edited.
No commits, publication, network contact or spend were made by this worker.

## Design and scope rulings

- Use the unchanged old public builder/diagnostic source read-only, compiled in
  the new study build directory. Load its Python adapter under a unique module
  name. New `FGF1` features take the returned seed directly; the old `rows`
  convenience method performs an RNG draw and is unsuitable after a retry.
- Reuse exactly four validated prior long fixture configurations. Verify the
  old report SHA256 against `research/native-law-validation.json`. No scanning,
  fixture expansion or threshold tuning enters the scientific run.
- Approach A implements g/R/B, raw Fourier, exact-geometry-plus-residual and
  decoder-indicator bounds. Exclude the old conditional-output-TV term: it
  depends on output counts and does not satisfy prospective input separation.
- Approach B uses Gaussian reduction of augmented prefix constraints, combines
  duplicates, subtracts before/after coefficients before absolute values and
  takes the seven-subset refinement within B. Capped fields certify scalar
  TV prediction error; with unequal ideal spans they do not universally upper
  bound the uncapped signed-error-measure norm.
- Save all prospective certificates and needed J values before any nonmember
  output oracle. The typed sealed-stage API checks the saved snapshot hash.
  Native oracle and the unchanged bridge compare every declared query afterward.
- Timings are separate from deterministic evidence. Each algorithm has a cold
  mapper-long bank reused across both layouts. Matched fixed-control warm
  comparisons cache baseline bounds/prefixes/laws equally. The direct baseline
  uses actual C++ public lookup and exact map aggregation. Python-versus-C++ or
  process-serialization times cannot establish an algorithmic theorem.
- No worker commits: parent integrates and commits after independent review.

## Red/green evidence

Initial test collection failed because the new coefficient module did not exist.
Core affine, bank, toy raw-XOR, genuine native geometry and retry tests then
passed. An expected-law dictionary originally omitted zero-mass leaves; the
independent expected-law representation was corrected, preserving calculations.

Independent review found these substantive robustness/accounting cases. Each
regression was observed failing before correction:

1. Failed original builds with successful deletion builds raised `KeyError`.
   They now retain successful states and mark comparison unavailable.
2. A malformed benchmark artifact with header row/count mismatch was accepted
   by upstream deserialize (another mismatch could segfault). `FGB1` now
   validates width, rows, member count, word count and exact remaining bytes
   before deserialize; malformed cases cleanly return status 1.
3. B native matching by regime included builds B did not evaluate after original
   failure. Matching now derives from measured artifact keys; the zero-comparison
   regression checks zero matched native time.
4. Regime summary equated successful builds with available comparisons. It now
   separately reports successful/failed deletion builds and available/unavailable
   comparisons; an original-failure regression confirms all surviving builds.
5. Matched warm scope initially lacked equal baseline reuse. A/exact/native now
   cache original laws/bounds equally with B, and a quick regression requires
   exactly 12 warm fixed deletion evaluations for every method.

Additional boundaries cover dependent/duplicate/inconsistent affine systems,
rank zero, arbitrary uint32 bases, zero-weight starts, exact coefficient parity,
mapper/query-law cache separation, genuine 192/189 geometry, actual-seed retry,
member correctness, certificate sealing/tampering and prior-digest rejection.

Final commands and full artifact hashes are appended after execution.


## Full execution

`python research/experiments/fixed-geometry/study.py --profile full` exited 0.
All 516 builds succeeded on their first attempt. The prospective snapshot was
saved before output validation; every 65,536-query native law matched the
unchanged bridge and signed Fourier law. All member lookups were correct.
Original/default artifact hashes and full per-start counts matched the preserved
old study. All 256 fixed-control artifact hashes independently matched the
parent build-only probe; all fixed difference ranks were at most one and 23
word vectors were unchanged.

B certifies all 256 fixed deletions at 1/8; maximum bound 8343/131072. A alone
certifies none of those controls. Default concentrated states have 128 actual
1/8 violations, while default diffuse has no actual violation but only 124/128
A certificates pass. The measured B method is slower than both standard exact
Fourier and actual C++ enumeration. No measured cost advantage is claimed.

Full hashes: scientific results
`0e5b62571fd9a1181ccb42b93683e3f3f7cbca1341bb83190964c7d32fc805d2`;
prospective certificate snapshot
`e3c3a00fccfe7e038d4b9ba505eb20fa450744330c7c57471cb9b1987ac927c9`;
nondeterministic benchmark snapshot
`9d99712e9676a5d84d288444ef426179009961e486952ee52fce8db3135addb6`.
Old results remain
`8f8e6df5d9707f8ed44a63a70a6d52fda5cd6769bf552adb9f5f3dfebac40c51`.

Independent code review found no remaining substantive issue after the recorded
regression fixes. Parent owns final whole-repository tests, fresh integrated
coverage and independent full scientific reproduction. Worker focused test and
coverage output follows.


Focused verification command:

```sh
COVERAGE_FILE=research/experiments/fixed-geometry/.coverage python -m pytest -q research/experiments/fixed-geometry --cov=research/experiments/fixed-geometry/fgstudy --cov-branch --cov-report=term-missing --cov-report=json:research/experiments/fixed-geometry/coverage.json
```

Result: **15 passed** (39.54 s); 606/659 statements and 209/250 branches covered.
Remaining gaps concern input/response guards, CLI and full-only branches.
Native C++ coverage is unmeasured. Frozen scientific source manifest still
matches all 48 entries after documentation/audit edits.

One-off deterministic coefficient audit saved only JSON (temporary source was
removed). It independently regenerates decoder prefix coefficients and confirms
exact equality of A/B/exact nonzero fixed192 mask sets, not just equal counts:
57,781 masks and 918,559 bitplane XORs each. Exact has 258 additional zero masks.
Its set hashes and calculation recipe are in `coefficient-reuse-audit.json`.
This supplies a deterministic negative bank-work finding separate from noisy
Python/C++ timing. No core source changed after full-run freeze.
