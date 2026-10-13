# Decoder-aware deletion: native correspondence audit

Date: 2026-10-13. Baseline: `a0d6ee3`. Read-only audit of production,
manuscript, and pinned artifact sources. The only retained additions are this
review and the adjacent standalone probe and its JSON output.

**Verdict.** The repository supports an exact *span* correspondence for deleting
indexed logical key/value training rows **and rebuilding** the native Ribbon
map. It supports the decoded `Uniform(span(surviving rows))` law only under the
explicit M1 idealization. No inspected native interface or failure scenario
establishes that law as the actual native output distribution. A physical-cell
erasure model needs a separate interpretation: zeroing preserves addresses;
omission is rejected or changes the query geometry. These operations cannot be
identified with logical row deletion.

## Literal interfaces and provenance

- `framework/native/ribbon_bridge.cpp:1–4,75–111,114–128` exposes exactly
  `build` and `apply`. There is no erase, deletion-mask, missing-cell, or repair
  operation. `build` takes distinct nonempty key blobs and four-byte values;
  `apply` takes a serialized native state and key blobs. Wire fields are `TFR1`,
  big-endian u64 counts/blob lengths, and big-endian four-byte output words.
- The *inside* of a native artifact is different: width u32, seed u64,
  `num_rows` u64, `num_keys` u64, vector count u64, then solution words, all
  little-endian under the pinned format. See
  `framework/src/trapdoor_framework/backends/ribbon.py:56–64` and
  `papers/codec-controlled-retrieval/artifact/include/lapidary/retrieval/ribbon_retrieval.hpp:127–151`.
- The bridge requires width 32, positive key count, at least 64 physical rows,
  `rows >= keys`, `rows == vector count`, and exactly the advertised word bytes
  (`framework/native/ribbon_bridge.cpp:58–73`). It adds checks omitted by the
  upstream deserializer; it does **not** retain training pairs or verify member
  correctness again when applying a mutated artifact.
- The actual source pin is
  `be92fa6f1ea982f0758851e830e3a9aee94ee357`, recorded in
  `artifact/PROVENANCE.md:9–19`, the bridge header, and Python adapter. The local
  paper `CLAUDE.md` still says `772d502`; that guidance is stale relative to the
  literal provenance. No pinned source was edited or regenerated.

## What can be mapped exactly

Let the distinct-key logical rows be `(k_i,v_i)`, with possible repeated value
words. Let `z_j` be the *physical* serialized solution words. These are different
indexed multisets: the builder allocates `n + max(64,floor(n*epsilon))` physical
cells for `n` logical rows (`ribbon_retrieval.hpp:204–224`). It constructs one
banded equation per logical row, then solves by elimination and
back-substitution (`:226–278`). Physical cells are XOR combinations of logical
RHS values, with zero free cells. They need not preserve each logical row's
decoder label.

For every successful verified build,

`span({z_j}) = span({v_i})`.

The two inclusions are code-backed:

1. Elimination only XORs RHS values; back-substitution only XORs earlier RHS
   combinations and downstream physical cells; free cells are zero
   (`ribbon_retrieval.hpp:235–277`). Hence each `z_j` is in the logical-value
   span.
2. Each trained `v_i` is recovered by an XOR of physical solution cells,
   verified for every pair (`:280–285`; bridge `:92–94`). Hence each logical
   RHS is in the physical-cell span.

The pinned source-of-record note already proves this distinction and warns that
the actual reachable *set* need not equal the full span
(`artifact/note/codec_controlled_retrieval.md:115–123,137–170`). Equality of spans
does not prove that every span element is reachable, equally likely, or
reachable by nonmembers.

Consequently, deleting logical row indices `E` and passing the surviving
distinct-key pairs through **a new successful build** gives exactly
`span(z') = span({v_i : i not in E})`. This is the native structural mapping
for the proposed indexed-row model. It changes the linear system, physical
solution, number of rows, and potentially retry seed. It is a key-set rebuild,
not removal of corresponding physical cells from `z`.

The proposed freedom to choose arbitrary representatives in each prescribed
prefix leaf is available at the lower-level raw-value bridge if the trusted
caller checks those leaf constraints. It is **not** what the ordinary framework
training expansion does: it chooses the first output codebook representative
for every row (`framework/src/trapdoor_framework/training.py:21–46`), and the
native encoded-retrieval wrapper also uses the codec's canonical `encode`
(`artifact/include/lapidary/retrieval/encoded_retrieval.hpp:108–139`). Neither
automatically implements independent per-row representative optimization.

