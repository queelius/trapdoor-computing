# CLAUDE.md (monograph: book/)

Guidance for Claude Code and the bookwright drafting agents (section-writer,
notebook-author, math-auditor, cross-ref-auditor, spec/quality auditors)
working in this monograph. Read this before drafting any chapter.

## What this is

"Trapdoor Computing: Computing on Opaque Encodings" - a research monograph
that consolidates the trapdoor-computing paper family into one coherent
treatment and closes with an open-problems frontier. Audience: researchers
and graduate students in security, cryptography, and information theory.

The parent repository is `trapdoor-computing/`; its root `CLAUDE.md` holds
the conceptual framework, key concepts, and provenance rules. The canonical
source of truth for shared definitions is `../../formalism/cipher-map-formalism.md`
(the reconciled spine). When this book and the spine disagree on a shared
definition, the spine wins.

## Build

```bash
cd book && make        # pdflatex x1 + biber + pdflatex x2
make clean             # remove aux files
make cleanall          # also remove the PDF
```

`make` must exit clean before any chapter is considered done. The source contains fourteen chapters, six parts and three appendices.
Build corrected sources in a temporary copy when preserving historical
tracked PDF/build products. A successful build is not mathematical release
approval. Read `frontmatter/correction.tex` and the shared dossier
`../../research_notes/Confidentiality correctness repair/README.md` first.

## Provenance constraint (CRITICAL - do not drift)

Privacy in this framework comes from one-way hashing and uniform
representation, NOT from hiding access patterns. Prior sessions drifted the
formalism toward ORAM-style access-pattern indistinguishability, which is
the WRONG model.

- Do NOT import ORAM, differential-privacy, simulation-based, or game-based
  crypto definitions. If you find yourself writing `\Adv`, `\Simulator`,
  `\Trace`, or `\PPT`, stop: that is the wrong formalism.
- Confidentiality is measurable (quantitative information flow), not
  negligible (cryptographic reductions).
- Two confidentiality scales, do not conflate them: the MARGINAL scale
  (token flatness on a specified support, not semantic secrecy) and the
  COMPOSITIONAL/ACTIVE scale (orbit closure, coincidence oracle, joint
  recovery). Spine section 4A is the authority.
- Mathematical landmines that must not revert: Fannes (linear in delta),
  not Pinsker (quadratic); homophonic K(x) proportional to D(x), not
  1/D(x); entropy normalization requires support size N >= 2 (undefined
  for N = 1). No orbit-size bound on full labeled transcripts is established.
  Ordinary histogram estimation does not establish latent partition recovery.

## Part map and fold sources

| Part | Title | Folds from |
|---|---|---|
| I  | The Paradigm | `foundations/`, spine sec 1-3 |
| II | The Cipher Map Abstraction | `papers/cipher-maps`, spine sec 2-4 |
| III| Algebra and Types | `papers/algebraic-cipher-types`, `foundations/trapdoor-boolean-algebra.md` |
| IV | Confidentiality | `papers/maximizing-confidentiality` (draft/preprint; no established CSF publication), spine sec 4A |
| V  | Constructions | `papers/codec-controlled-retrieval`, `cipher-rekeying`, `cipher-closures`, `cipher-program-construction`, `src/cipher-maps` |
| VI | Frontiers | `.papermill/prior-art/2026-06-09-ecosystem-survey.md` |

Part IV note: Entropy Ratio has an archived preprint and preparation history;
CSF submission or publication is not established by the checked records.
Do not treat its latent-partition learning claim as proved. Native Ribbon
uniform-span behavior and arbitrary-query hiding were withdrawn; use the
fixed-build pushforward law in Chapter 12 and preserve the June draft as
history. The current correction is bounded, not an audit of all proofs.

## Notation

Project macros live in `book/notation.sty` (mirrors spine section 8):
`\fhat \ghat \enc \dec \B \TV \cipher{X} \orbitF \eratio`. Add new symbols
there, never inline in a chapter, so all agents render them identically.

## Label conventions

Form: `<type>:<chapter-slug>-<name>` to avoid cross-chapter collisions.
Types: `thm prop lem cor def rem ex eq fig tab ch sec part app`. Examples:
`\label{thm:compositional-rate}`, `\label{ch:abstraction}`,
`\label{part:confidentiality}`. Reference with `\cref{...}` / `\Cref{...}`.

## Notebooks

Stack: Python + uv (`notebook_stack: python-uv`). Notebooks live in
`../notebooks/`, paired one-per-chapter where a chapter has numerical
content, named `chNN-<topic>.ipynb`. A cipher-maps Python library already
exists at `../../src/cipher-maps/` (package `trapdoor_maps`); reuse it for
worked examples rather than reimplementing constructions. Numerical-sanity
targets for each notebook are set in the chapter plan under
`docs/superpowers/plans/`.

## Banned phrases (soul-voice hook)

The soul plugin's hook scans every `.tex`, `.sty`, and `.md` write in this
project and BLOCKS the write if it finds a banned phrase. Known triggers:

- The em-dash character (Unicode U+2014). In LaTeX use `---` (it compiles
  to an em-dash and is allowed); in prose and Markdown use commas, colons,
  or parentheses. The literal U+2014 character is blocked even though
  `---` is fine.
- A set of banned buzzwords from the soul conventions. One that has already
  bitten this project: the verb meaning "to use a thing to maximum
  advantage" (begins with "lev"). Prefer plain words: use, exploit, build on.

For the full list see the soul plugin's SKILL.md. When a write is blocked
the hook reports which phrase tripped it; just rephrase and rewrite.

## Workflow

The book was scaffolded on 2026-06-10 and populated in June. Current work is
correctness repair and release preparation, not initial chapter drafting.
Read the dated frontmatter correction and preserve prior evidence. Remaining
release blockers are tracked in the shared correction dossier and
`../../research_notes/Confidentiality correctness repair/monograph-change-report.md`.
