# Finite Lookup Computation: author-review packet

Read `tutorial.pdf` first. It is a short, self-contained tutorial on finite
lookup representations: construct an occurrence-based list, state conditional
composition guarantees, and distinguish token distributions from complete
observer information. The retained ingredients reduce to established methods;
no new cryptographic primitive or peer-reviewed publication is claimed.

**Local preparation only.** No DOI is assigned and no public release is
authorized by this packet. `RIGHTS.md` preserves existing rights and identifies
the license decision required before release. `DECISION.md` records the
publication recommendation, limitations and bounded next steps. Citation
metadata is in `CITATION.bib`; it explicitly describes an unpublished edition.

## Verify and reproduce

Unzip into a new directory. Python 3.10 or later suffices; no network or Python
package installation is needed for the main checks. From the extracted root:

```bash
python3 reproduce.py --verify-only
python3 reproduce.py
```

The first command verifies SHA-256 hashes. The second verifies them again,
runs the packet checks, both new model suites and the historical witness suite,
then compares five experiment reports with their recorded references. It writes
command stdout/stderr and environment information to `_run/`. This generated
directory is not part of the frozen manifest. The runner fails on a bad hash,
failed command, malformed result or scientific-result mismatch. Integer and
rational counts are exact; floating entropy displays use absolute tolerance
`1e-12`. Only the independent composition report's Python-version field is
excluded from equality comparison; the current environment is recorded.

Expected scientific results:

| Check | Expected result |
| --- | --- |
| Repeated-payload list | `(1,1,2)` round trip; empty list stops; 1,365 words through length five checked |
| Full list observation law | 493 worlds; observation counts `1,6,24,48` at lengths `0,1,2,3` |
| Independent/shared-pad control | TV `0` / `1` under the same two plaintext hypotheses |
| Composition example | 79,004 failures / 2,000,000 representations = `0.039502` |
| Independent allocation/entropy review | 525 rational allocation cases; 714 entropy cases |
| Conditional-observer review | 48 posterior cells with nonuniform prior and side information |
| Decoded-law transfer review | 10,368 finite cases; illustrative raw-law gap `1/6` |
| Historical orbit witness | 322,560 three-bit permutation worlds; 256 four-bit translation worlds |

The full four-bit permutation result is a written symmetry proof. The finite
translation check does not enumerate `16!` permutations. These experiments do
not test native Ribbon artifacts or certify unreviewed historical claims.

## Build the manuscript

With pdfLaTeX, BibTeX and the standard packages named in `main.tex` installed:

```bash
make -C monograph/edition-2026-11-15
```

The rebuilt PDF is `monograph/edition-2026-11-15/build/main.pdf`. PDF metadata
timestamps can differ; scientific output comparison and source hashes do not
require bit-identical PDF builds. The frozen supplied PDF and logs are retained
in the packet. No publisher's PDF or external package is bundled.

## Evidence map

- `monograph/edition-2026-11-15/`: manuscript source and bibliography.
- `monograph/revision-2026-11-15/closures/` and `composition/`: two bounded
  investigations, proofs, counterexamples, configurations, tests and coverage.
- `monograph/revision-2026-11-15/reviews/`: independent mathematical/code
  reviews, independent check programs, reader-review scope and dispositions.
- `monograph/revision-2026-11-15/editorial/`: historical claim inventory,
  primary-source/provenance comparison and publication-policy assessment.
- `successor-claim-ledger.json` and `historical-dispositions.json` in that
  revision directory: current claims/dependencies and historical omissions.
- `research_notes/Confidentiality correctness repair/`: earlier finite
  entropy/observer witnesses and their declared scope.
- `SOURCE-PINS.json`: source commit, original paths and file hashes.
- `MANIFEST.json`: exact packet-file hashes; not a proof or novelty certificate.

Optional Coverage.py commands are recorded in each model README. New model
coverage was 100%; the closure model plus command script reported 99%, with
only a command-entry import branch unexecuted. Coverage measures executed code,
not hypotheses, theorem validity or native backend behavior.

## Attribution and review boundary

Author: Alexander Richard Towell, ORCID `0000-0001-6443-9897`,
`lex@metafunctor.com`. Substantial AI assistance covered research comparisons,
proof attempts, counterexamples, code, prose and independent AI reviews. No
proof-assistant verification or human peer review is claimed. Author review and
a concrete license/release decision remain necessary before dissemination.

The monograph began in June 2026; recorded public predecessors date to 2023 and
2024. The source ledger records these separately from archive dates, including
failed fresh web checks. Earlier individual-paper/software DOIs do not identify
this corrected tutorial. The packet preserves negative findings and does not
alter the canonical-prefix or corrected codec submissions.
