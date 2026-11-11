# Integration validation

The six-page integrated manuscript has passed internal mathematical and
significance review, a clean final build and visual inspection. No experiment
or framework implementation was changed. This record validates a local
author-review candidate; it does not certify novelty, human approval or
external peer review.

## Reviews and dispositions

Both reviewers closed on manuscript SHA-256
`2e33e25d0bd01d69ed5fe1a24bca7a7cd27a0afa2a7cdafd4fb4d0b153822766`
and bibliography SHA-256
`73da578cba883be4640a12015300c86aed7be0061695f8fb3a06aed5bebe8c16`.

The [mathematical review](reviews/math-review.md) found no consequential
defect. Its two minor findings are resolved: the text distinguishes equations
for a homogeneous functional from a homogeneous equation system, and the
Devroye chapter locator now attaches only to the book. The worked-example
display and introductory probability sentence were reformatted without
changing the law.

The [significance review](reviews/significance-review.md) favors one bounded
short-note effort after human approval. All three suggested framing changes
were adopted: a direct contribution statement, positive attribution of the
AABS equivalent avoidance threshold, and separation of mathematical evidence
from internal-review status. Both reviewers reread the final affected
paragraphs; their catalogs retain final hashes and the earlier snapshots.

## Build and PDF inspection

Run from the repository root:

```sh
make -C research/papers/canonical-prefix/revision-2026-10-15-grouped paper
pdftoppm -r 120 -png research/papers/canonical-prefix/revision-2026-10-15-grouped/paper.pdf research/papers/canonical-prefix/revision-2026-10-15-grouped/preview/page
```

The final PDF has six pages, with the title and author metadata correct.
All six rendered pages were inspected: no clipped text, overlap, missing
glyphs or unreadable table; equations, numbering and references are intact.
The initial worked-example inline tuple overflow was removed. The final log
has no overfull boxes or unresolved references/citations. The unmodified
template emits its existing unused-option warning and nonfatal underfull-box
messages; visual inspection found no resulting layout defect. The short last
page is the natural continuation of the twelve-entry bibliography.

The [final build log](validation/build-final.log),
[PDF text](validation/paper-text.txt), [link inventory](validation/pdf-links.txt)
and [visual inspection record](validation/pdf-review.json) are retained.
Previews and extracted template build files are ignored, reproducible scratch.
The earlier paper, template ZIP and bibliography style were not modified.

## Bibliography and source gate

[bibliography-verification.json](bibliography-verification.json) maps all
twelve entries to the primary-text reading records actually used. Biber 2.19
parsed the bibliography to [BibLaTeXML](validation/references.xml), which was
checked using a structured XML parser. Six current-cycle Crossref records
confirm titles, DOI, publication year, author order and supplied volume/issue
fields; article-page notation and preprint versions are documented separately.

The Carlet Crossref refresh returned HTTP 429 and was not retried. The
preserved author book/publication-page record supplies its identity and
preliminary-version qualification; the exact preliminary revision date remains
unspecified. This metadata access gap is not a theorem or novelty inference.
Other inherited source-reading limitations are explicit in the catalog.

The focused [priority gate](priority.md) stopped after three new leads.
It identifies AABS's exact sparse avoidance antecedent and genuine
Rameshwar–Kashyap code-design prior art. The inaccessible Shankar/trellis and
original-chapter gaps remain recorded. No missing hit is novelty evidence.

## Tests, artifact replay and coverage

The full command used the existing native bridge:

```sh
TRAPDOOR_RIBBON_BRIDGE="$PWD/research/experiments/fixed-geometry/build/framework_native/ribbon_bridge" framework/.venv/bin/python -m pytest framework/tests research/experiments -q --tb=short
```

**573 tests passed in 90.70 seconds**, with no skips reported; see
[full output](validation/full-tests.log). The separate reproduction suite
passed **nine tests**, including its complete fixed-domain run; see
[independent output](validation/independent-tests.log). No test or experiment
implementation changed in this manuscript-only integration.

Fresh runs of the primary and independent grouped studies into temporary
directories reproduced both primary JSON files and all seven independent
files byte for byte. The [replay record](validation/replay.json) contains
hashes, sizes and exit codes. These replay the existing configuration, not a
new search. The previous inverse and canonical evidence remains frozen and
is linked from the claim table.

```sh
framework/.venv/bin/python research/experiments/grouped-labels/run_study.py --output-dir /tmp/grouped-primary
python3 research/grouped-labels-2026-10-15/reviews/reproduction/reproduce.py --output /tmp/grouped-independent
```

For the independent tests, run `python3 -m unittest -v test_reproduce.py`
from `research/grouped-labels-2026-10-15/reviews/reproduction/`.

Existing coverage was inspected and preserved, not regenerated for a text
change. The inverse study covers 318/321 statements and 134/138 branches
(98.47% combined); its misses are defensive validation/load/entry paths.
The grouped study covers 526/536 statements and 132/138 branches
(97.63% combined), with loader/cache and mismatch-guard gaps. The independent
checker covers 214/220 statements and 76/82 branches (96.03% combined), with
discrepancy and impossible-support acceptance paths missing. These are scoped
reports, not whole-framework coverage or a claim of complete test coverage.

## Preservation and completion

The [final audit](validation/checks.json) verifies all 329 entries in the
three earlier manifests, the original checkout status and AGENTS.md hash,
source/review/replay digests, claim references and document links. The new
[manifest](manifest.json) records this dossier and paper package, excluding
itself and ignored scratch. All differences from `08e6a7b` are additions in
the two authorized directories.

The finite integration task is complete. Original sources, archived material,
previous manuscripts and previous research checkpoints remain unchanged.
The new claim/prospectus records are append-only amendments. The next-goal
proposal is not activated; no submission, publication, push, external contact
or spending occurred.
