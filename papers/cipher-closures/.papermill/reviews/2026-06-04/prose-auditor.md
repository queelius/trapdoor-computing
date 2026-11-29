# Prose Auditor, Cipher Closures

**Reviewer role**: Writing quality, narrative arc, notation consistency.
**Date**: 2026-06-04. **Verdict**: The writing is strong, well above
first-draft norm. The narrative arc (SICP closure to cipher closure to the
three directions to the unification) is clear and well-controlled. Notation
follows the ecosystem conventions exactly. A handful of small consistency and
clarity items, none blocking.

---

## Narrative arc

Excellent. The paper opens with the SICP pair as a procedure (lines 73-88),
generalizes to "homoiconicity over a secret", lays out three directions
(data-is-code, code-is-data, secret-is-data) in the introduction, and then
delivers them in order, closing with a unification table (lines 853-863) and a
one-line thesis (lines 903-908). The "two charted endpoints plus this paper's
corner completes the triangle" structure (lines 865-883) is a genuinely good
organizing device. The conclusion's explicit proved-vs-conjectured-vs-open
separation (lines 1002-1010) is a model of honest scientific writing.

The lead-author voice is consistent and confident without overclaiming. The
recurring "we state honestly what it leaks" motif (lines 344-345, 654, 746-749)
gives the paper an earned credibility.

---

## Notation consistency (checked against formalism/notation.md)

**Compliant.** Verified:
- Cipher spaces as `C_s(X)` (the `\cipherS` macro), cipher maps as `\fhat`
  with no secret subscript, cipher values as `enc_s(x,k)`: all per notation.md
  lines 26-28.
- The statement "the hat marks a cipher *map* (the only approximate object),
  never a value or a secret" (line 239) matches notation.md's rationale
  exactly.
- `\cipherS{f}{s} = \fhat` (line 237) matches `C_s(f) = f-hat`.
- The `\rekey{s_1}{s_2}` macro (line 35) matches the rekeying paper's macro
  and is used consistently (lines 873).

No notation drift found.

---

## MINOR findings

### m-P1. Two presentations of the iterator advance read inconsistently.
**Location**: line 526 vs line 542.

This is the same surface issue the logic-checker flags as M-L1 and the
methodology-auditor confirms, seen from the *prose* side: a reader meeting
line 526 ("$h \mathrel{\oplus}= h(y); y = \fhat(h)$") and then line 542
("$y \leftarrow \fhat(k); k \leftarrow k \oplus h(y)$") is told the loop body
two different ways. Even setting aside the correctness question (the logic and
methodology reviews establish line 542 is the right one), the *prose* should
not present the same two-line loop in two orders within 16 lines. Align them.
**Confidence:** High. (Dimension: this is both a correctness bug, owned by
logic/methodology, and a clarity bug, owned here. Both stand.)

### m-P2. "Cipher list" vs "cipher map" ambiguity in the dispatch example.
**Location**: lines 431-443.

The dispatch example opens "Take a cipher list, with a query type Q" but the
two query cases shown are `key_query` (membership) and `map_query` (lookup by
key) (lines 436-442), which are *map/dictionary* operations, not *list*
operations. Calling the running example a "cipher list" while the operations
are keyed lookups is mildly confusing. **Suggested fix:** call it a "cipher
map" (dictionary) here, or rename the operations to list operations. **Trivial
but reduces friction.**
**Confidence:** High.

### m-P3. `n` is overloaded (bit width and list length).
**Location**: line 200 (`n`-bit strings) vs Prop 6.1 lines 660-672, where `n`
appears as a list length ("a list of length `n`", "log2 n + O(1) bits") while
`n_max` is the length bound and `n` is *also* still the bit width elsewhere.

The cipher value bit width is `n` throughout (Definition 3.1, line 211). In
Prop 6.1 the variable `n` is reused for list length in the phrase "for a list
of length `n`" (line 670) and "log2 n" (line 671), colliding with the bit
width. The proposition's own statement correctly uses `n_max`. **Suggested
fix:** in the closing sentence of Prop 6.1 (lines 669-672), use `L` or
`n_max` for the length, not `n`, to avoid colliding with the bit-width `n`.
**Confidence:** High (this is a real symbol collision, mildly confusing in a
paper where `n` is the cipher width).

### m-P4. "two qualifications matter" then a third consideration later.
**Location**: lines 464-475 ("Two qualifications matter. First... Second...")
followed by Section 4's "Properties carry over" paragraph (495-508).

Fine as is, but the "Second" qualification (lines 470-475, folding operations
enlarges the orbit) and the later property-carry-over discussion both concern
"what dispatch costs." A reader could merge them. Optional. **Confidence:**
Low (stylistic).

### m-P5. The abstract's parenthetical is dense.
**Location**: lines 63-65.

"(orbit-encoded structures leak length and iteration order but bound
per-element confidentiality by the orbit-closure bound)" packs three technical
claims into one parenthetical at the end of the abstract. It is accurate but
demands the reader already know "orbit-closure bound." For an abstract, a
slightly softer phrasing ("...leak their length and iteration order, while
keeping per-element confidentiality bounded") would read more smoothly. **Pure
style; optional.**
**Confidence:** Low.

---

## Micro-issues (suggestion-level, batch)

- Line 405: "(zero is plaintext)" is used to justify the known-start attack;
  consider "(the starting value 0 is known to the adversary)" for a reader who
  has not internalized the convention. Optional.
- Line 590: "the recursion bottoms out at the list of Cref{def:orbit}" points
  to Definition 5.1 (the orbit-closure *definition*), but the intended referent
  is the *list construction* of Section 5, not the orbit-closure definition.
  This `\Cref` likely points to the wrong label (should be the list
  construction, perhaps `sec:designed-orbits`, not `def:orbit`). Worth checking;
  see citation/format note. **Confidence:** Medium that the cross-reference
  target is slightly off.
- Line 708: similarly "the orbit `orbit_F(k) = {k_0, ..., k_L}`" is clear, good.

---

## Strengths worth preserving

- The constructive/destructive "duality of orbits" paragraph (lines 782-790)
  is the rhetorical high point and lands the paper's central idea in one
  image. Keep verbatim.
- The honest-leakage framing throughout is a feature, not a hedge; it makes the
  conjecture (6.3) and open problems read as confidence rather than weakness.
- The "Position" and "Scope" paragraphs (lines 171-191) do exactly what a good
  related-positioning should: they tell the reader what this paper is *not*
  and which yardstick to use, pre-empting the wrong-yardstick review.
