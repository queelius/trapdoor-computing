# Logic Checker, Round 6 (2026-06-03)

Scope: verify the 2026-06-03 edit batch (Changes A to D) is logically correct
and regression-free. Settled findings from rounds 1 to 5 not re-litigated.

## Change B (Thm 4.2 multiplicity correctness fix). VERDICT: CORRECT

This is the round's most important check. Three independent confirmations.

### (a) cipher-maps Prop 4.1 states what Thm 4.2 now cites
`cipher_maps.tex` lines 535 to 587 (`prop:homophonic`, resolves to Proposition
4.1 per `cipher_maps.aux:81`). The proposition states, for injective `enc` with
`N = sum_x K(x)` and `A(x) = K(x)/N`:
- exact identity `TV(Q, Uniform(im(enc))) = (1/2) sum_x |D(x) - K(x)/N| = TV(D,A)`;
- for the Simmons allocation `K(x) = ceil(c D(x))`: `TV(Q, Uniform(im(enc))) < (|X|-1)/N`;
- the constant `|X|-1` is claimed tight ("distributions concentrating mass on one
  value while the other |X|-1 values sit just above the rounding boundary
  approach it").

The proof (lines 554 to 587) is rigorous: it writes `K(x) = c D(x) + r(x)` with
`r(x) in [0,1)`, shows the deviations `r(x) - R D(x)` sum to zero (so the
positive-part set `P` is a proper subset, `|P| <= |X|-1`), and bounds
`TV <= (1/N) sum_{x in P} r(x) < |P|/N <= (|X|-1)/N`. Sound.

### (b) The OLD `|X|/(2N)` constant was genuinely VIOLATED
Recomputed numerically. Build a Simmons allocation `K(x)=ceil(c D(x))` on a
concentrated `D` (one heavy value, tail just above the rounding boundary) and
compare the realized `TV(Q,U_im) = (1/2) sum|D(x)-K(x)/N|` against both constants:

| |X| | realized worst TV | old `|X|/(2N)` | new `(|X|-1)/N` | old violated? | new holds? |
|----|------|------|------|------|------|------|
| 2  | 0.323 | 0.333 | 0.333 | no | yes |
| 3  | 0.390 | 0.300 | 0.400 | YES | yes |
| 5  | 0.434 | 0.278 | 0.444 | YES | yes |
| 10 | 0.464 | 0.263 | 0.474 | YES | yes |

For `|X| >= 3` the realized TV exceeds the old `|X|/(2N)` bound. The old bound
was a genuine error: it under-stated the worst case by conflating the
per-element rounding error `|K(x)-cD(x)| < 1` with the TV deviation
`|D(x)-K(x)/N|`. The new `(|X|-1)/N` holds in every case and is approached,
confirming tightness. The fix is a correctness fix, not a cosmetic reattribution.

### (c) Our Thm 4.2 now states `(|X|-1)/N`, cites Prop 4.1, no flawed aggregation
- Statement (main.tex 691 to 700): `TV(Q,U_im) = TV(D, K/N) < (|X|-1)/N <= (|X|-1)/c`,
  with `cite[Prop.~4.1]{towell2026cipher}` and "the constant |X|-1 is tight."
- Proof (703 to 718): cites Prop 4.1 for the exact identity and the `(|X|-1)/N`
  bound; this paper's stated addition is the cost reading (`N = sum K` slots,
  linear space/delta trade-off) plus the `O(N/2^n)` image-to-`B^n` lift. The old
  `|X|/(2N)` aggregation step is entirely gone.
- Purge check: `grep` for `|X|/2`, `/(2N)`, `2 sum`, `{2N}`, `|X|/(2` across the
  whole file gives zero hits. The old constant does not survive anywhere.

### (d) Nothing downstream depends on the old constant
- Example 4.1 (Zipf, 729 to 746): quotes no TV constant; its `e` values come
  from entropy (`H(D)`, `H(Q)`). Independent recompute: `H_m=9.788` (exact),
  `H(D)=9.532` ("9.55", accepted rev2), `H*=13.288` ("13.29"), baseline
  `e=0.717` ("0.72"). `K(x_i)`: `K1=100, K2=50, K100=1`; `sum top-100 =
  100*H_100 = 518.7` ("approx 519", the no-ceil approximation accepted in rev2;
  exact ceil-sum is 573). None of these touch `(|X|-1)/N`.
- Table 4 case study (1638 to 1657): caption says "analytical, computed from the
  Zipf entropy, the mixture-entropy formula in Thm 4.1, and the homophonic
  construction in Example 4.1." e-values 0.72, 0.87, 0.88, 0.98 are entropy-based,
  not TV-constant-based. Unaffected by the fix. Confirmed.
- §6.4 newsgroups (1585 to 1628), §6.5 finite-sample (1233 to 1286): report
  `TV(Q,U_im)` measured empirically and the Glivenko-Cantelli sampling bound
  `O(sqrt(|im|/N))`; neither uses the analytical homophonic constant. Unaffected.

Change B is correct, correctly attributed, and the old constant is fully purged.

## Change A (attribution reframe). VERDICT: HONEST AND CONSISTENT

