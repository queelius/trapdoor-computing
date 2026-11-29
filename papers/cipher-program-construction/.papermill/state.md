---
title: "Realizing Cipher Programs: Cut-Point Decomposition and Control-Flow Obliviousness"
stage: scaffold
format: latex
authors:
  - name: "Alexander Towell"
    email: "lex@metafunctor.com"
    orcid: "0000-0001-6443-9897"
    affiliation: "Southern Illinois University Edwardsville"

metrics:
  pages: 8
  sections: 5
  figures: 1
  citations: 3
  last_built: 2026-06-03

origin: >
  Spun out of papers/algebraic-cipher-types on 2026-06-03. The
  expression-tree -> cipher-program realization material (former §6 of
  that paper) was a distraction there: that paper is about cipher TYPES
  and their leakage, constructs cipher maps only to analyze trade-offs,
  and never evaluates whole-program realization. The realization story
  (propagation, cut points, branching/control-flow obliviousness,
  automatic rewriting) is the subject here. Seed of the migrated §6 is at
  /tmp/sec6_migration.tex (adapted at /tmp/sec6_adapted.tex) at spin-out
  time; the adapted version is embedded as §3 of this paper.

thesis:
  claim: >
    Realizing a program as a composition of cipher maps is governed by a
    realization calculus of what is forced (ciphering is upward-closed, so
    one cut can cipher a whole single-rooted program), what is chosen
    (cut placement: a cost-scored trade-off of space, build time, and
    leakage), and what is impossible (no oblivious short-circuit; unbounded
    data-dependent control leaks its trajectory).
  novelty: >
    The whole-program realization layer that the cipher-map and cipher-type
    papers leave open: the upward-closure propagation law for cut placement,
    a no-oblivious-short-circuit result (the operational form of the
    sum-type impossibility) with the trichotomy bounded / total-but-partial
    / unbounded and the boundary "oblivious iff fixed data-independent
    computation graph", a cost model (oblivious mux O(|R|^2) versus fused
    map O(|X|)) over a per-node and per-argument decision space, and a
    tracing rewriter that realizes it for the tractable fragment.
  refined: true

