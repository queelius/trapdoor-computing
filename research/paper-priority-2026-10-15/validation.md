# Validation and preservation evidence

15 October 2026. This pass changes manuscript exposition, a proof simplification,
and research records. No implementation or experimental configuration changes.
The [machine-readable checks](validation/checks.json) and
[new-file manifest](manifest.json) record final integration results.

## Tests and coverage

The full unit/integration suite was rerun from the worktree root:

```sh
TRAPDOOR_RIBBON_BRIDGE="$PWD/research/experiments/fixed-geometry/build/framework_native/ribbon_bridge" \
  framework/.venv/bin/python -m pytest framework/tests research/experiments -q --tb=short
```

Result: **514 passed in 75.70 seconds**, exit status zero.
The complete captured output is [full-tests.log](validation/full-tests.log).
No additional test domain or fixture family was introduced. The changed
triangular-completion presentation, DDG contraction and direct canonical-rank
proof received [independent mathematical review](reviews/significance-review.md).
The reviewer independently checked the contraction and proposed the
canonical-rank simplification, which the parent checked before incorporating.
This disclosed contribution is not counted as an independent second discovery.

The existing [coverage report](../experiments/inverse-prefix/coverage.json) was
inspected and its first-cycle hash preserved. It records 318/321 statements,
134/138 branches and 98.4749455% combined coverage. It was **not remeasured**
for this text-only change. The three missing statements and four branch exits
remain the previously documented coverage gaps; no new implementation is
claimed covered by that report.

## Paper build and visual inspection

```sh
make -C research/papers/canonical-prefix/revision-2026-10-15-priority paper
pdftoppm -scale-to 1600 -png \
  research/papers/canonical-prefix/revision-2026-10-15-priority/paper.pdf \
  research/papers/canonical-prefix/revision-2026-10-15-priority/preview/page
pdfinfo -url research/papers/canonical-prefix/revision-2026-10-15-priority/paper.pdf
```

The [final build log](validation/paper-build.log) ends successfully. The six-page
PDF has no undefined references/citations or overfull boxes. The inherited
class still reports unused global options; this does not affect the rendered
note. Every final page was visually inspected for clipped equations, tables,
citation text, headings and page furniture. The claim table was moved so it
does not interrupt the bibliography. The original-author pinned-source link
and the Devroye chapter link are present in actual page-six annotations;
see [pdf-links.txt](validation/pdf-links.txt).

The separate new revision preserves the previous PDF/source/bibliography and
template package. Its Makefile and bibliography style are unchanged copies;
the pinned template is reused. The mathematical review records exact final
manuscript and bibliography hashes, checked again during integration.

## Source and record checks

The three source catalogs contain 13 records, including inherited readings and
explicitly unread targets. Downloads and reading depth are not counted as new
theorems or evidence of novelty. Saved and inherited source hashes are checked
against their catalog entries. All new JSON records parse; each amended claim's
source ID and evidence path resolves. Local Markdown links are parsed with
`markdown-it-py`, rather than regex extraction. Six file hashes recorded by the
independent significance review agree with the reviewed files.

The [integration review](reviews/integration-review.md) checks consistency of
the decision, ledger amendments, prospectus, manuscript guide and inactive next
proposal. It does not claim to have independently run the parent's hash, test
or PDF checks.

The unrestricted staged whitespace check reports trailing spaces and an extra
EOF newline in the byte-preserved author/publisher HTML snapshots. Those source
bytes are intentionally unchanged. The staged whitespace check passes when
only cached `sources/sampling/*.html` files are excluded; authored records,
the manuscript and all other staged files remain checked.

## Preservation and reproducibility

All **181 files** in the first-cycle manifest still match their recorded hashes;
the manifest itself is unchanged. No preexisting tracked file in the worktree
was modified. The original checkout's full Git status matches the starting
snapshot, its AGENTS.md hash is unchanged, and the worktree's existing absence
of AGENTS.md is preserved. Status comparison alone is not a content hash of
the original checkout's preexisting dirty files; no write to that checkout was
performed in this task.

To recheck either manifest from the repository root (change `manifest_path`
to `research/exploration/manifest.json` for the previous cycle):

```python
import hashlib, json
from pathlib import Path
manifest_path = Path("research/paper-priority-2026-10-15/manifest.json")
for item in json.loads(manifest_path.read_text())["files"]:
    path = Path(item["path"])
    assert hashlib.sha256(path.read_bytes()).hexdigest() == item["sha256"], path
```

The frozen study can still be reproduced using the commands in its
[README](../experiments/inverse-prefix/README.md). This pass did not rerun the
standalone full study or expand its finite search; the relevant suite was run
and the new arguments were checked analytically. No native speedup, new
sampling efficiency, original Knuth–Yao proof coverage, or broad historical
priority clearance is inferred.
