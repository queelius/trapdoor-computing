# Citation Verifier Report, Cipher Rekeying via Closures

**Date**: 2026-05-12
**Specialist**: citation-verifier
**Scope**: Bibliography integrity, cross-paper reference accuracy, missing citations.

## Summary

- **Bib entries**: 19
- **Cited in main.tex**: 10
- **Orphans**: 9
- **Cross-paper reference errors (sec/thm/example numbers)**: 4 confirmed wrong, 1 imprecise
- **Bibkey hygiene issues**: 1 (`boneh2017key` is a 2013 paper)
- **Missing UE / QIF citations**: yes (see literature-context)

## Citation inventory

### Cited

| Key | First use | Notes |
|---|---|---|
| abelson1996sicp | §1, line 54 | OK |
| ateniese2006improved | §1, line 177 | OK |
| blaze1998divertible | §10, line 1099 | OK |
| boneh2011functional | §10, line 1124 | OK |
| boneh2017key | §10, line 1135 | OK content; bibkey says 2017 but the entry is dated 2013. Confusing. |
| goldreich1996software | §10, line 1160 | OK |
| sabelfeld2003language | §10, line 1154 | OK |
| towell2026actypes | many places | See cross-paper accuracy below |
| towell2026cipher | many places | See cross-paper accuracy below |
| towell2026maxconf | §7.3, line 974 | OK |

### Orphans (in bib, not cited)

| Key | Why included? | Worth citing? |
|---|---|---|
| bellare1993random | Random oracle model | Optional. Could be cited at first mention of "random oracle." |
| cash2015leakage | Leakage attacks on searchable encryption | Yes, useful in §7 leakage discussion. |
| gentry2009fully | FHE | Yes, §7.4 mentions FHE explicitly ("require either fully homomorphic encryption"); should be cited there. |
| landin1964mechanical | Closures predate SICP | Optional historical reference. |
| maclane1978categories | Categories | Worth citing at the first invocation of "category" or "functor" in §2.3 or §4 (Def 4.1, the rekeying functor). |
| naveed2015inference | Inference attacks on PPE | Optional; complements cash2015leakage. |
| shannon1948mathematical | Shannon | Marginal. Could be cited at first H(X|V). |
| smith2009foundations | QIF foundations | **Yes**, state.md flags this. The chain bound is a QIF-style result; Smith's paper is the standard citation. |
| towell2026bernoulli | Bernoulli data types companion paper | Optional. Not strictly needed for the rekeying argument. |

## Cross-paper reference accuracy

I checked every `\cite[...]{towell2026actypes}` and `\cite[...]{towell2026cipher}` against the labels and section numbering in the respective papers' `.aux` files.

### towell2026actypes references

| Citation in rekeying | Resolves to | Status |
|---|---|---|
| `[Sec.~7.1]` (line 247) | §7.1 of actypes = "Cipher Boolean Type" | OK |
| `[Ex.~5.1]` (line 268, 337) | §5.4 Example 5.1 = "Boolean operations" | OK |
| `[Ex.~5.2]` (line 337) | §5.4 Example 5.2 = "Successor on a bounded type" | OK |
| `[Sec.~4.2]` (line 289) | §4.2 of actypes = "Product Types" | OK |
| `[Prop.~4.1]` (line 296) | §4.2 Prop 4.1 = "Product confidentiality trade-off" | OK |
| `[Thm.~5.3]` (lines 165, 340, 498, 811, 860) | §5.3 Thm 5.3 = "Confidentiality bound, entropy form" | OK |
| `[Sec.~5.5]` (line 348) | §5.5 of actypes = "Typed Composition Chains" | OK |
| `[Sec.~6.1]` (line 676) | §6.1 of actypes = "Expression-Tree Decomposition" | **Imprecise**: the rekeying paper cites this for "lookup table vs. on-the-fly trade-off." §6.1 is about cipher-program realization via expression trees, which discusses cut points (lookup-table style) vs. plain code. The reference is in the right neighborhood but not the precise location of the trade-off claim. Consider citing `[Sec.~6]` or `[§6.1, Cut-Point Structure]`. |
| `[Rem.~6.2]` (line 837) | rem:shared-vars is numbered **6.1**, not 6.2 | **WRONG**, confirmed via `.aux`: `\newlabel{rem:shared-vars}{{6.1}{13}...}`. |

### towell2026cipher references

| Citation in rekeying | Resolves to (per .aux) | Status |
|---|---|---|
| `[Def.~1.1]` (line 200) | def:cipher-map is numbered **Definition 3.1** in cipher-maps, per `.aux`: `\newlabel{def:cipher-map}{{3.1}{5}...}` | **WRONG**, should be `[Def.~3.1]{towell2026cipher}`. |
| `[Sec.~4]` (lines 213, 464) | §4 of cipher-maps = "Four Properties" | OK |
| `[Sec.~6]` (line 655) | §6 of cipher-maps = "The Batch Construction" | OK in spirit; §6 of cipher-maps contains the space analysis, so citation supports the "O(|X|) entries, same as a generic cipher map" claim. More precise: `[§6.1, Information-Theoretic Lower Bound]`. |
| `[Sec.~6.2]` (line 965) | §6.2 of cipher-maps = "Acceptance Predicates" | **WRONG**, cited as "multiple-representations machinery." Multiple representations is §4.2 in cipher-maps (sec:properties Def 4.2 "Representation uniformity"), or the encoding-granularity discussion in §8 (sec:uniformity). |
| `[Sec.~9]` (line 301) | §9 of cipher-maps = "Discussion" | **WRONG**, cited as "encoding-granularity principle." The principle is in §8 (sec:uniformity = "Representation Uniformity and Encoding Granularity"), specifically §8.1 (subsec:granularity = "The Encoding Granularity Principle"). |

