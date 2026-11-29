# Independent code review: local packet tooling

Date: 2026-11-15. Scope: `monograph/edition-2026-11-15/publication/{build_packet.py,reproduce.py,test_reproduce.py,experiments.json,packet-spec.json}`, with README and the included scripts' local dependencies checked for layout. This is independent AI code review, not a mathematical research round, human review, an authorization to publish, or verification of a deposited record. The reviewer did not author the packet tooling. No tooling source was changed by this review.

## Findings before the source freeze

### P2: packaged bytes can differ from the verified frozen bytes

`build_packet.py` first reads each source into `data`, compares that byte string against `git show HEAD:path`, and hashes it for `SOURCE-PINS.json`. It then calls `shutil.copyfile(source,destination)`, which reads the live source again. A concurrent edit between the read/check and the copy can therefore enter the archive. The generated MANIFEST hashes the copied bytes, so manifest verification passes even though SOURCE-PINS describes different bytes and the source was not frozen as claimed.

Independently reproduced using an isolated temporary repository-shaped fixture, mocking only Git's frozen contents and the copy boundary: the source initially contained `frozen`, Git returned the same bytes, and the copy callback changed the live file to `changed-after-check`. The builder completed successfully. The destination's SHA-256 differed from its SOURCE-PINS entry, while the destination's MANIFEST entry matched its changed contents.

Recommended fix: write the already verified byte string directly with `destination.write_bytes(data)` instead of reopening the source. An alternative is to copy from the frozen Git blob rather than the working file. Add a builder regression that mutates the live source after verification and checks the output still contains the verified bytes. This is consequential in a shared working tree, and the final archive should be built only after the fix.

### P2: a failed rerun can leave a stale successful report

`reproduce.main` uses a persistent `_run/report.json` but writes it only after every job succeeds. A failed job, timeout, or result mismatch during a later run raises before replacing the old report. Fresh failing logs can then coexist with an earlier successful report without a run identifier or failure status.

Independently reproduced in a temporary packet fixture: an existing report contained `{"previous_run":"success"}`; a manifest-valid job exited with status 3; the runner raised `RuntimeError`, but the old report remained byte-for-byte unchanged. The command does fail correctly; the defect is misleading retained reporting, not acceptance of wrong scientific output.

Recommended fix: invalidate the old report before starting a new run, or write an explicit running/failed report and a run identifier. Include manifest-verification failure in the invalidation path if a previous run report is meant to describe the latest invocation. Preserve useful stdout/stderr when a job fails, and add a regression around a failed rerun. The final packet's first run in a newly extracted directory is unaffected, but reproducibility documentation explicitly permits later reruns.

## Checks that passed

The six existing `test_reproduce` tests passed before changes. They test changed and missing bytes, duplicate and empty manifest entries, absolute/escaping packet paths, strict integer/bool distinction, float display tolerance, scientific-result mismatch after process success, process failure, and the explicitly declared environment metadata exclusion.

The structured result comparison matches the claimed numerical policy for this packet. Integers and rational strings are exact; dictionaries must have identical keys, list order is significant, and type checks reject `True` in place of integer 1. Floats use absolute tolerance `1e-12` with zero relative tolerance. Only the independent composition report's top-level Python-version field is ignored. None of the configured numerical result fields are silently dropped.

The configured jobs have unique names, all run using the current Python interpreter, and the relative working directories match the archive layout. The five comparison jobs correspond to the README's claim of five referenced experiment reports. The independent composition check's local config lookup resolves to the included `composition/config.json`; closure and historical witness scripts import local standard-library-only modules that are also included. No Git checkout, network service, secret, or third-party Python package is needed to execute the packet's main reproduction jobs.

The manuscript Makefile's source, macros and bibliography are included. It builds into a new local `build/` directory, while the frozen supplied PDF remains separately available. LaTeX and BibTeX are external build prerequisites declared in the README; they are not required for Python checks. The output PDF occurs in two intentional locations, root and validation evidence, with different destinations.

The builder verifies each selected source against a single captured HEAD and rejects uncommitted or changed included files. This is an effective source-freeze gate once the byte-copy race is repaired. Source and destination containment checks prevent the configured files from escaping their roots. Selection uses explicit named files plus extension/name-filtered traversal of narrow evidence directories; it does not recursively include the entire repository. No source repository visibility or external publication action is present.

