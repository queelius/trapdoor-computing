# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Scope of this file

Single-paper directory inside the `trapdoor-computing` monorepo. Paradigm-level guidance (cipher maps, four properties, the not-ORAM/FHE rule, the two-scale confidentiality framing, the formalism source-of-truth) lives in `../../CLAUDE.md` and is auto-loaded; do not restate it. This file covers what is specific to this paper.

## What this paper is

**Realizing Cipher Programs**: how to turn an ordinary program into a composition of cipher maps the untrusted machine can run, and what that realization leaks. The subject is *whole-program realization*: cut points, upward propagation of ciphering, control-flow obliviousness, and automatic rewriting.

**Spun out of `../algebraic-cipher-types` on 2026-06-03.** Section 3 is the migrated former §6 of that paper. The split was deliberate: algebraic-cipher-types is about cipher *types* and their leakage (it constructs cipher maps only to analyze trade-offs and never evaluates whole-program realization), so the realization material was a distraction there and is the natural subject here.

**Scope boundaries:**
- Single-cipher-map *construction* (PHF/batch, space, the four properties) belongs to the foundation paper `towell2026cipher` (its §6). Cite it; do not re-derive.
- The cipher-*type* algebra, sum-type impossibility, orbit-closure bound, and typed chains belong to `towell2026algebraic`. Cite them; do not re-derive.
- This paper owns: the propagation law, the no-oblivious-short-circuit result and control-flow regimes, the cost model, the decision space, and the tracing rewriter.

## Build

```bash
cd paper && make           # pdflatex + bibtex + pdflatex x2
```
Sanity-check (this paper's closest thing to a test): `grep -iE "warning|undefined|multiply" paper/main.log | grep -v "^Package:"` (clean build emits nothing). Builds at 8 pages. There are no unit tests here; the §4 Python/rewriter claims are exercised in `../../src/cipher-maps/`, not in this directory.

Build artifacts (`main.pdf`, `main.bbl`, `main.aux`, ...) are committed next to the source, per the monorepo convention; rebuild and re-commit them when `main.tex` changes, or `make clean` to drop them.

## Status (important)

This is a **scaffold**, not a finished draft. `stage: scaffold` in `.papermill/state.md`. §1/§2/§4/§5 are freshly written but thin; §3 is migrated and in places still reads as "a section in another paper" (it was). It has no dedicated subtree remote (it is committed only inside the monorepo, unlike its sibling papers), no `mf` paper_db entry, and is in no series. Before investing in a full draft, decide whether it is a real submission target (see `.papermill/state.md` Next Actions).

## Conventions

- Shared macros match the rest of the family: `\fhat`, `\enc`, `\dec`, `\cipher{X}`, `\cipherS{X}{s}`, `\orbitF`, `\B`.
- Bib keys (`paper/references.bib`): `towell2026cipher` (foundation), `towell2026algebraic` (parent), `fredman1984storing` (the PHF backing). Cite with plain `\cite{}`; the `[cite:...]` shorthand elsewhere in this file just names a key. The two `towell2026*` entries are placeholder `@misc` "manuscript in preparation": swap in a real venue or eprint id once the companions are published.
- Parent results are not local labels. Reference them as descriptive prose plus `\cite{towell2026algebraic}`, never `\Cref` (`thm:sum-impossibility`, `prop:product-tradeoff`, `prop:typed-orbit` and friends live in the parent, not here). The mechanical `\Cref`-to-prose conversion that produced §3 left a few "X of the X" doublings (e.g. `main.tex:200` "trade-offs of the product and sum trade-offs", `main.tex:229` "the product-type trade-off of the product trade-off"); the drafting pass that reconciles §3's voice should smooth these. Note `main.tex` is hard-wrapped, so a line-based grep misses the wrapped ones: read §3 rather than trust one.
- Stable labels (keep the names; `\Cref` and prose depend on them), by section: §3 core `sec:realizing`; 3.1 `sec:cipher-programs`, `def:cipher-node`, `rem:cipher-propagation`, `rem:shared-vars`, `fig:cipher-tree`; 3.2 `sec:branching`, `prop:no-short-circuit`, `rem:mux-cost`; 3.3 `sec:tm-vs-tree`, `def:cut-point`, `ex:regex-cut-points`; §4 `sec:auto`; §5 `sec:open`.
- Unicode em-dash is blocked by a global session hook on file writes; use colons/commas/parentheses, or LaTeX `---` inside `main.tex`.

## Companion repositories

- **`../algebraic-cipher-types/`**: parent. Owns the type algebra, sum impossibility (`thm:sum-impossibility`), orbit bound, typed chains. §3 here cites it as `\cite{towell2026algebraic}`.
- **`../cipher-maps/paper/`**: foundation. Cipher map four properties + batch/PHF construction. `\cite{towell2026cipher}`.
- **`../../src/cipher-maps/`**: Python reference implementation; the `@cipher_node` tracing rewriter described in §4 should be reconciled against it (and a commit/tag cited) before the rewriter claims are finalized.