- cipher-maps Rem 5.1 (`cipher_maps.tex` 850 to 860, resolves to Remark 5.1)
  does name the three delta-reduction mechanisms (noise injection, multiple
  representations `K(x)>1`, joint encoding granularity) and does defer their
  cost: "each with explicit costs analyzed in the companion work ... the others
  are out of scope for this paper." The reframe's motivation is faithful.
- The four surfaces agree (abstract 70 to 73; §1 148 to 177; contribution item 3
  237 to 247; conclusion 1829 to 1836): all three are the framework's
  constructions; this paper owns the cost analysis; the noise Fisher-dilution
  (Thm 4.1) is singled out as "the one new mechanism-level result." No surface
  claims multiplicity (Thm 4.2) as a novel construction.
- No contradiction with "three": §4 still has three subsections (Noise Injection,
  Multiple Representations, Encoding Granularity). The phrase "two of the levers"
  appears only where the case study demonstrates two (1632, 1640); §9's
  design-tool paragraph says "the framework's three levers" (1679). Coherent.
- No legitimate contribution weakened: the Fannes bridge (Thm 3.1) and the
  compositional pair (Thms 5.1/5.2) remain claimed as this paper's; only the
  marginal-construction framing moved from "two constructions of ours + one
  inherited" to "cost analysis of three inherited constructions, one new
  mechanism result." This is the safe direction (under-claims rather than
  over-claims) and matches the spine Paper Map (formalism §8: Entropy Ratio owns
  "The three levers ... as delta-reduction with costs").

## Change C (Assouad rename + factor-2). VERDICT: INTACT AND CORRECT

- Only "Assouad's lemma" describes Thm 5.2 (lines 81, 187, 221, 936, 945, 958,
  1817). The single "two-point method (Le Cam)" at line 938 is the deliberate
  dual-role footnote contrasting the marginal Le Cam upper-bound (cipher-maps M2)
  with this compositional Assouad lower-bound. Correct per spine §4A.3.
- Pairwise TV `(2 eps/m) d_H` (line 957): verified numerically exact. Two
  hypotheses at Hamming distance 1 give TV `= 0.025 = 2(0.1)/8` for
  `m=8, eps=0.1`. The earlier `(eps/m)` was off by 2; now fixed.
- KL-per-coordinate `O(eps^2/m)` (line 960): the realized KL between adjacent
  hypotheses is a bounded multiple of `eps^2/m` (ratio about 5.8 here),
  consistent with the big-O. The `2^{m/2}` hypercube packing is genuinely
  Assouad, not Le Cam two-point; the `Theta(|Y1||Y2|/xi^2)` rate is the correct
  Assouad conclusion. Sound.

## Change D (six cross-paper cites + orbit denominator). VERDICT: INTACT

- All six cites resolve (confirmed against companion `.aux`): FPR `[Sec.~7.4]`
  (201/846/1050); granularity `[Sec.~8]` (176/757) and `[Prop.~8.1]` (764);
  comp-leakage `[Sec.~8.2]` (857/995); sum-impossibility `[Thm.~4.2]{algebraic}`
  (797); typed-chains `[Sec.~5.5]{algebraic}` (1129). Zero stale pre-fix cites.
- Orbit set form (818, 1121) uses denominator `|X|`, matching spine §4A.2
  (`conf_F(c) >= 1 - |orbit_F(c)|/|X|`). The `2^n` denominator is purged from
  this paper. Correctly labeled as the set form derived from algebraic Thm 5.3's
  entropy form (`thm:confidentiality-bound`=5.3, entropy form only, confirmed in
  `algebraic/main.tex`; the set form lives in the spine, which this paper now
  cites by labelling it "the normalized set form").
- FPR result is a Proposition citing both cipher-maps §7.4 (framing) and
  algebraic Table 3 (closed forms + validation). Correct.

## New issues introduced 2026-06-03

None at CRITICAL/HIGH. One LOW observation:

- L-1 (LOW, spine staleness, out of this paper's scope but worth flagging to the
  author). The spine `cipher-map-formalism.md` line 99 still states the
  homophonic bound as `d_TV(Q,Uniform(im)) <= |X|/(2 sum_x K(x))`, the OLD,
  now-disproven constant. cipher-maps Prop 4.1 and this paper's Thm 4.2 both now
  carry the correct `(|X|-1)/N`. The spine is the only family artifact left on
  the wrong constant. This is not a defect in this paper (this paper is now
  correct and consistent with the hub), but the author should fix the spine to
  match, or the next cross-paper round will re-flag it. Out of scope here per the
  task's "companion papers' own internal issues" exclusion, but the spine is
  declared authoritative on shared definitions, so the discrepancy is logged.

## Regression check on settled logic findings
- Thm 3.1 part (3) Fannes (linear, not Pinsker quadratic): intact (501 to 536).
- Thm 4.2 homophonic `K(x) prop D(x)` (not `1/D(x)`): intact; `1/D(x)` appears
  only as the Zipf law `D prop 1/i` (732) and the cautionary contrast (1664).
- AND noise-floor reframing (Table 2 / §6.2): intact, not "fixed" to zero.
- H* two-normalizer disambiguation (Rem 3.2, `rem:hstar`, 539 to 554): intact.
