# Multi-Agent Review Report

**Date**: 2026-06-04
**Paper**: Cipher Closures: Cipher Data Structures and the Code-Data Duality in
Trapdoor Computing
**Manuscript**: `papers/cipher-closures/paper/main.tex` (1033 lines, 14 pp, 10
sections)
**Recommendation**: **minor-revision**

> Note on process: the review environment did not permit spawning separate
> specialist agent threads (the Task tool was unavailable in-session). The area
> chair therefore executed all seven specialist passes (two literature, six
> domain) directly and in-process, with the same separation of concerns and the
> same cross-verification discipline. Every cross-reference number was checked
> against the cited papers' own `.aux`/source labels; every major finding was
> re-derived from the manuscript text. Per-specialist write-ups are in this
> directory.

---

## Summary

**Overall Assessment**: This is a strong, honest first draft that lands a
genuine contribution: the "designed orbit" (a data structure realized as the
orbit of a single cipher map under an XOR-accumulating hash chain) and the
code-data duality it completes over a secret. The proved core (length, order,
and per-element leakage bounds) is correct, the scoping of the open conjecture
is exemplary, and the positioning against the four sibling papers and the
external literature is fair and accurate. Two issues keep it from
minor-only-typo status: a soundness/specification gap in how hash collisions
are handled (the stated "reposition the sentinel" mechanism silently drops
data; the fix is re-seeding, which the paper's own collision bound already
supports), and one wrong cross-reference number of exactly the class the
ecosystem has been bitten by before. Both are addressable without new research.

**Strengths**:
1. The "orbit-as-leakage to orbit-as-construction" inversion is a real
   conceptual advance, not relabeling: the same object and the same bound are
   re-read with the agent and direction reversed, so the adversary's leakage
   budget becomes the designer's guarantee. (novelty-assessor; the
   constructive/destructive duality paragraph, lines 782-790, is the rhetorical
   and conceptual high point.)
2. The honest proved/recalled/conjectured/open ledger. Conjecture 6.3 is
   consistently flagged as a conjecture everywhere it appears and is never
   relied upon as proved; the conclusion explicitly separates what is
   established from what is not. (logic-checker, prose-auditor.)
3. Correct, well-controlled positioning. The ORAM/oblivious-data-structure
   contrast is an orthogonal-axis distinction done right (not drift), and the
   four sibling papers are cleanly differentiated and non-overlapping, verified
   against their sources (rekeying genuinely defers this material here).
   (novelty-assessor, literature survey.)
4. Notation discipline. The paper follows `formalism/notation.md` exactly
   (`C_s(X)`, `\fhat` with no secret subscript, `enc_s(x,k)`), and is fully
   self-contained (0 provenance leaks, 0 forbidden crypto macros).
   (prose-auditor, format-validator.)
5. Builds clean and reproducibly (make exit 0, 14 pp, 0 undefined refs, 0
   overfull boxes, 14/14 citations resolving). (format-validator.)

**Weaknesses**:
1. The hash-collision handling (the "reposition the sentinel" mechanism) is not
   a sound way to store an arbitrary fixed-payload list; as written it
   truncates data. (methodology-auditor M-M1, cross-verified by the area chair
   against the logic of the construction.)
2. The iterator advance is stated two non-equivalent ways (lines 526 vs 542);
   the first one a reader meets is the broken ordering. (logic-checker M-L1,
   confirmed by methodology-auditor, also flagged by prose-auditor.)
3. One wrong external cross-reference (cipher Boolean cited as `[Sec.~7.1]`
   when it is Def 6.1 / §6.1) and one wrong internal `\Cref` (line 590).
   (citation-verifier.)
4. A few defensive prior-art distinctions are missing (authenticated data
   structures; the checkpoint = fractal-traversal technique), and an unused bib
   entry (`merkle1987digital`) dangles. (novelty-assessor, citation-verifier,
   literature survey.)

**Finding Counts**: Critical: 0 | Major: 3 | Minor: 8 | Suggestions: 5

---

## Critical Issues

None. There is no critical defect: no proved result is wrong, no contribution
collapses into prior work, the build is clean, and the privacy model is
coherent on its own (information-theoretic) terms.

