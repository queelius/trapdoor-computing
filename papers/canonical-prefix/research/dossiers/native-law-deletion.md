# Native Ribbon query laws under logical deletion

Alexander Richard Towell — reviewed research dossier, October 13, 2026.
Continuation of `c61df92`, in `codex/finite-trapdoor-framework`.

## Outcome

**A conditional finite-family certificate is supported; an unconditional native
uniform-span guarantee is not.** The pinned native builder can emit different
decoded query laws after deleting one indexed logical row while the surviving
logical span stays identical. This occurs in genuine rebuilds, extending the
earlier physical-compaction finding without conflating the operations.

On two diffuse 64-row fixtures, exact raw deviations give simultaneous decoded
transfer uncertainty below 0.056 across all single deletions. The structural
certificates give worst uncertainties about 0.129 and 0.132. Those bounds improve
the elementary ceiling of one, but each misses the predeclared `1/8` target on
two deletions. Decoder-specific refinement does not close those four gaps.
Short and concentrated fixtures have substantial actual changes despite zero
uniform-span deletion loss. No search was enlarged to obtain a positive result.

The certificate uses established Fourier, affine-coset and TV tools. The local
contributions are a precise native correspondence, construction-specific
obstructions, reproducible conditional certificates and a measured applicability
boundary. Historical novelty and a superior predictive algorithm are unresolved.
This is a bounded model-mismatch result, not a new security foundation.

## Question and fixed probability model

After indexed logical deletion `E` and a successful rebuild, let `W_E` be the
surviving programmed-value span. Compare the actual native output law `P_E`
with `U_E=Uniform(W_E)` and the actual-start-weighted fair-tail local-window law
`Q_E`. The quantity of interest is `delta_E=TV(P_E,U_E)`.

- Backend: pinned `lapidary::ribbon_retrieval<32>`, source
  `be92fa6f1ea982f0758851e830e3a9aee94ee357`, with zero free solution cells.
- Query law: uniform over **all 65,536 two-byte strings**, identical before and
  after every deletion. All original member keys are longer tagged strings.
  Deleted member keys are never added to the query universe.
- Decoder: fixed complete prefix leaves `0,10,110,111` on bits 31,30,29, with
  distinct leaf identities. Original representatives remain fixed; repeated
  values have separate indexed keys and deletion positions.
- Requested seeds 42 and 43 select deterministic fixtures. The successful
  query seed is an `mt19937_64` draw, not the requested seed. Each artifact's
  actual seed, attempts, rows, physical words and digest are retained.
- Results are pointwise for emitted artifacts and this finite law. They are
  neither averages over builds nor statements about all nonmember keys.

The [span correspondence audit](../reviews/2026-10-13-deletion-native-mapping.md)
proves `span(physical words)=W_E` for successful nonempty rebuilds. It supplies
support, not frequencies. Empty rebuilding is unsupported and recorded as a
failure. A nonempty all-zero-value build is supported and tested separately.

## Closest primary work and what transfers

The [fresh primary comparison](../reviews/2026-10-13-native-law-prior-art.md)
and [source records](../reviews/native-law-source-records.json) record exact
inspection depth and access failures.

| Primary work | Matched ingredient | Assumption or objective that differs |
| --- | --- | --- |
| Ribbon, JACM 2026 | Banded solving; standard retrieval sets free cells to zero | Filtering results average randomized solutions and concern coefficient-row span; they do not specify this fixed programmed artifact's output-word frequencies |
| Dietzfelbinger–Walzer, ESA 2019 | Random-band rank and construction complexity | The retrieval contract leaves nonmember answers unrestricted; successful construction is not a frequency theorem |
| RB-OKVS, USENIX Security 2023 | Random-decoding and encoding guarantees | Random programmed values, random oracles and randomized encoding differ from repeated fixed values, zero free cells and this deterministic mapper |
| Charles–Chellapilla, 2008 | A separate additive query hash can mask nonmember answers | The pinned lookup has no such independent mask; importing it changes the construction and span correspondence |
| Naor–Naor, 1993 | Parity biases, Fourier expansion and L2-to-TV bounds | The theorem requires the relevant biases to be controlled; a hash name or full rank does not establish them |

The original OKVS 2021 abstract was rechecked; its PDF was inaccessible in this
pass. Detailed random-decoding comparisons rely on the inspected RB-OKVS text.
This targeted review is not exhaustive priority clearance. No inference of
novelty is made from missing search hits.

## Reviewed conditional guarantee

For physical words `z`, the literal query is
`Y=z_S XOR sum_{j=1}^{63} C_j z_{S+j}`. Let `p_s` be the actual start probability.
For each nonzero functional `a` on `W_E`, define its exposed tail mask
`h_s(a)=(a(z_{s+1}),...,a(z_{s+63}))` and forced sign `sigma_s=(-1)^a(z_s)`.
The native conditional parity bias is `beta_s(h)=E[(-1)^(h dot C)|S=s]`.