## Detailed verification (showing my work)

I dumped the `.aux` files of both companion papers and matched each `\newlabel{...}{{<number>}{...}}` against the citations in `main.tex` of cipher-rekeying. The four `[Def.~1.1]`, `[Sec.~6.2]`, `[Sec.~9]`, `[Rem.~6.2]` discrepancies are unambiguous.

The cipher-maps paper appears to have undergone restructuring (e.g., the "Definition 1.1" in cipher_maps.tex from a previous version became "Definition 3.1" in the current version after Section 1 → §2/3 splitting). The rekeying paper's citations were not updated to match.

## Severity by finding

| Finding | Severity | Confidence |
|---|---|---|
| Wrong: `[Def.~1.1]{towell2026cipher}` should be `[Def.~3.1]` | Major | High |
| Wrong: `[Sec.~6.2]{towell2026cipher}` for multiple representations; should be `[Sec.~4.2]` or `[Sec.~8.1]` | Major | High |
| Wrong: `[Sec.~9]{towell2026cipher}` for encoding granularity; should be `[Sec.~8]` or `[Sec.~8.1]` | Major | High |
| Wrong: `[Rem.~6.2]{towell2026actypes}` for shared-variable correlation; should be `[Rem.~6.1]` | Major | High |
| Bibkey `boneh2017key` for a 2013 paper | Minor | High |
| Orphan `smith2009foundations` should be cited in §7.2 | Major | High |
| Orphan `gentry2009fully` should be cited in §7.4 ("fully homomorphic encryption" is mentioned) | Minor | High |
| Orphan `maclane1978categories` should be cited at §2.3 or Def 4.1 (functor) | Minor | High |
| Imprecise: `[Sec.~6.1]{towell2026actypes}` for lookup table trade-off | Minor | Medium |
| Missing UE citations (Everspaugh 2017, Lehmann-Tackmann 2018, Klooß 2019) | Major | High |

## Suggested fixes (literal)

In `main.tex`:

1. Line 200: `\cite[Def.~1.1]{towell2026cipher}` to `\cite[Def.~3.1]{towell2026cipher}`.
2. Line 301: `\cite[Sec.~9]{towell2026cipher}` to `\cite[Sec.~8.1]{towell2026cipher}`.
3. Line 837: `\cite[Rem.~6.2]{towell2026actypes}` to `\cite[Rem.~6.1]{towell2026actypes}`.
4. Line 965: `\cite[Sec.~6.2]{towell2026cipher}` to `\cite[Sec.~4.2]{towell2026cipher}` or `\cite[Sec.~8.1]{towell2026cipher}` depending on intent. (For "multiple-representations machinery," §4.2 defines Property 2; §8.1 is the encoding granularity. Either could fit; §8.1 is more on-point for the cross-pair correlation discussion.)
5. Add `\cite{smith2009foundations}` before or after Thm 7.2 (line 842), to attribute the QIF foundation of the chain bound.
6. Add `\cite{gentry2009fully}` at line 913 ("fully homomorphic encryption (with its computational overhead)").
7. Add `\cite{maclane1978categories}` at first invocation of "functor" or "natural transformation" (line 530 in Def 4.1, or §2.3 line 354).
8. Consider citing `\cite{cash2015leakage}` and/or `\cite{naveed2015inference}` in §7.1 (rem:leakage-shape) for the inference-attack precedent.
9. Add references to updatable encryption: Everspaugh et al. 2017 ("Key rotation for authenticated encryption", CRYPTO 2017), Lehmann-Tackmann 2018 ("Updatable encryption with post-compromise security", EUROCRYPT 2018), Klooß-Lehmann-Rupp 2019 ("(R)CCA secure updatable encryption with integrity protection", EUROCRYPT 2019). Insert in §10 (Related Work) as a new paragraph between "Proxy re-encryption" and "Functional encryption."
10. Rename bibkey `boneh2017key` to `boneh2013kh` or similar. Update the one citation in §10.

## Summary by severity

- **Critical**: None.
- **Major**: 5 (4 wrong cross-paper refs; 1 missing UE coverage).
- **Minor**: 5 (bibkey hygiene; 4 orphans worth citing).
- **Suggestions**: Several stylistic citations (Shannon, Bellare-Rogaway, Landin) that are non-essential.

## Cross-verification needed

The literature-scout findings about updatable encryption support adding the missing UE citations. Confirm with novelty-assessor whether UE rises to "major" (a published reviewer will note the gap) or "minor" (defensible to omit because the paper is information-theoretic, UE is computational).