## Boundaries and nonblocking observations

The manifest is an integrity inventory, not authentication. Its own bytes are not self-hashed, and `verify_manifest` checks listed files rather than rejecting every additional file. That is consistent with the documented generated `_run/` directory and ordinary Python caches. It should not be described as proving the trustworthiness of an arbitrary downloaded manifest or verifying a digital signature.

The package includes its experiment runner and all scientific inputs, but does not currently include its assembly script and selection specification. It is self-contained for verification, finite experiments and rebuilding the manuscript; reconstruction of the exact selection process remains tied to the pinned source repository. No claim of byte-identical ZIP regeneration is made. ZIP filesystem timestamps and rebuilt PDF timestamps can vary.

Destination duplication is checked by the destination string rather than its resolved canonical form. The reviewed specification uses normalized relative paths and has no aliases, so this is not an active defect for the selected packet. Likewise job names are trusted local configuration, not an exposed untrusted API; current names cannot escape the `_run/` directory. A future generic packaging tool would merit stronger schema and normalized-path validation.

Failed assembly can leave its newly created partial output directory. A repeated invocation with that same directory is refused. This is visible operational behavior, not a claim that a failed build produced a complete packet; the integrating author should use a new output directory or remove only the known failed temporary output.

## Validation commands and disposition

Executed from the publication tooling directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v test_reproduce
```

Result before repairs: six tests passed. Two separate isolated temporary-fixture checks reproduced the findings above. The reviewer did not build a final frozen packet, because the integrating author had not yet completed the source freeze and was about to perform full build/extract/run validation. That complete run remains the appropriate integration gate.

Initial disposition: repair the two P2 findings before freeze; no other blocker found in the configured layout or comparison logic. Any verified fixes and updated source hashes are recorded below.

## Verified repairs and final disposition

Both findings are resolved in the reviewed source. The builder now writes `destination.write_bytes(data)`, so it archives the exact bytes already compared with the captured Git commit. The full-run path now unlinks `_run/report.json` before manifest verification, preventing both validation failures and later experiment failures from leaving an earlier successful report. `--verify-only` deliberately preserves an earlier full-run report, as it is not a replacement experiment run.

The author added `test_build_packet.py` for copy-time mutation and a stale-report regression in `test_reproduce.py`. I independently ran `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -v` from the tooling directory: **all eight tests passed**. Seven runner tests are included in the packet's configured `packet-tests` job; the assembly test remains a source-tooling test, because the assembly script is not needed for extracted-packet reproduction.

I also reran my own isolated fixtures, independent of those new regressions. A source changed during its Git-content verification still produced original verified bytes in the output file and ZIP, with the matching SOURCE-PINS hash. Both a process exit failure and an earlier manifest-checksum failure removed the preceding full-run report. These checks passed.

**Final disposition:** no remaining blocker found in the reviewed packet tooling and declared file/job configuration. The final source freeze and fresh build/extract/full-run validation remain the integrating author's integration gate. This review does not claim that the final archive has already passed that gate, and does not authorize publication.

Reviewed post-fix source hashes:

- `monograph/edition-2026-11-15/publication/build_packet.py`: `ae7d8542194dd3f8f09a11766b7ea5ee78abd813daca0d395691f9ac394bc4f5`
- `monograph/edition-2026-11-15/publication/reproduce.py`: `328ec45337cb7bdec34a39bc1dd8424f93849a116608aa77696a3d69d47c7344`
- `monograph/edition-2026-11-15/publication/test_reproduce.py`: `d1d13a6fdaa52f722a37ebbd08a998fe46237d2f7c0e4fd671fc96d72b3e1e2b`
- `monograph/edition-2026-11-15/publication/test_build_packet.py`: `c67d75a019dc2c978a0d240e166284298225734c553c10b31b27534b804faaa7`
- `monograph/edition-2026-11-15/publication/experiments.json`: `8072ef7bffa7004aadc894f9afb6607558a778292230fbd17a92476b9fa16b0b`
- `monograph/edition-2026-11-15/publication/packet-spec.json`: `675953b9dbbbd0bf97d7d62426b052a7545b5b48586f9f1793c643c901fafa52`