Set `g(a)=sum_{h_s=0} p_s sigma_s`,
`R(a)=sum_{h_s!=0} p_s |beta_s(h_s)|`, and
`B(a)=min(1,|g(a)|+R(a))`. Then the output bias `b(a)` satisfies
`|b(a)-g(a)|<=R(a)`. With `kappa=1-2^(-dim W_E)`,

```text
delta_E <= min(kappa,
               sqrt(sum B(a)^2)/2,
               TV(Q_E,U_E) + sqrt(sum R(a)^2)/2).
```

The certificate also takes the minimum with the established weighted tail-rank
plus conditional-output-discrepancy bound. Empty sums have value zero. For a
prefix leaf intersecting `W_E` in an affine coset, its indicator expansion uses
only the annihilating functionals; this gives a possibly tighter decoded bound.
The implementation derives those coefficients from leaf membership rather than
maintaining a separate list of masks. Integer arithmetic rounds every square
root upward before reporting a rational upper bound.

For the same decoder `d` and common query law,

```text
|TV(d(P_0),d(P_E)) - TV(d(U_0),d(U_E))|
    <= TV(d(P_0),d(U_0)) + TV(d(P_E),d(U_E))
    <= delta_0 + delta_E.
```

Taking a maximum over **every declared successful deletion** gives simultaneous
control, including a deletion chosen after inspecting those artifacts. It does
not certify failed builds. Artifacts sharing `(physical row count, actual seed)`
share their query mapper, so a parity bound on their union of exposed masks can
be reused. At most seven nonzero output functionals are needed at rank three.
Zero free cells also imply at most `n` nonzero physical words for `n` logical
rows, so exposed masks have weight at most `min(n,63)`; this sparsity alone does
not imply small bias.

See the [derivation](../derivations/native-law-deletion.md) and
[independent mathematical review](../reviews/2026-10-13-native-law-math-review.md).
The current implementation obtains needed parities from exhaustive output
counts. It is an exact realized-artifact diagnostic, not an efficient prediction
without measuring queries or a theorem that the native hash has small bias.

## Two construction families and full results

**Short family:** two separately deletable keys hold the same `0x80000000`
value. Bounded deterministic key selection places their individual one-row
rebuild pivots at starts zero and one. Delete up to two rows, recording the empty
failure. **Long family:** 64 rows hold each of the eight leading-three-bit words
eight times, epsilon 2. Original 192-cell layouts have either diffuse targeted
starts or starts concentrated in 0–31. Every single deletion rebuilds at 189
cells, changing the start modulus. Original concentration is never assumed for
the rebuilt layout. Both families use the two declared requested seeds.

There are **268 build outcomes: 266 successful states and two intentional empty
failures**, with no retries or key-selection failures. Across **260** successful
deletion comparisons the ideal raw and decoded deletion losses are all zero.
Every successful state was queried on the entire common universe: **17,432,576**
native queries, each checked against reconstructed physical XOR and the unchanged
framework bridge. Genuine first-attempt failure/second-attempt success and cap
exhaustion are covered by separate integration tests.

| Fixture | Worst actual decoded change | Worst exact `delta_0+delta_E` | Worst raw certificate | Worst decoded certificate | Certificate passes `1/8` |
| --- | ---: | ---: | ---: | ---: | ---: |
| Short, seed 42 | 0.169662 | 0.419571 | 0.422211 | 0.422211 | 0/2 |
| Diffuse, seed 42 | 0.018204 | 0.041840 | 0.128518 | 0.128518 | 62/64 |
| Concentrated, seed 42 | 0.255524 | 0.482117 | 0.535067 | 0.529663 | 0/64 |
| Short, seed 43 | 0.416672 | 0.416672 | 0.418884 | 0.418884 | 0/2 |
| Diffuse, seed 43 | 0.022903 | 0.055298 | 0.131960 | 0.131960 | 62/64 |
| Concentrated, seed 43 | 0.248245 | 0.480682 | 0.544908 | 0.538932 | 0/64 |

Decimals summarize exact fractions in the [full result](../experiments/native-law-deletion/results.json)
and [study README](../experiments/native-law-deletion/README.md). Each column's
maximum may occur at a different deletion. Raw and decoded certificate pass
counts coincide. The strict certificate misses diffuse indices 43,49 for seed
42 and 12,39 for seed 43. This **does not mean those actual laws violate 1/8**:
the exhaustive `delta_0+delta_E` bound is below 1/8 for every diffuse deletion.
The structural certificate is loose there. The threshold was a predeclared
research criterion, not a calibrated application tolerance.

All 266 raw certificates improve the rank-dependent support-only ceiling;
all 260 transfer certificates improve its ceiling of one. This is a useful
conditional improvement, with no assertion of computational superiority.

## Counterexamples and separation of mechanisms

