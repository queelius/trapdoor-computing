# Methodology Auditor, Round 6 (2026-06-03)

Scope: confirm the 2026-06-03 edits did not disturb the empirical tables/figures
or their parameter provenance, and that the Thm 4.2 fix leaves the analytical
case study sound.

## Change B impact on empirics. VERDICT: zero impact, confirmed.

The fixed constant `(|X|-1)/N` is an analytical worst-case TV bound. It is never
plotted, never tabulated, and never fed into a reported number:
- Table 4 (case study, analytical) computes e from the Zipf entropy and the
  mixture-entropy formula (Thm 4.1), and the homophonic construction of Example
  4.1. Independently recomputed: baseline e=0.717 -> "0.72"; combined -> 0.98.
  The TV constant does not enter. The caption (1640 to 1644) correctly names its
  sources as Thm 4.1 and Example 4.1, not Thm 4.2's bound.
- §6.4 (newsgroups homophonic) and §6.5 (finite-sample) report empirically
  measured `TV(Q,U_im)` and the Glivenko-Cantelli sampling law
  `O(sqrt(|im|/N))`. Neither uses the analytical homophonic constant. The
  finite-sample fit `delta_hat - delta approx 0.4 sqrt(|im|/N)` (1267) is an
  empirical slope, independent of the worst-case constant.

So the constant fix is purely a statement-level correctness repair with no
downstream numeric consequence. This is the cleanest possible kind of fix.

## Reproducibility block. VERDICT: intact.
Lines 1428 to 1447: Tables 1 to 3 and Figs 4 to 6 from the cipher-maps library
(`experiment_paper_tables.py`, `finite_sample.py`, `newsgroups_homophonic.py`,
`compression_validation.py`), n=5 seeds, 20NG corpus from scikit-learn,
sub-five-minute runtime. Table 4 analytical. Unchanged from round 5; consistent.

## §6.5 compression-validation panel labels. VERDICT: prior-round fix landed.
The round-5 finding M-MED-1 (noise mixture mislabeled "right panel" in body vs
"Centre" in caption) is resolved. Caption now: Left=Markov, Centre=Zipf+filler
mixture, Right=20NG (1306 to 1316). Body paragraph headers match exactly:
"Markov auto-correlation (left panel)" (1325), "Noise mixture (centre panel)"
(1337), "Real corpus (right panel)" (1350). The rho=1 byte-alignment confound is
scoped honestly in the body ("Bias grows monotonically with rho because i.i.d.
Zipf queries have no temporal structure ... in the pure-Zipf regime gzip
degenerates into a byte-level Huffman coder", 1343 to 1348; hat H=11.72 vs
predicted 9.53 stated at 1342 to 1343). No regression.

## Tables 1 to 3. VERDICT: unchanged, internally consistent.
- Table 1 (Boolean search): AND FP counts 233 -> 43 -> 15 monotone, consistent
  with the FPR theory. Recalls 1.0 except OR-style, explained in caption.
- Table 2 (FPR compounding): OR matches `1-(1-p_T)^k` (ratios 0.90 to 1.02);
  AND noise floor at approx 4e-3 for k>=3. The "defender's confidentiality
  budget" reframing of the AND floor (1536 to 1539, 1727 to 1730) is intact and
  must not be "fixed" to zero. Confirmed not touched.
- Table 3 (granularity): bits/elem 37.0 (root) vs approx 7.5 (leaf/intermediate),
  exposed-count asymmetry (1 vs 7) carries the spectrum. Unchanged.

Note: the conclusion (1850 to 1851) states the granularity spectrum runs "from
33.5 bits/element (root ...) to 112.9 bits/element (leaf ...)", which is the
*total exposed* reading (7 x slot table) rather than the *per-cipher-map* 37.0 /
7.5 of Table 3. This is the same dual reading the body explains at 1568 to 1580
(per-map bits/elem vs total exposed = bits/elem x exposed). The two numbers are
reconcilable (leaf per-map approx 16 x 7 approx 112.9 total exposed), and this
is a settled round-1-to-5 presentation, not a 2026-06-03 change. Flagging only
for completeness; no action.

## Thm 5.1 / 5.2 empirical status. VERDICT: unchanged, acceptable for a theory
## venue.
The compositional pair remains analytically argued, not empirically validated;
the paper acknowledges this scoping. Unchanged from round 5. No new methodology
claim was attached on 2026-06-03.

## New methodology issues introduced 2026-06-03
None. No table, figure, parameter, or seed count changed.
