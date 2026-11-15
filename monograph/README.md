# Trapdoor Computing: Computing on Opaque Encodings

A research monograph consolidating the trapdoor-computing paper family into
a draft treatment, closing with open problems. **Under substantive correctness
repair; not release-ready.** See `book/frontmatter/correction.tex` (2026-11-11)
and `../research_notes/Confidentiality correctness repair/README.md`. Scaffolded
by `/bookwright:init` on 2026-06-10.

The clean successor is now being developed separately in
[`edition-2026-11-15/`](edition-2026-11-15/): *Finite Lookup Computation:
Correctness, Representation Laws, and Observable Information*. It has a complete
worked construction and scoped replacement arguments. Its independent
mathematical and fresh-reader reviews are recorded in
[`revision-2026-11-15/`](revision-2026-11-15/). The clean manuscript is ready for
author review; the local archival packet, validation and release recommendation
are indexed there. No publication or author approval is implied.
The fourteen-chapter sources below remain preserved as the longer
research draft, not the candidate release manuscript.

## Layout

```
monograph/
  book/
    book.tex            master file (frontmatter, six parts, backmatter)
    preamble.tex        packages + theorem environments
    notation.sty        canonical cipher-map macros (mirrors the spine)
    references.bib      bibliography (per-paper .bib folded in during design)
    Makefile            cd book && make  (pdflatex + biber + pdflatex x2)
    CLAUDE.md           agent guidance: build, provenance, labels, banned phrases
    frontmatter/        title page, dated correction, preface
    parts/              part1..part6 (part dividers + chapter includes)
    chapters/           fourteen populated chapter sources
    appendices/         three appendices, including proof-status pointers
  notebooks/            Python + uv Jupyter notebooks, one per numeric chapter
  papers/               empty; source papers git-subtree-added here if desired
  docs/superpowers/
    bookwright.config.yaml   project config (stack, part/fold map, landmines)
    specs/  plans/           chapter plans land here during /bookwright:design
```

## Build

```bash
cd book && make
```

The populated manuscript uses pdflatex and Biber. Preserve historical tracked
PDF/build products by building corrections in a temporary copy. Compilation
does not establish mathematical correctness or release readiness.

## Six-part structure

1. The Paradigm
2. The Cipher Map Abstraction
3. Algebra and Types
4. Confidentiality
5. Constructions
6. Frontiers

See `book/CLAUDE.md` for the fold map (which paper feeds which part) and the
provenance constraints, and `docs/superpowers/bookwright.config.yaml` for
the machine-readable project config.

## Remaining work

Complete the observer/dependency audit, integrated reproduction packet,
citation/version verification and corrected-edition layout review before
publication. The bounded correction pass withdraws unsupported claims; it
does not supply a new privacy theory or certify every book proof.

Entropy Ratio is an archived preprint with preparation history, not an
established CSF publication or submission. Part IV now distinguishes
marginal token entropy from semantic secrecy and known-cell estimation from
unproved latent-partition recovery. Chapter 12 withdraws the native Ribbon
uniform-span and arbitrary-query hiding inference.