**One-row geometry is already decisive.** In a 65-cell emitted one-row store,
only the pivot word is nonzero. At pivot zero, `Pr(Y=v)=p_0`; at pivot one,
`Pr(Y=v)=p_1+p_0(1-beta_0(bit 1))/2`. Balanced fair tails give probabilities
one half and three quarters respectively, despite the same logical span.

The independent [unchanged-bridge probe](../reviews/native-law-boundary-probe.json)
uses actual seed-42 fixtures. The two survivors emit `v` on 32,549 and 49,365 of
65,536 queries: their TV gap is `1051/4096`. Any common before-law must differ
from one by at least `1051/8192 > 1/8`. The measured original store changes by
`11119/65536` for its worst single deletion. This witness uses actual builder
outputs and is not physical zeroing, compaction or synthetic deserialization.

**Window geometry dominates the concentrated example.** The original seed-42
concentrated artifact has forced-zero start mass `33117/65536`, native-to-span
TV `28825/65536`, and reference-to-span TV `57821/131072`. In contrast,
native-to-local-window TV is only `1125/262144`. Across all 266 states,
`TV(P_E,Q_E)<=2277/262144 < 0.009`. Thus closeness to fair local windows does
not imply closeness to the global uniform span. The separate weighted
conditional discrepancies are larger because they discard cancellation across
starts; this contributes to certificate slack.

**Full coefficient independence is the wrong sufficient demand.** Start and
63 tail bits derive from one 64-bit hash word. Even under an additional uniform
hash-word idealization, conditioning on sufficiently many starts restricts tail
support and precludes independent fair tails. The primary review gives the exact
support/entropy calculation. This is a coefficient-law obstruction, **not** an
output-TV lower bound: low-rank projection can discard the dependence entirely.

**Finite-domain floors do not explain these effects.** The query count is
divisible by `2^r` for every tested rank `r<=3`, with enough keys for the entire
span. Both divisibility and support floors are zero in all successful records.
Hash quality is not inferred from that fact; actual conditional counts remain
part of each certificate.

## Failed approaches, practical scope and novelty

Rank preservation alone fails. Average-over-build uniformity does not give a
fixed-artifact guarantee and can fail after conditioning on success. Independent
random-oracle OKVS proofs do not transfer to this deterministic shared mapper.
Demanding full conditional coefficient uniformity is stronger than needed and
can be impossible. Raw parity, exact-geometry-plus-residual and decoder-indicator
bounds were all tested; the last modestly improves concentrated bounds but
does not rescue the strict certificate target. All these outcomes are retained.

The concrete application is rebuilding this repository's codec-controlled map
after loss of logical training records, with unchanged surviving values. An
abstract deletion optimizer can use the existing transfer inequality when a
valid deviation contract accompanies every allowed rebuild. It cannot assume
that contract from span preservation. The current evidence is for two small
fixture families; it does not cover physical storage failures, arbitrary query
traffic, adaptive queries, production-size ranks, randomized free cells, or
security against an observer. There is no native erase API in this construction.
The two-byte query population is a controlled diagnostic, not measured deployment
traffic. Practical tolerances and the distribution of real encoded queries still
need a separate application study.

Standard Fourier analysis, triangle inequality and local coset geometry deserve
prior-art attribution. The realized-mask specialization, literal pivot forms and
finite rebuild counterexamples are local audit results, not attributed backward
to the preserved manuscripts. No new unconditional small-bias theorem, new
general decoder theorem, or historical first has been established.

## Reproduction and next bounded goal

The [validation record](../NATIVE-LAW-VALIDATION.md) provides full commands,
coverage boundaries, hashes and independent reproductions. Mathematical review
uses raw-XOR enumeration without the native implementation; code review separately
checks the helper, law calculations, 266 retained laws and protocol failures.
The parent additionally reruns the complete native study and test suite.

The next discriminating question is **whether holding physical row count and
the query mapper fixed across logical deletions makes the contract tighter and
reusable**. Use the same four long fixtures, unchanged representatives, decoder,
query law and indexed single deletions. Compare default 192-to-189 rebuilding
with a documented 192-cell control; expose any changed successful seed or failed
build rather than assuming the same mapper. Test whether union-mask parity data
can be computed once per mapper and reused without reconstructing every output
law. Keep exact native enumeration as the withheld validation oracle.

Target a prospective, deletion-uniform certificate meeting the unchanged 1/8
criterion with a measured evaluation advantage. An actual same-mapper threshold
violation would refute that guarantee for the tested family. A certificate
exceeding 1/8 only establishes failure of that certificate; slack or an
inconclusive outcome remains acceptable. Compare the method with direct
enumeration and standard Fourier evaluation under identical inputs. Do not
expand to new families, change representatives, tune the decoder, or call a
cached exact law a new predictive theorem. Historical priority remains a
separate matched-source question. This control was proposed from the present
results and has **not** been run in this dossier.
