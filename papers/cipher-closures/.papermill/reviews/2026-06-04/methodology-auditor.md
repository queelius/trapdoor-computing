# Methodology Auditor, Cipher Closures

**Reviewer role**: Soundness of the construction and its stated assumptions,
reproducibility of the reasoning, whether the assumptions cover the claimed
behavior. This is a theory paper with no experiments, so "methodology" here
means: is the construction well-specified, are its hidden assumptions surfaced,
and would a competent reader be able to re-derive the constructions and the
leakage bounds.
**Date**: 2026-06-04. **Verdict**: The construction is well-specified and its
assumptions are, with two exceptions, surfaced honestly. The collision-handling
mechanism has a soundness gap worth a major flag.

---

## Construction specification audit (Section 5)

The XOR-orbit list is specified concretely enough to reimplement: the
recurrence (lines 536-538), the unrolled key accumulator (line 545), the
iterator state (the pair `(k_i, f-hat)`, line 541), and the advance rule (line
542). Two-level maps (lines 581-590), indexed vectors with checkpoints (lines
592-602), and the single-map-many-structures property (lines 604-615) are all
described at a level a reader could implement. The random-access open problem
(Remark 5.1, lines 617-632) is honestly stated as open, not papered over.

### Cross-verification of the logic-checker's M-L1 (iterator advance)
The logic-checker flagged that line 526 and line 542 state the advance in
opposite orders. **I confirm this from the construction side.** Re-deriving
the orbit from line 542's rule (`y <- f-hat(k); k <- k XOR h(y)`) reproduces
`y_0 = f-hat(k_0)`, `k_1 = k_0 XOR h(y_0)`, `y_1 = f-hat(k_1)`, ... which
matches lines 521-523 and 536-538 exactly. Re-deriving from line 526's rule
(`h ⊕= h(y); y = f-hat(h)`) does **not** reproduce the displayed chain: it has
no defined `y` at entry and emits a shifted sequence. The construction's
*assumptions do not cover* the line-526 ordering, so this is a genuine
inconsistency, not two valid views. Agrees with logic-checker; it is a
presentation bug in the construction's prose, fixable by reordering line 526.

---

## Hidden-assumption audit

