# Citation Verifier, Round 6 (2026-06-03)

Scope: re-confirm the six 2026-06-02 cross-paper citation fixes (Change D) still
resolve to the correct companion labels, and that Changes A and B added correct
new cites. Evidence base: companion `.aux` `\newlabel` entries.

## Change D: six cross-paper cites. VERDICT: all resolve, zero stale.

| Site(s) in main.tex | Cite | Resolves to | `.aux` evidence |
|---|---|---|---|
| 201, 846, 1050 | `[Sec.~7.4]{towell2026cipher}` (FPR) | cipher-maps §7.4 (gate errors under §7 Composition) | `sec:composition=7` (cipher_maps.aux:192) |
| 176, 757 | `[Sec.~8]{towell2026cipher}` (granularity) | cipher-maps §8 | `sec:uniformity=8` (cipher_maps.aux:209) |
| 764 | `[Prop.~8.1]{towell2026cipher}` (granularity spectrum) | cipher-maps Prop 8.1 | `prop:granularity=8.1` (cipher_maps.aux:214) |
| 857, 995 | `[Sec.~8.2]{towell2026cipher}` (comp leakage) | cipher-maps §8.2 | `subsec:comp-leakage=8.2` (cipher_maps.aux:218) |
| 797 | `[Thm.~4.2]{towell2026algebraic}` (sum impossibility) | algebraic Thm 4.2 | `thm:sum-impossibility=4.2` (algebraic main.aux:66) |
| 1129 | `[Sec.~5.5]{towell2026algebraic}` (typed chains) | algebraic §5.5 | `sec:typed-chains=5.5` (algebraic main.aux:133) |

Grep for the old/stale forms (`[Sec.~9]{cipher}`, `[Sec.~9.2]{cipher}`,
`[Prop.~9.1]{cipher}`, `[Thm.~4.1]{algebraic}`, `[Sec.~5.4]{algebraic}`) gives
zero hits. The round-5 citation drift is fully cleared.

## Change B: new cite to cipher-maps Prop 4.1. VERDICT: correct.
Thm 4.2 statement (690) and proof (708) cite `[Prop.~4.1]{towell2026cipher}`,
which resolves to `prop:homophonic=4.1` (cipher_maps.aux:81), the Homophonic
allocation proposition. The cited proposition states exactly the identity
`TV(Q,U_im)=TV(D,K/N)` and the bound `(|X|-1)/N` that the paper quotes. Accurate
attribution.

## Change A: cites to Rem 5.1 and Prop 4.1. VERDICT: correct.
- `[Rem.~5.1]{towell2026cipher}` (lines 151, 240): resolves to
  `rem:delta-role=5.1` (cipher_maps.aux:123), the remark that names the three
  mechanisms and defers their cost analysis. The paper's claim "names them and
  explicitly defers their cost analysis to this companion work" is a faithful
  paraphrase of that remark's text ("Three mechanisms reduce delta, each with
  explicit costs analyzed in the companion work ... the others are out of scope
  for this paper").
- `[Prop.~4.1]{towell2026cipher}` (lines 169, 245): same as Change B, correct.

## FPR Proposition double-cite. VERDICT: correct.
`thm:fpr-compounding` (now `\begin{proposition}`, 1038 to 1054) cites both
`[Sec.~7.4]{towell2026cipher}` (gate-type framing) and
`[Table~3]{towell2026algebraic}` (closed forms + empirical validation). algebraic
Table 3 resolves to `tab:fpr-compounding=3` (algebraic main.aux:209), captioned
"FPR through Boolean chains". Both cites accurate; the result is correctly framed
as elementary with the closed forms validated in the algebraic paper.

## Coincidence-oracle cite (line 1751). VERDICT: this paper is CORRECT; the spine
## is stale.
This paper cites the multi-instance coincidence oracle as
`[Thm.~8.2]{towell2026cipher}` (line 1751). Resolved against the source `.aux`:
`thm:coincidence-oracle` is Theorem 8.2 in cipher-maps (`cipher_maps.aux:225`:
`{{8.2}{23}{Coincidence-oracle accuracy}{theorem.145}}`; the source `.tex`
confirms `\begin{theorem}[Coincidence-oracle accuracy] \label{thm:coincidence-oracle}`
at lines 1827 to 1828, inside §8.3 "Multi-Instance Composition Leakage"). So this
paper's `[Thm.~8.2]` is the correct number. Do NOT change it.

The discrepancy is in the spine: `cipher-map-formalism.md` §4A.2 and §4A.4 both
name this result "Theorem 8.1 of the Cipher Maps paper" (Measure C2). The spine
has the wrong number; the paper is right. Logged as a spine-staleness item (see
format-validator and the review's spine-drift note); out of this paper's edit
scope but flagged so the next cross-paper round fixes the spine, not the paper.

## Other cross-paper cites (re-spot-checked, unchanged from round 5)
- `[Def.~3.1]{cipher}` (319) -> `def:cipher-map=3.1` (cipher_maps.aux:62). OK.
- `[Sec.~4]`, `[Thm.~6.1]`, `[Sec.~5]`, `[Sec.~6.2]` into cipher-maps: unchanged
  from round 5's "do not change" list. OK.
- `[Thm.~5.3]{algebraic}` (813, 1734) -> `thm:confidentiality-bound=5.3`
  (algebraic main.aux:117), entropy form. OK; the set form is correctly
  attributed to the spine wording, not to Thm 5.3's literal statement.

## Bibliography
No `.bib` changes on 2026-06-03; the round-5 trim to 15 entries holds. Build
reports zero undefined citations.

## New citation issues introduced 2026-06-03
None. All 2026-06-03 cites (Prop 4.1, Rem 5.1) are accurate. The one number
worth a second look (coincidence oracle 8.2) is correct in this paper; the error
is in the spine.
