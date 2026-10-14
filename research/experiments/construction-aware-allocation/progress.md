# Experiment progress

- Frozen config and 64 paired draw streams before native outcomes.
- Eight regression contracts failed as expected before implementation (missing allocation_study module).
- Owner is the experiment worker; parent handles task and branch reviews.
- Native facade, bounded builder, full all-cut ordered-pair oracle, Python exact
  analysis and logarithmic ideal candidate method implemented.
- `cmake ... -DCMAKE_BUILD_TYPE=Release`, `cmake --build ... -j2`, and focused
  pytest: **16 passed**, including two full deterministic study executions.
- Runtime timing is separate from scientific records, including per-artifact
  training/verification and pair/control lookup timing.
- Exact threshold, infeasible floor, plateau and empty-feasible tests cover the
  logarithmic candidate interval; native preprocessing charges are independently
  reconstructed from raw training rows.
- Ruling: shared banks and duplicate measured allocations are evaluated once,
  with aliases and saved work explicit, as permitted by the frozen spec. This
  does not cache candidates within a measured build.
- Initial production run saved under `results/`; useful threshold met in 3/6
  comparisons against repaired uniform. Twenty unique batches retain 41 failed
  artifacts. Source/parameter tuning was not used to obtain these effects.
- Parent code review identified three P2 issues: native output streams were not
  checked, independent verification timing was omitted, and frozen config fields
  were copied without validating the supported contract. Three regression tests
  failed for these defects before fixes; all three passed after fixes.
- Fixes add open/write/flush/close stream errors, complete canonical frozen-input
  guards, independent verification cost/time, total pipeline time, and split bank
  training/query hash calls. Initial run stays unchanged; reviewed results will
  be saved separately and compared.
