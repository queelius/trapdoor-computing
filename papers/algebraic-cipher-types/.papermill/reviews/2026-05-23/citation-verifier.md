# Citation Verifier Report

**Date**: 2026-05-23
**Reviewer role**: Citation accuracy, missing references, bibliography integrity.

## Summary

Bibliography contains 21 entries. All cited in the body. Three are unpublished self-citations marked "Manuscript in preparation" (towell2026cipher cited 16 times, towell2026bernoulli 4 times, towell2026maxconf 1 time). The bibliography file has no dead entries; every citation key resolves; no multiply-defined keys. The bibliography is balanced for the paper's scope.

## Findings

### MAJ-1 (CARRY-FORWARD). Three unpublished self-citations are load-bearing.

- **Location**: references.bib lines 1-20.
- **Quoted text**:
  ```
  @misc{towell2026cipher, ..., note={Manuscript in preparation}}
  @misc{towell2026bernoulli, ..., note={Manuscript in preparation}}
  @misc{towell2026maxconf, ..., note={Manuscript in preparation}}
  ```
- **Problem**: Per the 2026-04-30 review, towell2026cipher is the load-bearing preliminary (Definition 3.1 lifted in §3, Property 4 composition, Section 6 and 9 references). With 16 citation sites and no public verifiability, any external reviewer will object. towell2026bernoulli is cited at 4 sites including the headline "Bernoulli error model" framing in §3. towell2026maxconf is cited once and is the weakest concern.
- **Suggestion**: Post `towell2026cipher` to arXiv or IACR ePrint before submission, then update its bib entry from `@misc` to `@unpublished` with an arXiv ID or to a proper preprint reference. Ideal: post both `towell2026cipher` and `towell2026bernoulli`. Third self-cite (`towell2026maxconf`) is lower priority.
- **Severity**: Major (external blocker for any venue submission).

### MIN-1 (NEW). Missing engagement with cryptographic type systems literature.

- **Locations**: §2 Related Work (lines 154-222).
- **Problem**: The paper discusses information-flow type systems (Sabelfeld-Myers 2003) and functional encryption (Boneh-Sahai-Waters 2011) but does not engage with the cryptographic-type-systems line directly relevant to the cipher-types framing:
  - Vaughan and Zdancewic, "A Cryptographic Decentralized Label Model for Information Flow Control" (CSF 2007)
  - Fournet and Rezk, "Cryptographically sound implementations for typed information-flow security" (POPL 2008)
  - Mitchell, Mitchell, and Scedrov, "A linguistic characterization of bounded oracle computation" (1998)
  These would strengthen the §2 Related Work for a PLAS audience, where the conference DNA is the intersection of programming languages and security.
- **Suggestion**: Add a paragraph in §2 titled "Cryptographic type systems" with one or two references and a one-sentence differentiation per reference.
- **Severity**: Minor.

### MIN-2 (NEW). Cipher-maps implementation library is not cited as software.

- **Locations**: §7.3 line 1393 mentions "(cipher-maps, Python with PHF backend via phobic)" without a citation.
- **Problem**: The empirical results depend on a specific Python library that lives in the sibling repo `src/cipher-maps/`. The paper does not cite the library as software. For reproducibility this should appear in the bibliography (with a URL or DOI to the library, even if pre-publication).
- **Suggestion**: Add a `@software` or `@misc` entry for the cipher-maps library with the GitHub URL and a release tag or commit hash. Cite it at the first mention in §7.3.
- **Severity**: Minor.

### MIN-3 (NEW). Compositional Bloom filter / cascade literature would strengthen Table 2 discussion.

- **Location**: §7.3, paragraph at lines 1480-1497 (structural explanation for AND/OR asymmetry).
- **Problem**: The structural explanation (deterministic cipher map composed with itself breaks Bernoulli independence) is conceptually analogous to known FPR-cascade pitfalls in the Bloom filter literature:
  - Bose et al. (2008), "On the false-positive rate of Bloom filters"
  - Putze, Sanders, Singler (2007), "Cache-, hash-, and space-efficient Bloom filters" (discusses cascaded filter behavior)
  - Naor and Yogev (2015), "Bloom filters in adversarial environments"
- **Suggestion**: Cite one of these in the structural-explanation paragraph with a one-sentence "this resembles the known cascade-FPR phenomenon in adversarial Bloom filters but specialized to cipher Boolean composition".
- **Severity**: Minor.

### Confirmed good

- All 21 bib entries are cited in the body. No dead entries.
- All cited keys resolve (`bibtex main` produces no warnings about missing entries).
- The bibliography style (plainnat with `[numbers,square]` natbib option) is consistent with article-class submission.
- Pages, years, authors all appear correct for the cited papers (no surface inconsistencies). 
- The SSE leakage-attack line (Curtmola, Islam, Cash, Grubbs, Naveed) is well-represented.

## Recommendation

The bibliography is in reasonable shape for an article-class technical report submission to arXiv or IACR ePrint. For PLAS or any peer-reviewed venue, posting the three self-citations is the most critical fix; the other three minor additions would strengthen the related-work coverage.
