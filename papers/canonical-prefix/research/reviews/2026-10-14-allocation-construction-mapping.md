# Repository construction mapping for the allocation study

October 14, 2026. Read-only code exploration followed by a provenance-pinned
research adapter. This record distinguishes existing implementation from new work.

## Selected construction

The original checkout contains a clean nested `queelius/bernoulli_data_type`
repository at commit `12e5e8e983295836dc036c30545e085758b1cf12`. Its
`include/hash_map/hash_map.hpp` is a 69-line generic map template. The last
file change is `2667defe173080a756bb48e74bd5e5512a8c762e` (June 18, 2022);
blob `0a0ae00d1f7f95a79f19b837e556356f524f562b`; SHA256
`dca73889f2ffeb56a75b1850b3b5d963e8c1c64c5e6e2e8c51c74b30b10329e1`.
The file is under
`.archive/oblivious-computing-deprecated/research/bernoulli_data_type/` in the
original checkout. Its full evaluator was read; no archived file was modified.

The constructor accepts `(hash, decoder, seed, error)` and evaluation applies
`decoder(hash.mix(hash(key), seed))`. The seed and component objects are public.
The new study instantiates this unchanged template with an identity decoder and
places a public finite range decoder after it. A custom hash facade uses the
existing pinned `lapidary::phf_hash_with_seed` primitive, whose complete FNV and
SplitMix implementation was read. Both native sources are snapshotted unchanged
with hashes in the experiment.

`foundations/entropy-maps.md` describes selecting a common seed so each guarded
input decodes correctly. The research builder implements that rejection search
with an explicit finite bank and cap. It is **new adapter code**, not a claim
that the archived builder already implemented or passed these experiments.

## Why the other code does not answer this question

The archived `hash_map_builder.hpp` has defects in its decoder setter type,
decoded-value/pair comparison, use of the debugging method and initialization
of the best seed. Its retained version does not supply a working unchanged
builder. The scope preserves it and tests the new wrapper instead of repairing
an archived historical artifact.

Current framework PHF construction searches for a placement, then stores output
slots. Ribbon construction searches for solvable equations and stores their
solution. Neither performs acceptance-region seed rejection, so their retry
counts would test a different construction cost. The reference backend stores
exact rows and uses a fallback; it also supplies no such seed search. The
separately managed Python library's PHF implementation has the same mismatch.

## Practical applicability and limits

This whole-table finite search implements the documented architecture for a tiny
dataset. It checks whether training constraints, successful-seed conditioning,
finite query laws and restricted-observer risk can be accounted for together.
It does not scale a hash search to large datasets, establish ideal independence,
or supply a cryptographic trapdoor: the hash is explicitly noncryptographic and
the study's 256-seed bank is public and exhaustible. Its fixed 16-byte artifact
format is measured storage, not optimal seed coding.

The tuple observer omits query identities and raw tokens. An application exposing
those inputs or allowing adaptive queries needs a richer channel. The calibrated
finite query law is known to the analysis, not an out-of-population guarantee.
These limitations are part of the research finding, not implementation defects
to hide by changing the experiment after observing outcomes.
