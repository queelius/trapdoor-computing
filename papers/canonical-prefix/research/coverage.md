# Corpus coverage and provenance

Snapshot and review date: 2026-10-13. This map records **representative coverage of all 48 structural families**, not a claim to have read or verified every file. See [machine-readable inventory](corpus.json) for exact paths, SHA-256 hashes, byte-duplicate groups, roots and reading records.

## October 15 incremental checkpoint

The [versioned provenance increment](exploration/provenance.md) rechecked all
1,344 source hashes: unchanged and none missing. It adds 18 version/metadata
records, 47 passage locators, four private Bernoulli readings, recovered public
entropy-map/blog versions, the moved thesis PDF, and three checksum-verified
Zenodo deposits. These extend selected reading, not the old file-level inventory
or a claim to read every alternate version. The previous DOI ambiguity is
resolved to CloudCom 2016 DOI `10.1109/CLOUDCOM.2016.0066`; the scope note's cached
Boolean-post modified date is corrected to July 8, 2026. Historical public-release
claims remain bounded by the available evidence.

## Inventory and version policy

The snapshot contains 1,344 selected files and 1,186 distinct byte contents. Its 102 duplicate groups account for 158 extra copies; 382 additional identical original/worktree mirrors were omitted. Revised text, PDFs, LaTeX sources and notebooks remain distinct unless their bytes match. Exact duplicates supply provenance links, not independent corroboration. Near-duplicate clustering and source/PDF equivalence were not inferred.

The worktree preserves an older branch snapshot while the original checkout contains reorganizations and extra source. In particular, the rekeying LaTeX source is read from the original checkout, and the legacy type-code and hash-paper families remain available in the worktree. This distinction is explicit in the records. New study outputs are outside this historical-source inventory.

## Reading coverage

Each row links to an audit with actual file/section ranges and limitations. “Full text” applies to the named manuscript or chapter, never every file in a directory. All 14 monograph chapters were read in full or in specified sections; chapter 7 was selective. No manuscript was rebuilt for this text-focused pass.

