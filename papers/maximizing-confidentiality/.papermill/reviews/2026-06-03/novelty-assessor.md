# Novelty Assessor, Round 6 (2026-06-03)

Scope: did the 2026-06-03 attribution reframe (Change A) and the Thm 4.2 fix
(Change B) alter the paper's contribution claims, for better or worse?

## Change A: attribution reframe. VERDICT: a net improvement in honesty,
## no novelty lost.

The prior framing ("we analyze two constructions; a third is inherited")
implied noise injection and multiplicity were this paper's constructions. They
are not: cipher-maps Rem 5.1 (Remark 5.1, verified) names all three
delta-reduction mechanisms and defers their cost analysis to this paper. The
reframe makes the ownership boundary match the spine Paper Map (formalism §8),
which assigns to the Entropy Ratio paper "The three levers (noise injection,
multiplicity, granularity) as delta-reduction with costs."

What the paper now claims as its own, and the claims are all defensible:
1. The compositional pair (Thms 5.1 + 5.2), Measure C3, the headline. Unchanged,
   correct, and the minimax lower bound (Assouad) earns the
   "information-theoretically optimal rate" framing. This is the genuine novelty
   and it is untouched by the reframe.
2. The Fannes bridge (Thm 3.1), Measure M1 (shared with cipher-maps Prop 5.1).
   Claimed as a bridge/connection, not as the inequality itself. Honest.
3. The cost analysis of the three levers, with the noise Fisher-dilution rho^2
   (Thm 4.1) singled out as "the one new mechanism-level result." This is the
   right level of claim: the constructions are inherited, the cost reading is
   the contribution, and exactly one mechanism-level theorem (Fisher dilution)
   is new.

The reframe is the safe direction of error if it errs at all: it under-claims
(credits the framework for the constructions) rather than over-claims. A referee
reading the family side by side will find the boundary now matches the hub. No
contribution was accidentally weakened: the two things this paper genuinely owns
(C3 compositional pair, the Fannes bridge) are still front and center in the
abstract, intro, contributions, and conclusion.

## Change B: the Thm 4.2 fix slightly strengthens the novelty story.

By citing cipher-maps Prop 4.1 for the homophonic identity and claiming only the
"cost reading" (space/delta trade-off), the paper stops re-proving an inherited
result (and stops doing so with a wrong constant). This sharpens the division of
labor: the identity is the framework's, the cost-attached-lever reading is this
paper's. It removes a latent over-claim (the prior Thm 4.2 re-proved Prop 4.1
without citing it). Net: cleaner ownership, no novelty inflation.

## Contribution-count integrity
Four contributions, unchanged in number (211 to 254):
1. Compositional leakage at the optimal rate (main result). Intact.
2. Fannes bridge. Intact.
3. Cost analysis of the framework's delta-reduction levers. Retitled from a
   construction-claim to a cost-analysis-claim. This is the only changed item
   and the change is honest.
4. Practical measurement and validation. Intact.

The retitle of item 3 does not collapse it into nothing: cost analysis of three
inherited levers plus one new mechanism result (Fisher dilution) is a real,
citable contribution, and it is what the hub explicitly deferred. No
contribution is now empty or redundant with cipher-maps.

## Carry-over novelty items (rounds 1 to 5), status unchanged
- N-2 (§9 should cross-reference Measure C2, the coincidence oracle): RESOLVED.
  §9 now cites `[Thm.~8.2]{towell2026cipher}` for the multi-instance coincidence
  oracle at lines 1748 to 1755 ("A third budget applies when a program reuses
  the same primitive..."). The prior round's completeness gap is closed.
- N-3 (soften "complete framework"): the conclusion (1858) still says "a
  complete framework for designing, measuring, and improving confidentiality."
  With the C2 cross-reference now present (1751), the claim is better supported
  than in round 5; LOW, optional, carry-over.

## New novelty risks introduced 2026-06-03
None. No new claim of priority over the family, no demotion of a genuine
contribution, no inflation of an inherited result.