Deleting all logical rows has an additional implementation boundary. The
abstract surviving span is `{0}`, but the native builder rejects an empty
pair set (`ribbon_retrieval.hpp:201–202`), and the bridge rejects zero build
count (`ribbon_bridge.cpp:75–77`). A theoretical all-deleted case has no native
build realization through this bridge unless separately specified.

## Which erasure the existing artifact tests implement

The cogirth gate treats columns as **one quotient vector per logical stored
key**, with output-value multiplicities
(`artifact/tests/v3/test_cogirth_robustness.cpp:124–157`). It constructs surviving
key/value lists by filtering keys, then calls `mean_tv_over_builds` on those
lists (`:315–336,339–368`). That helper calls the benchmark, which creates a
fresh native `encoded_retrieval` builder from the survivors
(`artifact/benchmarks/codec_experiment.hpp:108–134,168–193`). These gates exercise
logical key deletion followed by rebuild, rather than physical solution-cell
loss in an existing artifact.

The distinction matters even while surviving rank is full. The same gate
explicitly describes intact threshold-edge builds with mean native deviation
around `0.13` and individual builds up to about `0.43`, while rank remains exact
(`test_cogirth_robustness.cpp:160–172,357–365`). Its nonmember observations use
deterministic strings `NM_<seed>_<index>`, not a sampler proved to produce
uniform coefficient vectors (`codec_experiment.hpp:108–117,148–165`).

`CLAIMS.md:15–16,21–22` separates support, idealized law, and cogirth gates.
`FINDINGS.md:161–175` labels the actual-band deviation as measured and its
structural magnitude bound as open. Some summary prose calls the nonmember
support “the span”; the explicit claim ledger and detailed note are more
precise: outputs are contained in the span and all-key outputs span it.

## The missing uniformity assumptions

Native lookup computes `h = membership_fingerprint(key) XOR seed`, an offset
from the high half of `h`, then a mixed 64-bit coefficient word whose low bit is
forced to one. It XORs only cells in that single window
(`ribbon_retrieval.hpp:77–108`). Thus:

- the query law is a law on opaque **keys**, whose pushed-forward coefficient
  distribution must be specified;
- the coefficient support is a family of odd, length-64 bands, not the full
  vector space of independent Bernoulli coefficients;
- uniform coefficient support alone would still need equal fibers under the
  coefficient-to-output map;
- after zeroing or rebuilding, the equal-fiber/uniform-output hypothesis must
  be checked again. It does not follow from surviving rank.

The pinned note states M1 directly as `a_y^T z ~ Uniform(W)` and explicitly
declines to derive it from band geometry
(`artifact/note/codec_controlled_retrieval.md:238–307`). The framework is equally
explicit: `idealized_output_law` enumerates the span and assumes a uniform draw;
it does not invoke native hashing (`framework/src/trapdoor_framework/backends/gf2.py:49–71`).
The Ribbon adapter's exact evidence asserts only containment and rank, computed
from physical words (`backends/ribbon.py:113–125`).

The decoders also differ. Framework `Codebook.decode` recognizes the explicitly
listed complete byte words and rejects unknown words
(`framework/src/trapdoor_framework/representations.py:40–65`). The pinned
`prefix_codec.decode` matches leading bits and sends leftover patterns to its
default value (`artifact/include/lapidary/codecs/prefix_codec.hpp:101–112`). A
prefix-leaf analysis is native-codec compatible, but is not automatically the
framework codebook law.

## Physical zeroing, omission, and a minimal exact counterexample

| Operation | Accepted interface behavior | Exact structural interpretation | What is missing |
|---|---|---|---|
| Remove a logical training row without rebuilding | No such mutable operation | Existing artifact is unchanged | No deletion semantics |
| Remove logical pairs and rebuild | Accepted for nonempty successfully solved survivors | Physical span equals surviving logical-value span | Actual `Uniform(span)` is not established |
| Replace selected physical words with zero, keep seed and dimensions | Accepted as valid serialized layout | Every output lies in the span of the unzeroed physical words | Labels/correctness and uniformity can fail; physical words are not logical rows |
| Omit physical bytes, keep metadata | Rejected by checked layout | No lookup occurs | This is a malformed artifact, not a channel with a smaller span |
| Compact physical cells and adjust `rows`/count | Can be accepted if all invariants still hold | Output lies in the compacted physical span | Offsets and window geometry change; not equivalent to fixed-address erasure |