| Assumption | Surfaced? | Where | Adequate? |
|---|---|---|---|
| `h` is a random oracle (uniform, independent outputs) | YES | Assumption 6.1, lines 646-652 | Yes; cited to `bellare1993random`. |
| `h` is collision-free along the used prefix | PARTIAL | lines 767-780 | Made a construction-time obligation, but the *mechanism* has a gap (see M-M1). |
| The sentinel value is reachable and decodes uniquely | IMPLICIT | lines 559-571 | Assumed; not stated as a property the construction must guarantee. |
| Zero (the counter's start) is plaintext / known | YES | line 405 ("zero is plaintext") | Honest about the known-start attack. |
| Decode of an orbit value to detect the sentinel is a trusted-side operation | IMPLICIT | line 561-562 | The iterator "decodes its current value to the sentinel", which requires the secret; on the untrusted side termination must be signaled differently. See m-M1. |

---

## MAJOR findings

### M-M1. The collision-handling mechanism is not obviously realizable as stated.
**Location**: lines 559-571 (sentinel "double duty") and 767-780
(collisions/cycles).

The paper's failure-mode story is: if a hash collision would make the key
sequence revisit a previous key (a rho-shaped cycle), "the trusted machine can
detect this at construction time and reposition the sentinel so that traversal
halts cleanly before any ambiguity" (lines 566-571), so "a well-formed
orbit-encoded list is collision-free by construction along its used prefix"
(lines 777-779).

The gap: the values `y_0, ..., y_{L-1}` are *the data the list is meant to
store*. They are given, not free parameters. The key sequence
`k_i = k XOR XOR_{j<i} h(y_j)` is then *determined* by the starting key `k`
and those fixed payload values. If a premature key repetition occurs within
the first L steps, "repositioning the sentinel before it" truncates the list
**before all L intended elements are emitted**, i.e. it does not store the
list the caller asked for. The only genuine free parameter is the starting key
`k` (and the per-element representation index, if K(y) > 1). So the honest
statement is: the trusted machine must *search over starting keys (and
representation choices)* until it finds one whose induced prefix of length L+1
is repetition-free, which exists with overwhelming probability for L polynomial
in 2^n but is a *search*, not a *repositioning*. As written, "reposition the
sentinel before the collision" silently drops data.

**Why major:** the leakage statements of Section 6 are explicitly licensed by
"a clean chain of length L" (line 780). If clean chains are obtained by
truncation rather than by re-seeding, the construction does not faithfully
store arbitrary length-L lists, and the leakage analysis is then about a
different (shorter) object than the one advertised.

**Suggested fix:** replace the "reposition the sentinel" mechanism with the
correct one: the trusted machine, knowing all payloads, *chooses the starting
key* (and, where K(y) > 1, the per-element representation indices) so that the
induced key prefix `k_0, ..., k_L` has no repetition; such a choice exists
w.h.p. by the `O(L^2 2^{-n})` collision bound already computed (lines
767-769). State the existence argument (a uniform random start avoids
repetition with probability `1 - O(L^2 2^{-n})`, so a constant expected number
of re-seeds suffices). This keeps all L elements and preserves the "clean
chain of length L" the leakage analysis needs. Note also that "single cipher
map, many data structures" (lines 604-615) is *slightly* weakened by this:
some starting keys are unusable for a given payload, but the supply is still
overwhelmingly large.

**Confidence:** High. The values are inputs, so "repositioning the sentinel" to
dodge a collision cannot preserve them; re-seeding the start is the sound
mechanism.

---

## MINOR findings

### m-M1. Untrusted-side termination is under-specified.
**Location**: lines 561-562.

"When the iterator decodes its current value to the sentinel, the list is
exhausted." Decoding requires the secret (Definition 3.1), so on the
*untrusted* machine, which holds only `f-hat` and `h`, this test is not
available. Either termination is a trusted-side operation (the untrusted
machine walks blindly and the trusted machine says "stop"), or the sentinel is
detectable from the cipher value alone (e.g. a reserved cipher pattern), which
the paper does not specify. For a draft this is a small omission, but since the
whole point is that the untrusted machine evaluates blindly, the paper should
say who detects the sentinel and how. **Suggested fix:** one sentence
clarifying that sentinel detection is a trusted-side decode (the untrusted
machine advances; the trusted machine, decoding, halts the traversal), or
specify an untrusted-visible end marker.
**Confidence:** High.

### m-M2. The checkpoint optimization reuses a known technique without naming it.
**Location**: lines 592-602.

"Store, at selected stride points, the accumulated key `k_i` as a checkpoint
(a skip list over the orbit), trading space for traversal length." This is the
standard hash-chain *fractal/pebbling traversal* technique (Jakobsson 2002;
Coppersmith-Jakobsson 2002). The method is sound; it should cite the prior art
rather than present it as incidental. See citation-verifier G4.
**Confidence:** High (the technique is correct; the omission is a citation
matter).

### m-M3. "Computationally unlinkable" sits oddly in an information-theoretic paper.
**Location**: lines 551-552, 700.

The paper's stated privacy model is information-theoretic (Scope, lines
185-191). The unlinkability of the key sequence is argued as *computational*
("computationally unlinkable", under the random oracle). This is fine and
standard (random-oracle arguments are computational), but it means the paper
is information-theoretic for the *orbit-size* leakage bounds and
computational/ROM for the *unlinkability* of keys. The two coexist
consistently, but the Scope paragraph claims a purely information-theoretic
model and should acknowledge the one ROM-flavored ingredient (the same
`bellare1993random` assumption it already makes). **Minor framing fix.**
**Confidence:** Medium.

---

## Reproducibility of the reasoning

A competent reader could re-derive: the orbit construction (given the M-M1 fix
on collision handling), Prop 6.1, the order-leakage argument, Prop 6.2, and the
collision bound. Prop 7.1 is recalled, not derived (correctly). No data, code,
or experiments are involved, so there is nothing to reproduce empirically; the
paper does not claim any, which is consistent with `experiments: []` in state.

## What I did NOT flag (provenance constraint)

I did not treat the absence of a simulation/ORAM/FHE security proof as a
deficiency; the model is information-theoretic by design. The ORAM contrast in
Related Work is correct positioning, not drift.
