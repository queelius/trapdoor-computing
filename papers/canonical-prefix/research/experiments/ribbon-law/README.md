# Exact finite nonmember laws for native ribbon

Status: the initial design below is superseded for the current goal by the
completed [native deletion study](../native-law-deletion/README.md) and
[reviewed dossier](../../dossiers/native-law-deletion.md). That study uses all
65,536 two-byte keys, longer disjoint training keys and two declared families,
rather than the unrun 65,280-key proposal below. It compares actual native,
local-window and global uniform-span laws across 266 successful rebuild states.
The next question is predictive certificate reuse under fixed physical geometry.

The remaining sections preserve the earlier proposal as an unexecuted design;
its configurations and claims must not be pooled with the completed study.

## First controlled experiment

Train on 256 distinct two-byte inputs, then query all other **65,280** inputs
through `RibbonArtifact.apply_many`. Use four output words spanning rank two.
Compare balanced counts `(64,64,64,64)` with thin-class counts `(253,1,1,1)`;
hold the member key set fixed and vary class assignments in recorded replicates.
Include rank-one and missing-class controls. Verify the actual physical rank.

For every artifact record member correctness, serialized artifact digest, native
pin, compiler, successful construction seed, physical stored words/rank and
configuration. The current bridge fixes its builder seed; identical rebuilds
are not independent samples. A successful internal retry seed can also differ
from the requested seed and must be exposed before making seed-controlled claims.

Compare three laws: the exact finite native output law `P`; an ideal weighted
mixture of local affine-window laws `Q`; and `Uniform(W)` over the physical
stored-word span. Native start/coefficient instrumentation needs a small reviewed
adapter extension, preserving pinned-source provenance. Start with `P` versus
`Uniform(W)` if that instrumentation is not yet available; do not imply `Q` was
measured without it.

## Measurements and falsifiers

Report raw-output support and span violations before decoding, raw and decoded
total variation, rejection masses, window tail ranks, start frequencies and
parity biases. Decode-then-re-encode span tests can be vacuous and must not serve
as raw containment checks. Compare cross-profile variation with variation among
different assignments of the same profile.

An output outside its predicted affine window falsifies the model or
instrumentation. Unequal exact masses falsify exact uniformity for the declared
finite query law; they do not refute an explicitly idealized model. Different
laws at the same physical span refute exact native frequency invariance.

For `N` nonmembers and rank `r`, raw total variation from the uniform span is at
least `max(0,1-N/2^r)` solely from finite support. Exact uniformity also requires
`2^r` to divide `N`. Rank-32 outputs over this query universe would make a large
raw deviation inevitable, so use low rank and report the floor. Each exhaustive
law is exact for this domain, not for all byte strings or adaptive policies.

## Theory and prior art

The [window-law derivation](../../theory-notes.md) separates local affine geometry
from the actual conditional hash distribution. The local manuscript already
states the band-support obstruction to global uniformity. The contribution
target is a sharper construction-specific condition or deviation bound, with
falsifiable evidence.

Compare `ribbon2026`, `rb-okvs2023`, `bloomier2008`, `small-bias1993`, and
`dual-distance2016` in the [source catalog](../../sources.json). Distinguish
query-row span from physical output-word span, and fixed artifacts from random
programmed values or randomized free variables. Add binary fuse as a control only
after this initial study explains an effect that a second construction can test.

Stop or reframe if the effect follows entirely from finite support/divisibility,
or if existing theorems already imply the proposed result under identical
assumptions. A negative result with an exact witness is useful evidence.
