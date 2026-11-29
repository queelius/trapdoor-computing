# Supplement: Linear Sources for Prefix Decoders

Exact computational evidence for *Linear Sources for Prefix Decoders: Leaf
Laws and Grouped Outputs*, Alexander Richard Towell. All scientific programs
and saved results are byte-identical copies from research commit `41e4544`.
The retained directory layout makes their relative imports portable.

The proofs in the paper establish the general results. These fixed finite
checks are validation, not complexity measurements or evidence of priority.
They assume uniform sampling from a homogeneous binary subspace and do not
claim a native retrieval law or confidentiality guarantee.

## Requirements and tests

Python 3.11 or later; no runtime dependencies or network access. Tests require
pytest. Run from the extracted supplement root:

```sh
sha256sum -c SHA256SUMS
python3 -m pytest research/experiments/codec-geometry research/experiments/inverse-prefix research/experiments/grouped-labels -q
python3 -m unittest discover -s research/grouped-labels-2026-10-15/reviews/reproduction -p test_reproduce.py -v
```

The included coverage JSON files are frozen reports from the research study,
not measurements of a recipient's installation. `provenance.json` identifies
the original commit, file paths, sizes and SHA-256 digests. Source bit zero is
the first prefix coordinate; displayed paper words put that coordinate first.

## Reproduce the declared domains

```sh
mkdir -p output
python3 research/experiments/inverse-prefix/run_study.py --output output/inverse.json
python3 research/experiments/grouped-labels/run_study.py --output-dir output/grouped
python3 research/grouped-labels-2026-10-15/reviews/reproduction/reproduce.py --output output/independent
cmp research/experiments/grouped-labels/results.json output/grouped/results.json
cmp research/experiments/grouped-labels/raw-results.json output/grouped/raw-results.json
diff -r research/grouped-labels-2026-10-15/reviews/reproduction/results output/independent
```

The inverse runner's `config`, `known_laws`, `target_membership` and
`nearest_codeword` fields must match its saved `results.json`. For each
`large_comb` record, compare `width`, `leaves` and `rank`; timing fields and
the Python version vary between runs. The runner also checks preserved
rank-constrained approximation cases, which are outside this paper's claims.
Its standard configuration is unchanged. Saved source results are never
overwritten by these commands.

The leaf checks include 6,938 proposed laws and 45,805 tree/source pairs.
Grouped checks include 138 sparse instances with 402 targets, all 1,024
five-vertex graphs, all 73 sources for the small quadratic cases, all 5,040
rank-three supports for the four-bit obstruction, and seven selected larger
witnesses. There is no exhaustive width-six subspace search.

## Contents and rights

The archive contains the scientific code, configurations, finite result files,
tests and coverage records. It contains no downloaded research papers,
account information or internal assistant-review reports. Bibliographic
attribution and proofs are in the manuscript. No separate public repository
or archival DOI is asserted. No new open-source licence is assigned by this
packaging step; author and publisher release decisions remain separate.