The retained [probe](deletion-native-probe.py) uses the **unchanged actual native
bridge**. Its initial artifact is emitted by that builder, not supplied by a
toy retrieval implementation. Build one member `probe-member-1` with value
`e = 0x80000000`. At the pinned default seed the builder produces 65 cells,
`z = (e,0,...,0)`, with 64 zero cells. It verifies the member normally.

Omitting the final zero cell without updating metadata is rejected with
`invalid native artifact layout`. Omitting that zero cell **and** setting the
literal serialized `rows` and vector count to 64 is accepted. This is a
post-compaction failure state accepted by native deserialization; it is **not**
a state emitted by the builder, and no supported erase API is being claimed.

For the compacted state, the physical span remains `U = {0,e}`. Nevertheless
every key returns `e` exactly:

1. `num_rows == 64` makes every legal window start at zero (`:81–84`).
2. `coeffs |= 1` forces physical cell zero to be selected (`:85–88`).
3. Every other physical cell is zero, so the XOR is always `e` (`:91–99`).

This is an all-keys proof, independent of any hash assumption or query
distribution. The two distinct length-one prefix leaves `0` and `1` form a
complete codec. Actual decoded law is `(0,1)`, whereas `Uniform(U)` decodes to
`(1/2,1/2)`: exact TV is `1/2`. Deleting a zero generator leaves `U` unchanged,
so the abstract uniform-span deletion model predicts zero change. Native
compaction instead gives a constant law. There is only one nonzero physical
generator and two decoded labels; this already suffices for the mismatch.

The probe also verifies that zeroing the final free cell leaves the original
function unchanged, zeroing the sole nonzero cell gives the zero map, and
removing one of two **logical** rows followed by rebuild changes a 66-cell
solution into a new 65-cell solution with the correct surviving span. These are
different operations. Its sample of 257 nonmembers returned 127 copies of `e`
before compaction and 257 afterwards. The former counts are empirical; the
latter observations merely corroborate the exact all-keys proof. Saved details
are in [the JSON output](deletion-native-probe.json).

## Safe scope for the research objective

The supported statement is **decoder-aware worst-case logical-row deletion
loss under M1, with nonempty survivors rebuilt into a native map**. The
optimization can use the exact surviving row span and distinct prefix leaves.
Its objective is an idealized reference loss; it cannot be described as an
exact native corruption or physical-memory deletion guarantee.

For a declared nonmember key law after each rebuild, define `delta_E` as TV
between the actual raw output law and `Uniform(W_E)`. Decoder contraction gives
decoded model error at most `delta_E`. In particular, actual before/after
decoded TV and idealized before/after TV differ by at most
`delta_empty + delta_E`. This connects the idealized optimization to native
measurements if those deviations are bounded for the *adversarially selected*
survivors; rich-support measurements alone do not supply that bound.

## Reproduction and validation

Executed in `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`:

```bash
cmake -S framework/native -B /tmp/trapdoor-deletion-native-build
cmake --build /tmp/trapdoor-deletion-native-build -j2
python3 research/reviews/deletion-native-probe.py /tmp/trapdoor-deletion-native-build/ribbon_bridge > research/reviews/deletion-native-probe.json
```

The compiler was GNU 13.3.0. The native bridge compiled successfully. All probe
assertions passed, including native member checks, malformed-omission rejection,
compacted-state acceptance, span identities, the constant post-compaction map,
and canonical-basis invariance under alternate generating tuples.

Executed from `framework/`:

```bash
TRAPDOOR_RIBBON_BRIDGE=/tmp/trapdoor-deletion-native-build/ribbon_bridge python3 -m pytest -q tests/test_ribbon.py tests/test_gf2.py --cov=trapdoor_framework.backends.ribbon --cov=trapdoor_framework.backends.gf2 --cov-report=term-missing
```

Result: **40 passed**. Targeted coverage: GF(2) helper 98%, Ribbon adapter 93%,
combined 95% including branches. Missing lines are GF(2) mixed-type rejection
at line 23 and adapter native-error/mismatched-response/non-Path/member-mismatch
paths at lines 52,85,101,125. These are Python coverage numbers; they do not
measure native C++ branches or prove native query uniformity. Existing tests
cover malformed native layouts and physical-span rank, not physical deletion
or logical-deletion uniformity. The retained probe adds exact regression
assertions for the audited failure semantics. No production algorithm or
manuscript changed, so the full theorem artifact suite was not rebuilt here.