---

## Major Issues

### MAJ-1. The collision-handling mechanism truncates data as stated (source: methodology-auditor; cross-verified by area chair / logic)
- **Location**: §5, lines 559-571 (sentinel "double duty") and §6, lines
  767-780 (collisions and cycles).
- **Quoted text**: "if a collision in $h$ or a cycle in the induced key
  sequence would otherwise make the orbit branch or loop, the trusted machine
  can detect this at construction time and reposition the sentinel so that
  traversal halts cleanly before any ambiguity" (lines 565-568); "a well-formed
  orbit-encoded list is collision-free by construction along its used prefix"
  (lines 777-779).
- **Problem**: The payloads $y_0,\ldots,y_{L-1}$ are the data the list must
  store; they are fixed inputs, not free parameters. The key sequence
  $k_i = k \oplus \bigoplus_{j<i} h(y_j)$ is then *determined* by the starting
  key $k$. If a key repetition occurs at some step $j < L$, "repositioning the
  sentinel before it" sets the sentinel at position $j$ and therefore
  **truncates the list to length $j$**, silently dropping $y_j,\ldots,y_{L-1}$.
  The construction as written does not faithfully store an arbitrary length-$L$
  list when its determined key prefix self-collides. Because the §6 leakage
  statements are explicitly licensed by "a clean chain of length $L$" (line
  780), this matters: the analysis would otherwise be about a shorter object
  than advertised.
- **Suggestion**: Replace "reposition the sentinel" with the sound mechanism:
  the trusted machine, knowing all payloads, *chooses the starting key* $k$
  (and, where $K(y) > 1$, the per-element representation indices) so that the
  induced prefix $k_0,\ldots,k_L$ has no repetition. Such a choice exists with
  overwhelming probability by the paper's own bound: a uniform random start
  avoids repetition with probability $1 - O(L^2 2^{-n})$, so a constant
  expected number of re-seeds suffices. This preserves all $L$ elements and the
  "clean chain of length $L$" the leakage analysis needs. Note the
  "single cipher map, many data structures" claim (lines 604-615) survives:
  some starts are unusable for a given payload, but the supply remains
  overwhelmingly large.
- **Cross-verified**: Yes. The area chair re-read lines 559-571 and 767-780 and
  re-derived that the payloads are fixed inputs, so "repositioning the
  sentinel" cannot preserve them; re-seeding is the sound mechanism. The
  logic-checker's chain-integrity pass independently treats the leakage section
  as depending on a clean length-$L$ chain. Agreement; no dissent.
- **Confidence**: High.

### MAJ-2. The iterator advance is stated two non-equivalent ways (source: logic-checker; confirmed: methodology-auditor, prose-auditor)
- **Location**: §5, line 526 (prose) vs line 542 (precise statement).
- **Quoted text**: "The iterator advance is $h \mathrel{\oplus}= h(y);\;
  y = \fhat(h)$" (lines 525-526) versus "its two-line advance is
  \enquote{$y \leftarrow \fhat(k);\; k \leftarrow k \oplus h(y)$}" (lines
  542-543).
- **Problem**: These are different loop bodies. The recurrence the paper
  actually defines and unrolls (lines 536-538, 545) is the
  *evaluate-then-update* order of line 542, which correctly emits
  $y_0, y_1, y_2, \ldots$. Line 526 has the assignments reversed
  (*update-then-evaluate*): as written it references a $y$ that does not exist
  on the first iteration and folds the current value's hash into the key before
  that value is emitted. The first presentation a reader meets (line 526) is the
  broken one. This is a presentation bug, not an error in the underlying
  recurrence, but it sits on the paper's headline construction.
- **Suggestion**: Change line 526 to "$y = \fhat(h);\; h \mathrel{\oplus}=
  h(y)$" so the prose advance matches the precise advance (line 542) and the
  recurrence (lines 536-538). Verify the two are token-identical in order after
  the edit.
- **Cross-verified**: Yes, three independent reads. methodology-auditor
  re-derived the orbit from both rules and confirmed only line 542 reproduces
  the displayed chain (lines 521-523); prose-auditor flags the same as a
  clarity defect (m-P1). No dissent.
