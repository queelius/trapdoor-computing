# Provenance amendment: grouped output labels

This supplements the frozen [corpus audit](../exploration/provenance.md) and
its catalog. It does not revise the earlier manuscripts or certify first
public disclosure. The relevant material was selected because the active
question concerns multiple prefixes for one semantic value; no broad corpus
recrawl was necessary for this finite cycle.

## Earlier author work

Alexander Richard Towell's *Entropy Maps*, in public Git commit
`7fb8d42f84f8c513a55ac20a53f3fc9d964b3bfa`, blob
`1c13b36ab9fc4c09034a68ee6e273b728ef957b5`, already contains:

- Lines 19–42: multiple acceptance prefixes per output and their summed
  uniform-hash probability.
- Lines 44–95: a two-label membership example with asymmetric loss.
- Lines 258–285: global and bucketed hash-seed searches with mapping constraints.

The selected passages were reread. A fresh unauthenticated fetch of the
[pinned raw source](https://raw.githubusercontent.com/queelius/bernoulli_data_type/7fb8d42f84f8c513a55ac20a53f3fc9d964b3bfa/entropy-maps-paper/entropy-map.Rmd)
on 15 October 2026 returned the exact saved SHA-256
`2910c8f2bac5d143069c99392ecc41290191a1d51cefbc8e7775a206b46959c0`;
see [refresh evidence](sources/provenance/refresh.json).

The commit is dated 19 February 2024. Frontmatter says 17 June 2021 and the
blog displays 18 February 2024; those dates remain distinct claims. Current
public retrievability does not establish the first push or first disclosure.
The draft's unqualified Shannon-cost equality is not used as a premise.

## Established external ideas

Homophonic coding and DDG sampling already use repeated output labels and
optimize probability refinements. Binary-matroid critical number already
measures minimum codimension of an avoiding subspace and generalizes graph
coloring. Quadratic Boolean weight spectra and their dependence on polar
rank are classical. The [sampling](literature/sampling-sources.json),
[coding](literature/codes-sources.json) and
[hardness](literature/hardness-sources.json) catalogs identify the precise
versions and passages read. Missing original sources remain explicit gaps.

## Derivations in this cycle

The sparse-point probability/critical-number equivalence, its free-rank
extraction argument, the explicit prefix-tree complexity transfer, and the
source-dimension interpretation of the quadratic spectrum were developed or
assembled in this 2026 investigation. The code investigator identified the
critical-number match; the coordinator supplied the general higher-rank
extraction; the investigator checked it independently. An additional reviewer
audits the full claims separately. This is internal derivation provenance,
not a claim to historical invention of the arguments or a substitute for
human scientific review.

The older draft motivates the question but contains neither these results
nor the current uniform-linear-source model. Conversely the new model does
not establish the old hash-search algorithm's distribution, privacy, or
training-pair behavior. No new proof is backdated to the author's precursor.