prior_art:
  last_survey: 2026-06-04
  key_references:
    - "towell2026algebraic: algebraic cipher types (algebra, sum impossibility, orbit, typed chains). Parent paper."
    - "towell2026cipher: cipher maps foundation (four properties, batch/PHF construction Sec 6)."
    - "yao1986how [foundational]: garbled circuits; the evaluate-both-branches-over-a-fixed-circuit paradigm. The no-oblivious-short-circuit result is its restatement in the trapdoor model."
    - "goldreich1996software [foundational]: oblivious RAM; the obliviousness model + log lower bound, and the canonical reference for the unbounded-control regime (short of full ORAM)."
    - "curtmola2006searchable [foundational]: searchable symmetric encryption; the trapdoor / leakage-based-security lineage the cipher-map model extends."
    - "chow2002whitebox [foundational]: white-box AES as a network of lookup tables + random encodings. Closest CONSTRUCTION ancestor (belongs primarily in towell2026cipher); cipher maps differ by hiding arbitrary latent functions, a trusted decoder, and a quantified leakage theory."
    - "billet2004cryptanalysis [foundational]: the BGE attack breaking Chow's white-box AES; evidence that white-box is construct-then-break, unlike the cipher-map quantified-leakage line."
    - "delerablee2013whitebox [foundational]: white-box security notions (one-wayness, incompressibility, traceability) -- key-centric goals, not data-flow confidentiality of a computation."
    - "zdancewic2002secure [competing]: secure program partitioning; automatic annotation-driven partitioning across trust domains. Closest competitor to cut-point placement / the Sec 4 rewriter (partitions by host trust, not orbit-closure leakage)."
    - "chong2007swift [competing]: Swift; automatic partitioning of web apps by information-flow labels. Same family as zdancewic2002secure."
    - "liu2015oblivm [competing]: ObliVM; compiles programs to oblivious representations. Direct analog of the Sec 4 rewriter; garbled/secret-shared model, not trapdoor."
    - "buscher2018hycc [competing]: HyCC; ANSI C to hybrid MPC circuits. Second MPC-compiler representative."
    - "kolesnikov2008practical [competing]: practical universal circuits / PFE; hides the function via a universal circuit + SFE (vs cipher maps' opaque tables + trusted decoder)."
    - "boyle2015function [competing]: function secret sharing; function hiding via additive shares across non-colluding parties (no trusted decoder, multi-party)."
    - "almeida2016verifying [complementary]: verifying constant-time implementations; the implementation-level form of 'oblivious iff fixed data-independent graph' and the natural tool for the Sec 5 'verified obliviousness' open problem."
  gaps: >
    The structural laws are not novel as laws: upward-closure, evaluate-both-branches,
    the fixed-data-independent-graph boundary, and the ORAM limit are shared across
    garbled circuits (yao1986how), MPC compilers (liu2015oblivm, buscher2018hycc),
    data-oblivious algorithms, and constant-time (almeida2016verifying). The contribution
    is their systematic statement in the trapdoor / cipher-map model. Must be distinguished
    from: white-box crypto (chow2002whitebox; construction ancestor, but no trusted decoder,
    a fixed key not an arbitrary function, and construct-then-break rather than quantified
    leakage -- billet2004cryptanalysis, delerablee2013whitebox); secure program partitioning
    (zdancewic2002secure, chong2007swift) and MPC compilers, which do whole-program
    realization but partition by host-trust / garbling, not orbit-closure leakage; ORAM
    (goldreich1996software; no access-pattern hiding here, privacy is one-way hash + uniform
    representation); and PFE / FSS (kolesnikov2008practical, boyle2015function; function
    hiding via universal circuits or multi-party shares, not a single untrusted evaluator +
    trusted decoder). Whole-program realization scored by orbit-closure leakage in the
    trapdoor model appears unoccupied.

experiments: []

venue:
  target: null
  candidates:
    - "PLAS / PL+security venue (compilation + obliviousness framing)"
    - "IACR ePrint / arXiv (technical report)"

review_history: []

related_papers:
  - path: ~/github/trapdoor-computing/papers/algebraic-cipher-types
    rel: extends
    label: "Source of §3; owns the cipher-type algebra, sum impossibility, orbit bound, typed chains."
  - path: ~/github/trapdoor-computing/papers/cipher-maps
    rel: extends
    label: "Cipher map four properties + batch/PHF construction (Sec 6)."
  - path: ~/github/trapdoor-computing/src/cipher-maps
    rel: implemented-by
    label: "Python reference: @cipher_node tracing rewriter for the straight-line/bounded fragment."
---

## Notes

Scaffold created 2026-06-03 by spinning the whole-program-realization
material out of algebraic-cipher-types. Builds clean at 8 pages.

Structure:
1. Introduction (difficulties-first: the five obstacles the paper is organized around)
2. Background (cipher maps + the algebra/orbit, both cited from the two parent papers)
3. Programs as Cipher-Map Compositions (MIGRATED from algebraic-cipher-types §6):
   3.1 Expression-Tree Decomposition (Def cipher node, granularity, propagation remark, the figure)
   3.2 Branching and the Limits of Oblivious Control (no-short-circuit Prop, three regimes, mux cost)
   3.3 Cut-Point Structure (Def cut point, regex example)
4. Automatic Rewriting and the Decision Space (tracing, the decision space, reference implementation)
5. Open Problems

## Migration adaptation done

The migrated §3 had ~12 cross-references into algebraic-cipher-types
(thm:sum-impossibility, prop:typed-orbit, prop:product-tradeoff, etc.);
all were converted to \cite{towell2026algebraic} with descriptive text.
Internal labels (def:cipher-node, fig:cipher-tree, sec:branching,
sec:tm-vs-tree, rem:cipher-propagation, prop:no-short-circuit,
rem:mux-cost, def:cut-point, ex:regex-cut-points, rem:shared-vars,
sec:cipher-programs, sec:realizing) resolve internally. The self-citation
towell2026cipherprog was removed.

