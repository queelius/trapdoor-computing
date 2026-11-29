# Dependent manuscript amendments: 15 November 2026

This bounded working-draft correction pass implements Task 3 of the confidentiality repair plan. It makes withdrawals visible to standalone PDF readers; it is not a complete rewrite, release or theorem certification. No publication, push, submission or new research was performed.

## What changed

- Cipher Maps: corrected the entropy ratio to populated support N>1, stated singleton undefinedness, supplied the coupling proof of the support-relative entropy bound and the upper-distance monotonicity qualifier. Replaced the unsupported operational inference/table, qualified totality, and withdrew the rekeying-chain security claim. The opening notice governs remaining unrevised claims.
- Entropy Ratio: made the entropy identity and proof use the same image-uniform reference; stated N>1 and singleton handling. Removed the adjacent semantic interpretation of e=0/e=1. Independent review identified that K(x)=1 does not imply injectivity; part (2) and its proof now explicitly assume injectivity. Central universal semantic recovery statements are marked withdrawn, including the unsupported partition-learning step and untruncated universal minimax bound.
- Algebraic types, closures, rekeying, security-model, program-construction, adaptive-trapdoor and paradigm: added prominent first-page notices specifying withdrawals and the complete-observation qualifier. Central affected theorem statements are marked in place where applicable. Combinatorial reachability and visible-selector arguments are separated from unsupported secrecy consequences. The closures notice supplies the repeated-payload XOR cancellation witness.
- Each of the nine amended drafts has a dated CORRECTIONS file with scope, limitations and resumption instructions. Clean local guidance/state files receive append-only pointers. Preexisting dirty closures/program state and program guidance were not edited.
- Codec: only a historical-draft notice was added, linking the corrected successor snapshot maintained by the root agent. No historical codec TeX, synced artifact, venue package, archive, or canonical-prefix file was edited.

The preexisting untracked rekeying source was preserved byte-for-byte before editing at `papers/cipher-rekeying/baseline-2026-11-15/main.tex`, SHA-256 `b200ae4d7292308fbb116e59315ccaeb6d4266d18cffe9ca6536d5b39109b54d`. It is a baseline, not a corrected release. No existing deleted build artifacts were restored.

## Validation

Each manuscript was copied into a separate temporary directory under `/tmp/confidentiality-papers-20261115-_tzhl7zw`. Build commands were `pdflatex -interaction=nonstopmode -halt-on-error <stem>.tex`, `bibtex <stem>`, and two further pdflatex passes. Cipher Maps uses stem `cipher_maps`; all others use `main`. Additional passes followed the final core/maxconf edits; the maxconf changed-label warning cleared. The source files in each final temporary build were byte-compared to the working sources. Exact source/PDF hashes, command exits and final warnings are in [the build result record](paper-amendments-build-results-2026-11-15.json).

All nine PDFs were produced. Eight complete bibliography chains succeeded. Adaptive Trapdoor is a scaffold with no citation commands: BibTeX returns 2 and natbib reports an empty bibliography; its pdflatex passes succeed. This preexisting citation-free condition is recorded, not represented as a clean full build. No final undefined-reference/citation warnings remain in the other eight builds.

All nine rendered opening pages were visually inspected: dated notices, complete-observation inequality and withdrawal scope are readable and fit on the first page. Cipher Maps pages 11-12 (support definition, entropy proof and operational table) and Entropy Ratio page 8 (support identity/proof) were also inspected. The last review edit adds an explicit injectivity premise; its final LaTeX build succeeds. Existing body layout warnings remain as below; the new notices do not certify the rest of each PDF's layout.