| Family | Files / distinct contents | Reading depth | Evidence |
| --- | ---: | --- | --- |
| `archive/algebraic-cipher-types-legacy` | 41 / 41 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/algebraic_cipher_types` | 68 / 68 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/algebraic_hashing` | 106 / 104 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/bernoulli_data_type` | 216 / 187 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/cipher_maps` | 16 / 15 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/cipher_trapdoor_sets` | 27 / 26 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/encrypted_boolean_search` | 76 / 65 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/encrypted_search_stream_entropy_maximization` | 28 / 26 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/known_plaintext_attack_time_series_analysis` | 64 / 64 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/overview` | 3 / 3 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/secure_index_boolean_search` | 11 / 11 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/secure_index_entropy_max` | 18 / 18 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `archive/secure_index_rank_ordered_search` | 9 / 9 | representative sections; exact ranges/full-text designations in audit | [2026-10-13-history](reviews/2026-10-13-history.md) |
| `code/cipher-maps-library` | 105 / 100 | realized_attack.py full; adaptation 1–235 | [2026-10-13-distribution](reviews/2026-10-13-distribution.md) |
| `code/finite-framework` | 36 / 36 | prior implementation/code reviews and executable unit/integration evidence | [VALIDATION](VALIDATION.md) |
| `formalism` | 4 / 4 | setting/properties, confidentiality/composition and selected consistency entries | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `foundation/README` | 1 / 1 | full text | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `foundation/bernoulli-model` | 1 / 1 | full text | [2026-10-13-foundations](reviews/2026-10-13-foundations.md) |
| `foundation/entropy-maps` | 1 / 1 | full text | [2026-10-13-distribution](reviews/2026-10-13-distribution.md) |
| `foundation/noisy-gates` | 1 / 1 | full text | [2026-10-13-foundations](reviews/2026-10-13-foundations.md) |
| `foundation/trapdoor-boolean-algebra` | 1 / 1 | full text | [2026-10-13-foundations](reviews/2026-10-13-foundations.md) |
| `monograph/ch01-opaque-encodings` | 1 / 1 | full text | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `monograph/ch02-what-it-is-not` | 1 / 1 | full text | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `monograph/ch03-cipher-maps` | 1 / 1 | full text | [2026-10-13-distribution](reviews/2026-10-13-distribution.md) |
| `monograph/ch04-four-properties` | 1 / 1 | full text | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `monograph/ch05-constructions-abstract` | 1 / 1 | full text | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `monograph/ch06-boolean-algebra` | 1 / 1 | full text | [2026-10-13-foundations](reviews/2026-10-13-foundations.md) |
| `monograph/ch07-algebraic-types` | 1 / 1 | selected sections (64–222) | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `monograph/ch08-orbit-closure` | 1 / 1 | full text | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `monograph/ch09-marginal-scale` | 1 / 1 | full text | [2026-10-13-distribution](reviews/2026-10-13-distribution.md) |
| `monograph/ch10-compositional-scale` | 1 / 1 | full text | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `monograph/ch11-hash-constructions` | 1 / 1 | full text | [2026-10-13-foundations](reviews/2026-10-13-foundations.md) |
| `monograph/ch12-gf2-retrieval` | 1 / 1 | full text | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `monograph/ch13-rekeying-closures-programs` | 1 / 1 | full text | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `monograph/ch14-open-problems` | 1 / 1 | full text | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `monograph/supporting-material` | 19 / 19 | selected supporting guidance and space appendix | [2026-10-13-foundations](reviews/2026-10-13-foundations.md) |
| `paper/adaptive-trapdoor` | 12 / 12 | full manuscript and five notes | [2026-10-13-distribution](reviews/2026-10-13-distribution.md) |
| `paper/algebraic-cipher-types` | 51 / 51 | lines 225–1225 | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `paper/algebraic_cipher_types` | 40 / 40 | README/datatype notes plus conditional/list sketches | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `paper/cipher-closures` | 15 / 15 | lines 194–979 | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `paper/cipher-maps` | 109 / 109 | acceptance, storage, granularity, coincidence, geometry and integer frontier sections | [2026-10-13-distribution](reviews/2026-10-13-distribution.md) |
| `paper/cipher-program-construction` | 8 / 8 | lines 170–625 | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `paper/cipher-rekeying` | 14 / 14 | 374–945 and selected related work; worktree PDF selected pages | [2026-10-13-types](reviews/2026-10-13-types.md) |
| `paper/cipher-security-model` | 5 / 5 | full manuscript | [2026-10-13-security](reviews/2026-10-13-security.md) |
| `paper/codec-controlled-retrieval` | 105 / 104 | span, balanced/graded, randomized encoding, construction notes and robustness claims | [theory-notes](theory-notes.md) |
| `paper/crypto-perf-hash` | 32 / 30 | full manuscript and bibliography | [2026-10-13-foundations](reviews/2026-10-13-foundations.md) |
| `paper/maximizing-confidentiality` | 83 / 83 | 40–1220, 1372–1653, 1783–2250 | [2026-10-13-distribution](reviews/2026-10-13-distribution.md) |
| `paper/trapdoor-paradigm` | 4 / 4 | full manuscript | [2026-10-13-security](reviews/2026-10-13-security.md) |

## Historical authorship and publication boundary

The [historical audit](reviews/2026-10-13-history.md) records selected nested Git commits from 2019–2023 and distinguishes original sketches from later 2026 interpretations. Git timestamps are local provenance evidence, not certified invention dates. The foundation README identifies public 2023–2024 blog precursors. Public thesis evidence gives **2015**, correcting a local 2014 label; the 2016 attack-forecasting paper is already published. The 2021 time-series manuscript has a publicly circulated revised version. The corpus therefore cannot be treated as uniformly unpublished.

The [source catalog](sources.json) distinguishes substantive selective paper inspection from title/abstract-only provenance checks and blocked fetches. Current searches include 2026 material, but no complete backward/forward citation search was performed. Priority and novelty remain unresolved unless explicitly narrowed in the claim ledger.

## Remaining reading and reproduction gaps

- Many alternate manuscript versions, archived PDFs, Mathematica/R notebooks, old PSI code and empirical tables remain unreviewed. The 48-family coverage does not erase these file-level gaps.
- The original nested Python library was inspected at the privacy-relevant experiment/interface boundary; its whole test suite was not rerun. Historical C++ sketches were not repaired or built.
- Native Ribbon query-law behavior, full construction-cost scaling and dataset experiments remain open. Finite exact studies establish only their stated models.
- Some primary PDFs could not be retrieved fully. Catalog entries say exactly what was inspected; missing search results are never counted as evidence of novelty.
- Original AGENTS.md, archives and manuscript sources remain preserved. [Preservation checkpoint](preservation.json) and source hashes support the final read-only comparison.

## Focused allocation follow-up, October 14

Two focused reading records were added without enlarging the historical corpus:
the original 2022 hash-map evaluator/archived builder and the pinned 33-line hash
primitive. Their exact provenance and practical mismatch are in the
[construction mapping](reviews/2026-10-14-allocation-construction-mapping.md).
The inventory still has 1,344 files and 48 structural families; it now retains
50 reading records. Every inventoried file remains unchanged. New experimental
outputs are outside this historical-source inventory.