## Next Actions

1. This is a SCAFFOLD, not a finished paper. §1/§2/§4/§5 are freshly
   written but thin; §3 is migrated and may read as a "section in another
   paper" in places (it was). A real drafting pass should reconcile voice.
2. The §4 tracing-rewriter description and the reference-implementation
   claims should be checked against the actual cipher-maps library
   (src/cipher-maps): does it still have the @cipher_node tracer, combiner
   synthesis, and branch-all-paths handling? Cite a commit/tag.
3. No git remote yet; no mf paper_db entry; not in any series. Decide
   whether this becomes a real submission target before investing more.
4. Open problems (§5) are genuine and could each seed a result: cut-point
   optimization complexity, plain-ops-on-cipher-bytes leakage
   characterization, bounded oblivious loops, verified obliviousness.

## Refresh Log

- 2026-06-04 (init refresh): Brought frontmatter to the current papermill
  schema (v0.6.0): added `thesis.refined` (null), `prior_art.last_survey`
  (null), `prior_art.gaps` (""), and `experiments` ([]). Re-discovered
  structure: no new assets (format latex; one bib `paper/references.bib`
  with 3 entries; build via `paper/Makefile`; the Python implementation is
  tracked under `related_papers`). Existing `metrics` verified still
  accurate (8pp / 5 sections / 1 figure / 3 citations). Normalized
  `related_papers[].rel` to the canonical vocabulary (parent -> extends,
  foundation -> extends, implementation -> implemented-by); descriptive
  labels preserved. Remaining non-canonical value: `stage: scaffold` (a
  deliberate project term, outside the idea..submission enum), left as-is.

## Thesis Log

- 2026-06-04 (thesis): Crystallized the central claim and novelty to single
  sentences and set `refined: true`. Chose the laws-first ("realization
  calculus") spine over the impossibility-first and artifact-first framings
  (PL+security venue; lowest exposure to the two robustness concerns:
  novelty-vs-parent for the no-short-circuit result, and the
  not-yet-reconciled reference implementation for the automation claim).
  Detailed novelty enumeration preserved here for the outline/abstract:
  (1) upward-closure / propagation law for cut-point placement;
  (2) no-oblivious-short-circuit proposition (operational form of the
  sum-type impossibility) plus the three control-flow regimes (bounded
  fixed-shape, total-but-partial, unbounded data-dependent), with the
  boundary "oblivious iff fixed data-independent computation graph" and
  unbounded control = the cipher Turing machine;
  (3) cost model (oblivious mux O(|R|^2), fuse O(|X|)) plus the
  per-node / per-argument decision space;
  (4) tracing-based rewriter for the tractable fragment.

## Prior-Art Log

- 2026-06-04 (prior-art): Surveyed the external literature (previously
  unsurveyed; seeds were only the two companion papers + FKS). Added 13
  references across five neighborhoods: garbled circuits / MPC compilers,
  oblivious RAM / data-oblivious algorithms, white-box cryptography (plus its
  cryptanalysis and security-notions chain), secure program partitioning, and
  PFE / function secret sharing, with constant-time verification as a
  complementary tool. Key reframing: the laws are shared folklore; the novelty
  is the trapdoor / cipher-map MODEL, with white-box crypto as the closest
  construction ancestor (proof-by-contrast: same lookup tables, but a trusted
  decoder, arbitrary latent functions, and a quantified leakage theory instead
  of a break history). White-box reclassified foundational, and its deep
  construction comparison assigned to towell2026cipher; this paper keeps a
  one-paragraph model-level distinction and focuses novelty on whole-program
  realization. Full gap analysis in prior_art.gaps.
