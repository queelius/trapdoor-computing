# Logic Checker, Cipher Closures

**Reviewer role**: Proof correctness, logical-chain integrity, claim support.
**Date**: 2026-06-04. **Verdict**: The proved core is sound. One genuine
construction inconsistency (iterator advance stated two incompatible ways);
the rest are looseness the paper already discloses.

---

## Formal objects checked

| Object | Location | Status |
|---|---|---|
| Thm 2.1 (orbit-closure bound, recalled) | lines 258-267 | Faithful recall of `towell2026algebraic` Thm 5.3. Statement and one-line counting proof match the source verbatim in substance. |
| Prop 6.1 (length leakage) | lines 660-681 | **PROVED, correct.** |
| Order leakage (sequentiality argument) | lines 691-702 | **Correct.** |
| Prop 6.2 (per-element confidentiality) | lines 713-729 | **PROVED, correct but loose** (paper discloses looseness). |
| Conjecture 6.3 (per-element hiding) | lines 751-759 | **Correctly scoped as a conjecture.** Not relied upon as proved anywhere. |
| Prop 7.1 (cipher exponential, recalled) | lines 802-810 | Faithful recall of `towell2026algebraic` Prop 4.3. |
| Collision/cycle probability | lines 767-769 | **Correct** birthday union bound. |

---

## CRITICAL findings

None.

---

## MAJOR findings

### M-L1. The iterator advance is stated two ways that are not the same loop.
**Location**: line 526 vs line 542.

- Prose (line 525-526): the advance is "$h \mathrel{\oplus}= h(y);\; y =
  \fhat(h)$", i.e. **update key, then evaluate**.
- Precise statement (line 542-543): the two-line advance is "$y \leftarrow
  \fhat(k);\; k \leftarrow k \oplus h(y)$", i.e. **evaluate, then update key**.

These produce different sequences. The recurrence the paper actually defines
(lines 536-538: `y_i = f-hat(k_i)`, `k_{i+1} = k_i XOR h(y_i)`) and unrolls
(line 545: `k_i = k XOR XOR_{j<i} h(y_j)`) is the **evaluate-then-update**
order of line 542. Line 526 has the assignments in the wrong order: as
written, `h ⊕= h(y)` references a `y` that does not exist on the first
iteration, and it folds the current value's hash into the key *before* that
value is emitted. The line-542 version is the correct one and matches every
downstream formula.

**Why this rises to major (for a draft):** the construction is the paper's
headline contribution, and the *first* statement a reader meets (line 526) is
the broken one. It is a presentation bug, not a mathematical error in the
construction (the recurrence is internally consistent), so it is cheap to fix
but must be fixed.

**Suggested fix:** change line 526 to read "$y = \fhat(h);\; h \mathrel{\oplus}=
h(y)$" so the prose advance matches the precise advance (line 542) and the
recurrence (lines 536-538). Confirm the two presentations are token-identical
in order after the edit.

**Confidence:** High. The two orderings are on the page and are not
reconcilable as written.

---

## MINOR findings

### m-L1. Prop 6.2 applies the *full* orbit size as the per-element budget.
**Location**: lines 713-729.

The bound `H(X_i | V) >= H(X_i) - log2(L+1)` substitutes `|orbit| = L+1` (the
entire reached chain) as the leakage budget for *each* individual element
`X_i`. This is a *valid* upper bound on per-element leakage (the whole
observation has support tied to the L+1-element transcript, so the marginal
information about any single `X_i` is at most `log2` of that), but it is the
*same* budget for every element regardless of position, which is loose: the
observation relevant to `X_i` is not obviously all L+1 elements. The paper
*does* disclose looseness in general terms (lines 730-744) and the bound is
not wrong, only weak. A one-clause justification that the marginal leakage
about any single element is bounded by the log-support of the *whole*
transcript would make the step airtight. **Not blocking.**
**Confidence:** High that the bound holds; medium that the current proof
sentence fully justifies the per-element (as opposed to joint) reading.

### m-L2. "Determines L" needs the sentinel to be reachable and unique.
**Location**: lines 674-676 (proof of Prop 6.1).

The proof asserts "A complete traversal determines L." This relies on the
sentinel being the *first* decoded `bot_end` and on the construction having
placed it uniquely at position L (lines 559-571). That is true *given* the
construction-time collision-freedom obligation (lines 767-780), but the proof
of Prop 6.1 does not cite it. Add a back-reference: "by the sentinel
placement of Section 5 and the collision-freedom obligation, the first
decoded sentinel occurs exactly at position L." **Trivial.**
**Confidence:** High.

### m-L3. Two-level-map uniformity claim is asserted, not argued.
**Location**: lines 581-590.

"The same f-hat and the same advance rule serve both levels; only the
starting keys differ" is plausible but glosses one point: the inner-orbit
starting key is *decoded from* an outer-orbit value, so the inner traversal's
unlinkability now also depends on the outer value being opaque. The leakage
account in Section 6 is written for a single-level list; it is not re-derived
for the two-level case. For a draft this is acceptable (the recursion is
"uniform"), but the leakage section should at least note that the per-element
bound applies per level and the orbit sizes compose. **Suggestion-adjacent.**
**Confidence:** Medium.

---

## Logical-chain integrity (does the argument hold end to end?)

- Section 5 defines the construction; Section 6 measures it; Section 7 recalls
  the reverse direction; Section 8 unifies. The dependency graph is acyclic
  and each step uses only what precedes it. **Good.**
- The "data is code" half rests on the constructions (Sections 5-6) and the
  "code is data" half on Prop 7.1 (recalled). The synthesis (Section 7, "one
  carrier") does not smuggle in any unproved bridging lemma: it is a
  conjunction of the two established halves plus the cited exponential
  identity. **Sound.**
- The mutability argument (Section 8, lines 885-901): "a mutable closure's
  orbit-closure profile equals its immutable replay's" is a clean
  set-equality argument (the reached set `{c_0,...,c_t}` is identical under the
  same advance map). **Correct.** This is one of the nicer small results.

## What I explicitly did NOT flag (per provenance constraint)

- No simulation-based proof, no PPT adversary, no IND-CCA, no concrete
  hardness assumption. The model is information-theoretic by design; demanding
  those would be the wrong yardstick.
- The random-oracle assumption on `h` (Assumption 6.1, lines 646-652) is
  stated once and used correctly for unlinkability and the collision bound;
  `bellare1993random` is the right citation.
