# Fixed-label exact study progress

Date: 2026-10-13. Branch: `codex/finite-trapdoor-framework`; starting baseline:
`198228a`. This implementation-stage log records the experiment investigator's
work in this directory. The investigator made no commit or production-framework,
manuscript or archive edit. Subsequent parent integration, final coverage and
reproduction are recorded in [follow-up validation](../../FIXED-LABEL-VALIDATION.md).

## Observed test-first steps

1. **RED:** 13 tests failed with the explicit missing-study assertion. Tests
   specify indexed duplicate deletion, the zero/root cases, structurally
   derived representative policies, arbitrary allowed-set span feasibility,
   validation, and multiset geometry versus an independent ordered/XOR oracle.
   **GREEN:** immutable cached geometry, exact deletion profiles, and separate
   span-state/Cartesian feasibility oracles made all 13 tests pass in 0.34 s.
2. **RED:** four new aggregation, prior-gap, Pareto, and CLI tests failed because
   `codec_records`, `run_study`, `pareto_profiles`, and file output were absent.
   **GREEN:** 17 tests passed in 0.66 s. The ordered oracle independently checks
   every law/profile group through width two and three rows.
3. **RED:** three new tests failed for absent prefix/full-law feasibility and
   absent saved projected-rank insufficiency witness. **GREEN:** 20 tests passed
   in 0.84 s. The full-law API verifies catalog realizability first; supplied-U
   thresholds agree with Cartesian representative enumeration through width
   two. Both TV/newly-missed-mass and zero-TV/deepest-projection assertions run
   for all nested subspace pairs.
4. The depth-three/four-row pilot took **0.44 s**, peak RSS **24,884 KiB**.
   It checked 12,870 codec/store pairs and 53,809 candidate-law comparisons at
   width three, with zero criterion mismatches and no crossing fronts there.
5. The first full sweep completed in **149.09 s**, peak RSS **44,724 KiB**.
   Width four checked 3,280,065 codec/store pairs and 42,053,065 candidate-law
   comparisons, with zero criterion mismatches. It found exactly one crossing
   Pareto group under the one-free-bit policy. A focused regression now checks
   that codec and its two independent literal deletion profiles.
6. **RED:** a new histogram test failed for the absent minimum-TV distribution;
   a full-versus-compressed affine-fiber test failed for the absent arbitrary
   allowed-set robustness oracle. **GREEN:** 24 tests passed in 1.92 s after
   adding budget histograms and exhaustive bounded `constrained_profiles`.
   Full affine class choices give best one-deletion TV zero; compressed choices
   give `1/4`. The criterion loop now caches each catalog law's ranks once.
7. **RED:** after populating `store_geometry(1,2)`, a regression showed the
   untyped cache incorrectly accepted `store_geometry(True,2)` by key equality.
   **GREEN:** setting `typed=True` on that cache preserves integer validation;
   all 26 tests pass. An in-flight artifact regeneration was stopped before
   editing the source to keep recorded provenance honest; it was not a scientific
   failure. Final regeneration uses the corrected source.

## Coverage and integration

Coverage invocation listed in README: **26 passed in 5.62 s** under branch
instrumentation. Coverage is 348/356 statements, 119/126 branches, 96.89%
combined. Gaps are crossing-witness serialization (executed by the full CLI),
subprocess CLI entry point, cached import/profile branches, and optional witness
argument handling. Tests do not mock catalogs or falsify internal certificates.

The independent parent integration run owns the full framework suite, native
bridge validation, final CLI reproduction, and review. This experiment's
ordinary tests deliberately use bounded oracles and a single selected width-four
codec instead of repeatedly running the complete multi-million-store sweep.

Final source hash at regeneration start:
`1ffa8a03674f7dd20cf9e4736dc34b648a5f244c0498694552562eee370d14d5`.

Final complete CLI regeneration finished in **133.30 s**, peak RSS **45,204 KiB**.
The corrected source preserved all previous feasibility/profile counts and
catalog digests. The 76,968-byte result includes the new minimum-TV histograms
and compressed-fiber robustness witness. Result SHA-256:
`65e8c1f5699bad067e399ce47d1d6f121da89192aa4113a2d9591ae7a91e5d5a`.
Final uninstrumented bounded suite: **26 passed in 1.80 s**. No unresolved test
failure remains in this experiment; the earlier RED and interrupted regeneration
were documented above.
