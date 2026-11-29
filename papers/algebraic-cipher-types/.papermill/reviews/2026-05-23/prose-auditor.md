# Prose Auditor Report

**Date**: 2026-05-23
**Reviewer role**: Writing quality, narrative arc, notation consistency.

## Summary

The 2026-05-04 thesis-refinement pass produced a cleaner, more algebraic narrative. Abstract, intro contributions, §4 lead-in, §4.5 Summary, and conclusion all align on "cipher types form an algebra" as the central claim. The §6 simplification (cipher TM removed; expression-tree decomposition is now the single realization) trimmed redundancy and improved focus. Tables 1, 2, 3 in §7.3 are well-introduced and well-interpreted.

The single regex example title staleness flagged in the 2026-04-30 review appears to have been fixed (line 1242: `\begin{example}[Regex matching as a typed cut-point chain]` rather than the old "same total cost, different leakage"). Good.

Three new minor prose issues surface on close re-reading.

## Findings

### MIN-1 (CARRY-OVER). Conclusion's "10^4 \times at k=5" understates Table 2's 12,160.

- **Location**: Conclusion, line 1666.
- **Quoted text**: "and by $10^4 \times$ at $k = 5$, while OR chains stay within $10\%$ of theory"
- **Problem**: Table 2 reports the ratio as 12,160. The conclusion rounds to 10^4 (a 1.22x underestimate). The 2026-04-30 review flagged this and suggested "$1.2 \times 10^4 \times$" or "over 12,000-fold". The fix was not applied. The two lines earlier in the conclusion ("by 35x at k=3") use the exact tabular ratio, so the rounding asymmetry is noticeable.
- **Suggestion**: Replace "$10^4 \times$" with "over $10^4 \times$" or "12,000-fold" or "$1.2 \times 10^4 \times$".
- **Severity**: Minor.
- **Cross-verified**: Yes, Table 2 line 1469 vs conclusion line 1666.

### MIN-2 (NEW). Overfull hbox at line 703 in the §4.5 universal-granularity-knob paragraph.

- **Location**: §4.5, lines 702-713 (the paragraph starting "\paragraph{Universal granularity knob.}").
- **Build log evidence**: "Overfull \hbox (19.70331pt too wide) in paragraph at lines 703--713".
- **Problem**: 19.7pt overfull is visible in the typeset output, with the words "component-" hyphenating awkwardly. Pdftex emits the warning explicitly.
- **Suggestion**: Add a manual line break, an `\allowbreak`, or rephrase. Simplest fix is to change "the choice between joint and component-wise" to "the choice between joint encoding and component-wise encoding" or insert `\linebreak` after "joint and".
- **Severity**: Minor.

### MIN-3 (NEW). The "we" in single-author paper.

- **Location**: Throughout (e.g., abstract line 49, intro line 97, §3 line 229, §4 line 311, §5 line 743, §7 line 1395, conclusion line 1634).
- **Quoted text** (sample, line 49): "We characterize the algebra constructor-by-constructor: ..."
- **Problem**: This is a single-author paper (the title page lists Alexander Towell only), but the prose throughout uses the editorial "we". This is a long-running convention in mathematics and computer science and is generally accepted. For a PLAS audience the convention is fine; for some IACR contexts the editorial "we" is also standard. Some venues (and some readers) prefer "I" in single-author work or impersonal constructions ("This paper characterizes ..."). 
- **Suggestion**: No action required unless the chosen venue has a style preference. Note for venue commitment.
- **Severity**: Suggestion only (not a defect).

### MIN-4 (NEW). The cut-point structure paragraph "What bounds the orbit" mixes paradigms in one paragraph.

- **Location**: §6.3, lines 1226-1240.
- **Quoted text** (lines 1226-1239):
  > A typed-chain decomposition (distinct cipher spaces between consecutive cut points) inherits the bound $\sum_i N_i$ of \Cref{prop:typed-orbit}; for a depth-$k$ tree with binary combinators starting from $m$ distinct latent inputs, the bound is $\sum_{i=0}^{k} m^{2^i}$. Decompositions that reuse a single cipher space across cut points (equivalently, that admit a self-loop in the cipher-map dependency graph) fall outside the typed-chain hypothesis and require a separate argument; for deterministic iterated computations of length $T$, a single-trajectory bound of $T+1$ orbit elements per starting tape configuration is straightforward but the leakage profile is severe...
- **Problem**: This paragraph references the cipher-TM-style self-loop case using "starting tape configuration" terminology, which is a vestige from the removed §6.1 (cipher Turing Machines). After the 2026-05-02 structural revision the paper no longer has a Turing-machine realization. The phrasing "starting tape configuration" is jargon from that removed section and reads as a leftover.
- **Suggestion**: Rephrase to use realization-neutral language. For example: "for a deterministic self-loop of length $T$ on a fixed cipher space, a single-trajectory bound of $T+1$ orbit elements per starting cipher value is straightforward, but the leakage profile is severe: every per-step plaintext signal needed to advance the loop (selectors, indices, halting time) is observable."
- **Severity**: Minor.

### Confirmed good

- Abstract is tight and surfaces the algebra framing on the first line.
- §4.5 "Summary: The Cipher-Type Algebra" with Table 1 (algebra-summary) consolidates the three constructor-specific costs cleanly.
- §5 to §6 transition: the move from static (per-constructor) to dynamic (orbit closure) confidentiality is well-motivated.
- Table 2 structural-explanation paragraph (lines 1480-1497) is excellent prose: walks the reader through *why* AND diverges and *why* OR does not.
- Conclusion structure (overview, theory recap, realization, empirical finding, granularity finding) follows the body order and reads smoothly.
- Notation consistency: $\cipher{X}$, $\fhat$, $\orbitF(c)$, $\mathcal{V}_F(c)$ used consistently throughout.

## Recommendation

The prose is in very good shape. Three minor fixes (10^4 understatement, overfull hbox, leftover tape terminology) are quick and worth doing before submission.