- **Confidence**: High.

### MAJ-3. Wrong cross-reference: cipher Boolean cited as §7.1 (source: citation-verifier)
- **Location**: §3, line 350.
- **Quoted text**: "The cipher Boolean type partitions $\B^n$ into True, False,
  and Noise regions fixed by the secret~\cite[Sec.~7.1]{towell2026algebraic}."
- **Problem**: In `algebraic-cipher-types` the cipher Boolean type (the
  True/False/Noise partition) is **Definition 6.1 in §6.1 ("Cipher Boolean
  Type")**. **§7 of that paper is "Discussion"** and has no §7.1. The
  cross-reference number is wrong. This is exactly the cross-paper numbering
  error class the brief flagged (cf. the historical "Def 1.1 should be Def 3.1"
  and "Prop 5.5 should be Prop 5.4").
- **Suggestion**: Change `[Sec.~7.1]` to `[Def.~6.1]` (preferred) or
  `[Sec.~6.1]`.
- **Cross-verified**: Yes, against `algebraic-cipher-types/paper/main.aux`
  (`def:cipher-bool` = 6.1, definition.69) and the source text (lines
  1181-1190). Ground truth, not judgment. **All other** cross-references in the
  paper were checked the same way and are correct (see the citation-verifier
  table); this is the sole wrong external number.
- **Confidence**: High.

> Severity calibration note: MAJ-3 is a single number, but it is rated major
> (not minor) because (a) the brief specifically elevated cross-paper citation
> accuracy for this ecosystem, (b) wrong cross-references propagate into reader
> confusion at exactly the recall points the paper depends on, and (c) it is the
> recurring failure mode the ecosystem is trying to stamp out. The fix is
> trivial; the severity reflects importance-to-correct, not effort.

---

## Minor Issues

### MIN-1. Prop 6.2 applies the full orbit size as each element's budget (logic-checker m-L1)
- **Location**: §6, lines 713-729. The per-element bound substitutes the whole
  reached orbit size $L+1$ as the leakage budget for *every* element. The bound
  is valid (the marginal leakage about any single $X_i$ is at most the
  log-support of the whole transcript) but loose, and the proof sentence does
  not spell out the per-element-from-joint step. The paper does disclose
  looseness generally (lines 730-744). **Fix**: add one clause justifying that
  the marginal information about a single element is bounded by the log-support
  of the full transcript. Confidence: High the bound holds; Medium the current
  sentence fully justifies it.

### MIN-2. Untrusted-side termination is under-specified (methodology-auditor m-M1)
- **Location**: §5, lines 561-562. "When the iterator decodes its current value
  to the sentinel..." Decoding needs the secret (Def 3.1), so the untrusted
  machine cannot run this test. **Fix**: state that sentinel detection is a
  trusted-side decode (untrusted advances blindly; trusted halts), or specify
  an untrusted-visible end marker. Confidence: High.

### MIN-3. Prop 6.1 "determines L" needs the sentinel-placement back-reference (logic-checker m-L2)
- **Location**: §6, lines 674-676. The claim "A complete traversal determines
  L" relies on the unique sentinel placement (§5) and the collision-freedom
  obligation (which MAJ-1 fixes). **Fix**: cite them in the proof. Confidence:
  High.

### MIN-4. Missing distinction from authenticated data structures (novelty-assessor m-N1)
- **Location**: §9 (Related Work covers ORAM but not Merkle/authenticated
  structures, lines 929-949). The designed-orbit hash-links its elements, which
  visually resembles a Merkle/hash-linked list; `merkle1987digital` is in the
  bib but discussed nowhere. **Fix**: add one or two sentences distinguishing
  authenticated data structures (Merkle 1987; Naor-Nissim 1998; Tamassia 2003):
  hash-linking for *integrity* of a *public* structure vs hash-orbiting for
  *confidentiality* of a *hidden* one. Preempts the obvious objection and uses
  the otherwise-dangling Merkle citation. Confidence: High.

### MIN-5. Internal cross-reference points to the wrong label (citation-verifier, prose-auditor)
- **Location**: §5, line 590, "the recursion bottoms out at the list of
  \Cref{def:orbit}." `def:orbit` is the orbit-closure *definition* (Def 5.1),
  not the list construction. **Fix**: point to the list construction
  (`\Cref{sec:designed-orbits}` or the displayed recurrence). Confidence:
  Medium-High.

### MIN-6. "Cipher list" example uses map/dictionary operations (prose-auditor m-P2)
- **Location**: §4, lines 431-443. The running "cipher list" example's
  operations are `key_query` (membership) and `map_query` (keyed lookup), which
  are dictionary operations. **Fix**: call it a "cipher map" here, or rename to
  list operations. Confidence: High.

### MIN-7. Symbol collision: `n` is both bit width and list length (prose-auditor m-P3)
- **Location**: §2 line 200 (`n`-bit strings) vs Prop 6.1 lines 670-671 ("a
  list of length $n$", "$\log_2 n + O(1)$"). The proposition's statement
  correctly uses $n_{\max}$, but its closing sentence reuses $n$ for length,
  colliding with the cipher width. **Fix**: use $L$ or $n_{\max}$ for the
  length in lines 669-672. Confidence: High.

### MIN-8. Checkpoint optimization reuses a known technique without crediting it (methodology-auditor m-M2, citation-verifier G4)
- **Location**: §5, lines 592-602. The "store the accumulated key at stride
  points (a skip list over the orbit)" is the standard hash-chain
  fractal/pebbling traversal technique (Jakobsson, ISIT 2002;
  Coppersmith-Jakobsson, FC 2002). **Fix**: cite it. The method is correct; the
  omission is a citation matter. Confidence: High.

---

## Suggestions (optional improvements)

1. **Frame the dispatch pattern as the lightweight lemma it is** (novelty-assessor
   m-N2): structurally it is tagged dispatch / defunctionalization lifted to
   cipher maps; the genuinely new part is the four-property carry-over
   ($\delta = \max_j \delta_j$, $\eta = \max_j \eta_j$, lines 495-508). Keep it,
   but present the property carry-over as the content rather than as a co-equal
   headline contribution.
2. **Add the SSE/STE leakage-function neighbour** (literature G1): one sentence
   locating §6 in the structured-encryption leakage-profile tradition (Curtmola
   2006; Cash 2014; Chase-Kamara 2010) would situate the leakage analysis for a
   security audience.
3. **Cite g-leakage where it is named** (literature G3, citation-verifier):
   line 972 names "g-leakage" with only `smith2009foundations` (min-entropy)
   attached; add Alvim et al. (CSF 2012 / Springer 2020).
4. **Note the two-level map's leakage explicitly** (logic-checker m-L3): the §6
   analysis is written for a single-level list; add a line that the per-element
   bound applies per level and orbit sizes compose for nested structures.
5. **Acknowledge the one ROM-flavored ingredient in the Scope paragraph**
   (methodology-auditor m-M3): the Scope (lines 185-191) claims a purely
   information-theoretic model, but key-sequence unlinkability is argued in the
   random-oracle model (`bellare1993random`, already assumed). One clause
   acknowledging this keeps the framing precise.

---

## Detailed Notes by Domain

### Logic and Proofs (logic-checker.md)
No critical or wrong proofs. Prop 6.1 (length leakage), the order-leakage
argument, Prop 6.2 (per-element bound), and the collision union bound are all
correct; Thm 2.1 and Prop 7.1 are faithful recalls of the cited results. The
mutability argument (§8) is a clean and correct set-equality result. The one
major item is the iterator-advance inconsistency (MAJ-2); minors concern the
per-element-budget justification, the "determines L" back-reference, and the
unargued two-level uniformity. The proof-bearing skeleton is sound.

### Novelty and Contribution (novelty-assessor.md)
The core contributions are genuine and clearly differentiated from prior work
and from all four sibling papers (verified against sources: rekeying defers
here; cipher-program-construction is the program-side counterpart meeting only
at the dispatch cut). The "inversion" is a real conceptual move. No
contribution collapses into prior art. Defensive gaps: distinguish
authenticated data structures (MIN-4), and right-size the dispatch-pattern
claim (Suggestion 1). The honest open-problem framing strengthens, not weakens,
the paper.

### Methodology (methodology-auditor.md)
The construction is well-specified and reimplementable, and its assumptions
(random oracle; known plaintext start) are surfaced honestly. The one major
finding is the collision-handling mechanism (MAJ-1): "reposition the sentinel"
truncates fixed-payload data; re-seed the starting key instead (the paper's own
$O(L^2 2^{-n})$ bound supplies the existence argument). Minors: untrusted-side
termination, the un-credited traversal technique, and the
information-theoretic-vs-ROM framing nuance.

### Writing and Presentation (prose-auditor.md)
Well above first-draft norm. The narrative arc (SICP closure -> cipher closure
-> three directions -> unification) is clear and confident; notation follows
`notation.md` exactly; the honest-leakage motif reads as credibility. Minors
are local: the two-way iterator advance (also MAJ-2), the list-vs-map example
label, and the `n` symbol collision. The constructive/destructive duality
paragraph is the high point and should be kept verbatim.

### Citations and References (citation-verifier.md)
13 of 14 external cross-references correct (all checked against the cited
papers' `.aux`/source). One wrong: cipher Boolean `[Sec.~7.1]` should be
`[Def.~6.1]` (MAJ-3). One wrong internal `\Cref` (line 590, MIN-5).
Bibliography is otherwise sound and all entries resolve;
`wang2014oblivious` metadata confirmed (state file's open question closed).
`merkle1987digital` is an unused (dangling) entry, harmless under `plainnat`;
it becomes used if MIN-4 is taken. Suggested additional citations are
neighbours, not corrections.

### Formatting and Production (format-validator.md)
Builds clean and reproducibly (make exit 0; 14 pp; 0 LaTeX errors; 0 undefined
refs/citations on the final pass; 0 overfull boxes; 0 `??` in the PDF; 14/14
citations). Theorem numbering consistent. Self-contained and provenance-clean
(0 notebook/.hpp/filesystem leaks, 0 forbidden crypto macros). Venue is
undecided, so venue-specific class/style/limit checks are deferred; the neutral
`article` default is fine for a draft.

---

## Literature Context Summary

(Full packet: `literature-context.md`.) The central construction (a data
structure as the orbit of a single function under a payload-history-accumulating
XOR hash chain, with information-theoretic per-element leakage bounded by orbit
size) is **novel** against the surveyed literature. The closest neighbours
overlap only on sub-claims or surface resemblance: Lamport/S-Key hash chains
carry no payload; authenticated/Merkle structures hash-link for integrity, not
confidentiality; the checkpoint optimization is the known fractal-traversal
technique (cite it). "Homoiconicity over a secret" is a novel framing with the
classical lineage (McCarthy, Landin, SICP) correctly attributed. The
ORAM/oblivious-data-structure contrast is fair and on an orthogonal axis (not
drift). The QIF framing is standard and correctly applied; the orbit-closure
bound is the most elementary log-support MI bound, honestly flagged as loose
with sharper min-entropy/g-leakage forms left open. The one methodological
neighbour worth engaging is the SSE/STE leakage-function tradition. No
novelty-sinking prior art was found.

---

## Review Metadata
- Agents used (executed in-process by the area chair): literature-scout-broad,
  literature-scout-targeted, logic-checker, novelty-assessor,
  methodology-auditor, prose-auditor, citation-verifier, format-validator.
- Cross-verifications performed: 3 (MAJ-1 collision handling: methodology +
  area-chair/logic; MAJ-2 iterator advance: logic + methodology + prose; MAJ-3
  and all other cross-references: citation-verifier against sibling-paper
  `.aux` ground truth).
- Disagreements noted: 0. All multi-specialist findings concurred.
- Ground-truth checks against ecosystem sources: cipher map Def 3.1 (cipher-maps
  `.aux`), four properties §4 (cipher-maps `.aux`), orbit bound Thm 5.3 /
  Def 5.1 / Ex 5.1 / Ex 5.2 / Prop 4.1 / §4.2 / cipher Boolean Def 6.1
  (algebraic-cipher-types `.aux` + source), exponential Prop 4.3
  (algebraic-cipher-types `.aux`), §8.1 granularity (cipher-maps `.aux`),
  rekeying deferral (cipher-rekeying source).