| Draft | Pages | Final warnings / status |
|---|---:|---|
| cipher-maps | 39 | Overfull \hbox (0.59758pt too wide) in paragraph at lines 1082--1095; Overfull \hbox (4.3997pt too wide) in paragraph at lines 1746--1753; Overfull \hbox (7.84608pt too wide) in paragraph at lines 2311--2320; Overfull \hbox (1.27037pt too wide) in paragraph at lines 2733--2738 |
| maximizing-confidentiality | 33 | Overfull \hbox (9.0597pt too wide) in paragraph at lines 341--367; Overfull \hbox (30.39595pt too wide) in paragraph at lines 431--444; Overfull \hbox (25.93596pt too wide) in paragraph at lines 745--759; Overfull \hbox (11.80977pt too wide) in paragraph at lines 808--816; Overfull \hbox (31.63464pt too wide) in paragraph at lines 1686--1691; Underfull \hbox (badness 1715) in paragraph at lines 1694--1717; Underfull \hbox (badness 10000) in paragraph at lines 1694--1717; Underfull \hbox (badness 10000) in paragraph at lines 1694--1717; Underfull \hbox (badness 1527) in paragraph at lines 1694--1717 |
| algebraic-cipher-types | 22 | Overfull \hbox (2.74057pt too wide) in paragraph at lines 501--501 |
| cipher-closures | 15 | No LaTeX warnings or over/underfull boxes. |
| cipher-rekeying | 14 | Overfull \hbox (1.92377pt too wide) in paragraph at lines 487--491; Overfull \hbox (17.32202pt too wide) in paragraph at lines 713--724; Overfull \hbox (44.36324pt too wide) in paragraph at lines 713--724; Overfull \hbox (6.37991pt too wide) in paragraph at lines 838--838; Overfull \hbox (1.88411pt too wide) in paragraph at lines 838--838; Overfull \hbox (15.78606pt too wide) in paragraph at lines 986--997 |
| cipher-security-model | 8 | No LaTeX warnings or over/underfull boxes. |
| cipher-program-construction | 9 | No LaTeX warnings or over/underfull boxes. |
| adaptive-trapdoor | 2 | Overfull \hbox (6.378pt too wide) in paragraph at lines 45--46; Package natbib Warning: Empty `thebibliography' environment on input line 8. |
| trapdoor-paradigm | 5 | Underfull \hbox (badness 3758) in paragraph at lines 156--156; Underfull \hbox (badness 10000) in paragraph at lines 157--157 |

No implementation code changed, so no new unit/integration tests or numerical coverage claims are made here. The shared dossier's finite-witness tests are owned and rerun by the root correction task; their evidence is separate from these manuscript compilation checks. LaTeX success does not verify a theorem. The final owned-file `git diff --check` passes.

## Remaining work

The opening notices explicitly override unrevised abstract/body/conclusion assertions in the withdrawn categories. A release still needs claim-by-claim rewriting, a valid observer analysis, construction-specific assumptions, attribution review and human author review. The codec successor remains governed by its own packet and limitations. The append-only local amendments supersede earlier readiness claims but preserve the historical review record.

## Owned files

The structured staging inventory is [paper-amendments-owned-2026-11-15.json](paper-amendments-owned-2026-11-15.json). Only these files belong to this worker's changes; unrelated dirty state, removed historical files and existing untracked material are excluded.

- `papers/adaptive-trapdoor/.papermill/state.md`
- `papers/adaptive-trapdoor/CLAUDE.md`
- `papers/adaptive-trapdoor/CORRECTIONS-2026-11-15.md`
- `papers/adaptive-trapdoor/paper/main.tex`
- `papers/algebraic-cipher-types/.papermill/state.md`
- `papers/algebraic-cipher-types/CLAUDE.md`
- `papers/algebraic-cipher-types/CORRECTIONS-2026-11-15.md`
- `papers/algebraic-cipher-types/paper/main.tex`
- `papers/cipher-closures/CORRECTIONS-2026-11-15.md`
- `papers/cipher-closures/paper/main.tex`
- `papers/cipher-maps/.papermill/state.md`
- `papers/cipher-maps/CLAUDE.md`
- `papers/cipher-maps/CORRECTIONS-2026-11-15.md`
- `papers/cipher-maps/paper/cipher_maps.tex`
- `papers/cipher-program-construction/CORRECTIONS-2026-11-15.md`
- `papers/cipher-program-construction/paper/main.tex`
- `papers/cipher-rekeying/.papermill/state.md`
- `papers/cipher-rekeying/CORRECTIONS-2026-11-15.md`
- `papers/cipher-rekeying/baseline-2026-11-15/README.md`
- `papers/cipher-rekeying/baseline-2026-11-15/main.tex`
- `papers/cipher-rekeying/paper/main.tex`
- `papers/cipher-security-model/CORRECTIONS-2026-11-15.md`
- `papers/cipher-security-model/paper/main.tex`
- `papers/codec-controlled-retrieval/CORRECTIONS-2026-11-15.md`
- `papers/maximizing-confidentiality/.papermill/state.md`
- `papers/maximizing-confidentiality/CLAUDE.md`
- `papers/maximizing-confidentiality/CORRECTIONS-2026-11-15.md`
- `papers/maximizing-confidentiality/main.tex`
- `papers/trapdoor-paradigm/CORRECTIONS-2026-11-15.md`
- `papers/trapdoor-paradigm/paper/main.tex`
- `research_notes/Confidentiality correctness repair/paper-amendments-2026-11-15.md`
- `research_notes/Confidentiality correctness repair/paper-amendments-build-results-2026-11-15.json`
- `research_notes/Confidentiality correctness repair/paper-amendments-owned-2026-11-15.json`
