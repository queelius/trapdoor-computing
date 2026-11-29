# Prose Auditor, Round 6 (2026-06-03)

Scope: did the 2026-06-03 edits introduce prose inconsistency, dangling
references to removed framing, or notation drift?

## Change A reads cleanly across the four surfaces.
Abstract (70 to 73), §1 (148 to 177), contribution item 3 (237 to 247), and
conclusion (1829 to 1836) all use the same vocabulary: "the framework's three
delta-reduction mechanisms," "the constructions are the framework's," "the cost
analysis ... are ours," "the one new mechanism-level result" (Fisher dilution).
The phrasing is parallel and non-contradictory. No leftover "two constructions
of ours" sentence survives anywhere (grep-confirmed).

The one place a careful reader could stumble: §4 is titled "Constructions for
Reducing delta" and has three subsections, while §1 now says the constructions
are inherited. This is not a contradiction (the section *presents* the
framework's constructions and *adds* their cost analysis), but a one-clause
note at the head of §4 ("These three constructions are the framework's; this
section attaches their costs") would pre-empt the question. LOW, optional.

## "two of the levers" vs "three levers" usage is coherent.
- "two of the levers": only in the case study (1632, 1640), where the
  demonstration genuinely uses two (noise + multiplicity). Correct.
- "three levers" / "three mechanisms": §1 (148, 239), §9 design tool (1679),
  conclusion (1829). Correct.
The reader is never told "two" where the text means "three" or vice versa.

## Change B prose. The Thm 4.2 statement and proof read cleanly.
The proof now says "The homophonic allocation proposition gives the exact
identity ... and bounds the Simmons allocation ... by (|X|-1)/N, with the
constant |X|-1 tight ... This paper's addition is the cost reading" (703 to
715). The division of labor (their identity, our cost reading) is explicit and
well-phrased. The tight-constant parenthetical ("mass concentrated on one value,
the remaining |X|-1 values sitting just above the rounding boundary, attains
it") is accurate and readable.

## Change C prose. The dual-role Le Cam/Assouad footnote is well-written.
Footnote at 937 to 945 cleanly distinguishes the marginal Le Cam upper-bound
("accuracy <= 1/2 + delta/2; see the companion cipher maps paper") from the
compositional Assouad lower-bound ("a two-hypothesis argument cannot deliver
[a dimension-dependent rate]; the hypercube packing below is Assouad's lemma").
This is exactly the contrast the spine §4A.3 calls for. No stray "Le Cam's
two-point method" describes Thm 5.2.

## Notation. VERDICT: no new drift.
- Parameter tuple order `(eta, varepsilon, mu, delta)` is used at the hub-import
  (319, Def 3.1) and the spine-canonical sites. The prior round flagged C-6
  (mixed `(eta,eps,delta,mu)` ordering); current file uses
  `(\eta, \varepsilon, \mu, \delta)` at 110, 331, 1836 and elsewhere. The
  2026-06-03 edits did not reintroduce the old order. (Whether every single site
  matches the canonical order is a settled round-5 item; no 2026-06-03
  regression.)
- `U_{\mathrm{im}}` vs `U`: the two-step lift (image uniform, then ambient) is
  consistent in Thm 4.2 (691 to 700) and §6.4 (1610). No conflation.
- Orbit `\orbitF_F(c)` with `|X|` denominator: consistent at 818 and 1121.

## Carry-over prose items (rounds 1 to 5)
- P-5 (xi undefined at first abstract use, line 80 "Theta(|Y_1||Y_2|/xi^2)"):
  still present; xi is first given meaning at §4.3/§5 ("TV accuracy xi"). LOW,
  carry-over, optional.
- The §9 practical-depth paragraph (1717 to 1755) is dense but now closes the
  C2 gap; readability is a settled LOW.

## New prose issues introduced 2026-06-03
None at MEDIUM or above. One LOW suggestion (the §4 header clause above).
