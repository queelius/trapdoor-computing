# Repository Guidelines

## Project Structure & Module Organization

This repository develops trapdoor-computing research papers and a monograph.

- `foundations/`: historical source material; `formalism/`: canonical definitions, notation, and consistency records.
- `papers/<topic>/`: manuscripts, bibliographies, figures, and paper-specific guidance; most builds live in `paper/`.
- `monograph/book/`: LaTeX chapters, shared macros, and bibliography.
- `papers/codec-controlled-retrieval/artifact/`: pinned C++ headers, Catch2 tests, and Python verification scripts. Experiment results live in the paper's `source/results/`.
- `src/cipher-maps/`: separately managed Python library checkout. `.archive/` preserves superseded work; do not edit archived sources.

## Build, Test, and Development Commands

Run from the repository root unless specified. Paper builds require LaTeX and BibTeX; the monograph uses Biber.

- `make -C papers/cipher-maps`: build and copy the paper PDF.
- `make -C papers/maximizing-confidentiality`: build this manuscript, whose Makefile lives at the paper root.
- `make -C monograph/book`: compile the monograph and bibliography.

Build and run the reproducibility bundle with CMake 3.20+, a C++23 compiler, and network access to fetch Catch2:

```bash
cd papers/codec-controlled-retrieval/artifact
cmake -S . -B build
cmake --build build -j
ctest --test-dir build --output-on-failure
python3 python/verification/item2.py
```

The Python command reproduces the documented randomized-encoding counterexample.

## Coding Style & Naming Conventions

Follow adjacent files: four-space indentation for C++/Python and tabs for Makefile recipes. No repository-wide formatter or linter is configured. Prefer plain English and reuse canonical notation. Put monograph macros in `monograph/book/notation.sty`; use descriptive labels such as `thm:chapter-topic` and `\cref{...}` references.

## Testing Guidelines

Catch2 v3 gates in `artifact/tests/v3/test_*.cpp` cover primitives and retrieval behavior. Run all gates and relevant independent Python checks after algorithm changes. Add regression cases for new behavior; consult `CLAIMS.md` and `FINDINGS.md` for claim coverage and known limits. No numerical coverage threshold is configured. Rebuild changed manuscripts and inspect citations, references, and PDF layout.

## Commit & Pull Request Guidelines

History uses scoped summaries such as `monograph: ...`, `papers: ...`, and `chore(codec): ...`. Keep commits focused. PRs should explain the affected claims or behavior, link relevant issues, and report validation commands and results; include PDF excerpts for layout changes.

## Research Integrity & Provenance

Read root and local `CLAUDE.md` guidance. Shared definitions defer to `formalism/cipher-map-formalism.md`; record drift in `formalism/cross-paper-consistency.md`. Preserve the framework's privacy model. Update synced artifact sources upstream and regenerate with `scripts/sync-from-maph.sh <commit>` from the codec paper directory; retain provenance.
