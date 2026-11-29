# Literature / Family Context, Round 6 (2026-06-03)

External literature scouts were not run this round: round 6 is a
verification-focused cross-paper consistency check of a single edit batch, and
the relevant "literature" is the trapdoor-computing family plus the canonical
spine. External positioning (QIF: Smith 2009, Alvim et al. 2020; SSE: Bost-Fouque
2017, Demertzis et al. 2020; PPE inference: Naveed 2015, Islam 2012; homophonic:
Simmons 1979) was vetted in rounds 1 to 5 and is unchanged; no external novelty
threat has emerged and none of the 2026-06-03 edits touch the external framing.

## Family artifacts consulted (authoritative for this round)
- cipher-maps hub: `papers/cipher-maps/paper/cipher_maps.tex` (+ `.aux`). Owns
  Prop 4.1 (homophonic allocation), Rem 5.1 (delta-role deferral), Prop 5.1
  (Fannes bridge restatement, = M1), Thm 8.2 (coincidence oracle, = C2).
- algebraic: `papers/algebraic-cipher-types/paper/main.tex` (+ `.aux`). Owns
  Thm 4.2 (sum impossibility), Thm 5.3 (orbit confidentiality, entropy form),
  §5.5 (typed chains), Table 3 (FPR closed forms + validation).
- spine: `formalism/cipher-map-formalism.md`. §4A two-scale measures (M1, M2, C1,
  C2, C3), §8 Paper Map.

## Spine ownership backbone (formalism §4A.4, unchanged)
- M1 entropy ratio (marginal): Entropy Ratio Thm 3.1, cipher-maps Prop 5.1.
  Shared; this paper owns the bridge framing.
- M2 single-guess (marginal, Le Cam upper bound): cipher-maps §5.3. NOT this
  paper's; correctly not claimed.
- C1 orbit closure (active): algebraic. Cited, denominator now `|X|` matching
  spine §4A.2.
- C2 coincidence oracle (compositional): cipher-maps Thm 8.2. Cited at §9 (1751).
- C3 shared-variable joint recovery (compositional): Entropy Ratio Thms 5.1/5.2.
  This paper's headline. Owned correctly.

The single spine sentence remains the design rationale: delta buys marginal
confidentiality (M1, M2) and nothing at the compositional/active scale (C1, C2,
C3). The paper's two-scale frame is faithful to it.

## Two spine-staleness items surfaced this round (NOT defects in this paper)
The paper is now MORE current than the spine on two shared facts. Both are out of
this paper's edit scope; logged so the next cross-paper round fixes the spine.

1. Homophonic TV constant. Spine §Property-2 (line 99) still states
   `d_TV(Q,Uniform(im)) <= |X|/(2 sum_x K(x))`, the OLD constant that this
   round's Change B proves wrong (violated for |X|>=3) and replaces with the
   tight `(|X|-1)/N`. cipher-maps Prop 4.1 and this paper's Thm 4.2 now agree on
   `(|X|-1)/N`; the spine is the lone holdout. Recommend: update spine line 99 to
   the cipher-maps Prop 4.1 form.

2. Coincidence-oracle theorem number. Spine §4A.2 and §4A.4 name it "Theorem 8.1
   of the Cipher Maps paper"; the source `.aux` resolves
   `thm:coincidence-oracle` to Theorem 8.2. This paper's `[Thm.~8.2]` cite (1751)
   is correct; the spine number is stale. Recommend: update spine to Thm 8.2.

## Bottom line for the family
After the 2026-06-03 edits, this paper's interface to the hub (cipher-maps) is
consistent on every checked point: the six section/theorem cites resolve, the
homophonic constant matches Prop 4.1, the orbit denominator matches the spine
set form, the delta-role deferral matches Rem 5.1, and the coincidence-oracle
number matches the source. The only residual family inconsistencies are in the
spine, which trails both this paper and the hub on two constants/numbers.
