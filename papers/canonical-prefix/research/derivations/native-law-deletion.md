# Conditional native-law certificate for logical deletion and rebuild

Alexander Richard Towell. Internal derivation, October 13, 2026. Source baseline:
`c61df92`; pinned Ribbon source `be92fa6f1ea982f0758851e830e3a9aee94ee357`.
This note owns only the mathematical certificate and independent finite checks.
The native experiment records actual build/query observations separately.

## Result and scope

A useful conditional certificate separates two causes of native nonuniformity:
forced-bit window geometry and the conditional parity biases of the **specific
coefficient masks that physical words expose**. It can certify every successful
rebuild in a declared finite deletion family without asking 63 coefficient bits
to be jointly uniform. The ingredients are standard finite Fourier inversion,
Cauchy–Schwarz, and the already recorded local-window model. No novelty claim is
made. Whether this certificate is numerically useful must be tested; an exact
Fourier reconstruction of the observed output law alone is a diagnostic, not a
new predictive theorem.

A construction-specific one-row calculation also shows why rank preservation
cannot ensure the native law: the pinned builder can place its sole nonzero word
at either of two starts. One placement gives a law controlled only by start
balance; the other has reference deviation about one quarter, even under fair
conditional tail coefficients. This is a statement about **logical rebuilds**,
not the earlier physical-compaction counterexample.

The decoder is fixed, complete, and has distinct affine prefix leaves. Logical
rows are indexed `(key_i,value_i)` with distinct keys; repeated values remain
separately deletable. All pre/post laws use the **same fixed finite key law**,
chosen disjoint from every original training key. A removed training key is not
silently added to the query population. Failed builds have no output law and
are recorded as failures, not removed from an unconditional success claim.
The pinned bridge rejects the all-deleted case; the native family must exclude
it explicitly. Successful rank-zero rebuilds with nonempty all-zero RHS rows
are valid and have deviation zero.

## Fixed-artifact definitions

For each permitted indexed deletion `E`, fix its successfully rebuilt artifact,
including its actual returned seed, physical cell count `M_E`, and words `z_j`.
Let `W_E=span(z_j)` have rank `r_E`. The existing native span correspondence says
this equals the surviving logical-value span. This is a structural identity,
not a probability assertion. Work in any linear coordinates for `W_E`; exactly
`2^r_E-1` nonzero functionals are needed, not all nonzero ambient 32-bit masks.

For a query key `q`, the pinned lookup emits a start `S_E(q)` and a 63-bit tail
coefficient vector `C_E(q)`. Its output is

`Y_E(q)=z_S XOR sum_{j=1}^{63} C_j z_{S+j}`.

The physical cell at the start has a forced coefficient one. Put

- `p_E,s = Pr(S_E=s)` under the common key law;
- `h_E,s(a)=(a(z_{s+1}),...,a(z_{s+63}))`;
- `sigma_E,s(a)=(-1)^a(z_s)`;
- `beta_E,s(h)=E[(-1)^(h dot C_E) | S_E=s]` for positive-weight starts.

`beta(0)=1` exactly. Zero-weight starts contribute zero and require no
conditional distribution. Starts, tail coefficients, and physical words are
all artifact dependent. Reusing pre-rebuild start weights or seeds is invalid.

For each nonzero functional define

```
b_E(a) = E[(-1)^a(Y_E)]
g_E(a) = sum_{s:h_E,s(a)=0} p_E,s sigma_E,s(a)
R_E(a) = sum_{s:h_E,s(a)!=0} p_E,s |beta_E,s(h_E,s(a))|
u_E(a) = sum_{s:h_E,s(a)!=0} p_E,s
B_E(a) = min(1, |g_E(a)| + R_E(a)).
```

The already-established ideal local-window law has Fourier coefficients `g`.
The weighted tail-rank bound loses signs and therefore may miss cancellation.
The additional `R` term uses only active parity masks, not full conditional
coefficient TV. This distinction matters when an enormous coefficient space is
sampled by only a finite number of keys.

## Parity certificate and proof

For each fixed artifact and nonzero functional,

```
b_E(a) = sum_s p_E,s sigma_E,s(a) beta_E,s(h_E,s(a))
|b_E(a)-g_E(a)| <= R_E(a)
|b_E(a)| <= B_E(a).
```

**Proof.** Apply the character `(-1)^a(.)` to the literal XOR lookup. The forced
word supplies `sigma`; the remaining XOR supplies the character of mask `h`.
Condition on the start, and then split zero from nonzero masks. Triangle
inequality gives the two bounds. No query independence, ideal hash, or random
build hypothesis enters this fixed finite counting statement.

Let `P_E` be the actual raw law and `U_E=Uniform(W_E)`. Then

```
(1/2) max_{a!=0}|b_E(a)| <= delta_E := TV(P_E,U_E)
                              <= min(kappa_E, (1/2) sqrt(sum_{a!=0} b_E(a)^2))
                              <= C_E := min(kappa_E, (1/2) sqrt(sum_{a!=0} B_E(a)^2)),
kappa_E = 1 - 2^(-r_E).
```

Because `U_E` is uniform on `W_E` and `P_E` is supported there, their distance is at most
`kappa_E=1-1/|W_E|`. For rank zero all sums are empty, every displayed
maximum over nonzero functionals is defined as zero, and `C_E=0`.
The lower bound follows by taking
the binary event `a(Y)=0`. For the upper bound, Fourier inversion gives
`P_E(x)-2^-r = 2^-r sum_{a!=0} b_E(a)(-1)^a(x)`; orthogonality and
Cauchy–Schwarz bound its L1 norm. These are standard Fourier facts, already
used in small-bias distribution theory; see
[Naor–Naor, §2, Theorem 2.1 proof](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf).
Their variation convention is L1, explaining our factor one half. The upper
bound can be combined by
minimum with the prior weighted-tail-rank plus conditional-output-error bound;
neither universally dominates the other.

A potentially sharper alternative retains the **exact geometric** deviation
`delta_Q=TV(Q_E,U_E)` of the already-established ideal window mixture. Because
`P_E-Q_E` has nonconstant Fourier coefficients `b_E(a)-g_E(a)`, the same proof
gives

```
TV(P_E,Q_E) <= (1/2) sqrt(sum_{a!=0} R_E(a)^2)
delta_E <= min(C_E, delta_Q + (1/2) sqrt(sum_{a!=0} R_E(a)^2)).
```

The second line may replace `C_E` wherever a raw-law certificate is used below.
At rank at most three, `delta_Q` is directly computable from at most eight
output points using physical words and start weights alone. This is preferable
to discarding geometric cancellation when that cancellation is substantial.
It adds only the residual energy to the geometric baseline, and does not
require reconstructing the actual unconditional output law.

A hash-independent **necessary** lower bound also follows:

`delta_E >= (1/2) max_{a!=0} (|g_E(a)|-u_E(a))_+`.

Indeed, active starts can alter a character average by at most their total
weight `u`. Equivalently, if the deterministic zero-tail starts give one sign
mass `d_+` and the other sign mass `d_-`, this is
`max(0,2 max(d_+,d_-)-1)/2`. Many layouts make this lower bound zero; it is a
one-sided obstruction, not a guarantee of small deviation.

## A certificate uniform over declared deletions

Let `D_t` contain every allowed indexed deletion with budget `t` and nonempty
survivors, and suppose each requested rebuild succeeds. Set

`C_* = max_{E in D_t} C_E`.

Then `sup_E delta_E <= C_*`. This remains true if the deletion is chosen after
seeing all artifacts, because the bound is simultaneous. If some builds fail,
the same maximum certifies only the explicitly successful subfamily; it does
not certify the original total deletion contract.

To separate geometry from hash checks, group artifacts by the identical
`(actual seed, physical cell count)` that determines the native row mapper.
For each group and start, form the union `H_s` of nonzero masks exposed by
any artifact/functionals to be certified. A single coefficient-side bound

`|beta_s(h)| <= epsilon_s for every h in H_s`

implies `R_E(a) <= sum_{s:h_E,s(a)!=0} p_s epsilon_s` for every grouped artifact.
In particular, if all these biases are at most `epsilon`,

`C_E <= min(kappa_E, (1/2) sqrt(sum_{a!=0} (|g_E(a)|+epsilon*u_E(a))^2))`.

One can cap each summand at one. For actual computations use unconditioned
signed counts

`J_s(h)=sum_{q:S(q)=s} Pr(q)(-1)^(h dot C(q)) = p_s beta_s(h)`;

this avoids division at low- or zero-weight starts. Set `R=sum_active |J|`.
A union built from **realized** artifacts certifies that finite family only;
it does not certify every future key set, seed, RHS assignment, or deletion
budget. At rank at most three, at most seven parity masks per start per
artifact are relevant. Summing signed terms to recover every `b` exactly is
useful verification but is equivalent to measuring the output law in Fourier
coordinates; the reusable bias envelope plus geometry is the conditional
structural bound.

### What the pinned builder adds

The pinned elimination installs at most one new pivot per logical row. Free
cells are initialized to zero and remain zero in back-substitution. Therefore
a successful `n_E`-row rebuild has at most `n_E` nonzero physical words, and
**every** exposed tail mask has Hamming weight at most `min(n_E,63)`.

Consequently, an independently established conditional small-bias bound for
all nonzero masks of weight at most `n_E` gives an RHS-independent coefficient
certificate for a fixed row mapper. This is a valid structural sufficient
condition, often far larger than the realized-mask test. No such uniform
small-bias property is proved for the pinned mixer here. The initial build's
certificate does not automatically cover changed row counts or retry seeds.

The hash mixes one 64-bit quantity into both start and coefficient fields.
Even marginally fair tail coefficients need not be fair **conditional on the
start**. Nor does hashing labels with different textual prefixes prove
probabilistic independence. Finite exact mask counts avoid these assumptions.

## Decoder-sensitive refinement

For a leaf whose intersection with `W_E` is nonempty, write that intersection
as `x_v+L_v`. Let `D_v` be its annihilator in the dual of `W_E` and let
`u_v=|L_v|/|W_E|`. The exact leaf error is

`P_E(leaf v)-U_E(leaf v) = u_v sum_{a in D_v, a!=0} (-1)^a(x_v) b_E(a)`.

This follows by expanding the indicator of an affine subspace in characters.
Missed leaves have zero probability for both laws. Thus the actual decoded
reference error `d_E` satisfies

`d_E <= min(C_E, (1/2) sum_{v:hit} u_v sum_{a in D_v,a!=0} B_E(a))`.

Only functionals visible through the decoder occur. The expression may improve
on a raw-law certificate for a coarse decoder, but can also be looser; retain
the minimum. Leaves are not merged by repeated semantic labels.

For the same fixed decoder and same input key law before and after rebuilding,
let `L_E=TV(dec_*U_0,dec_*U_E)` be the existing idealized deletion loss and
`A_E=TV(dec_*P_0,dec_*P_E)` the actual loss. The previously established transfer
bound refines to

`|A_E-L_E| <= d_0+d_E <= decoder_certificate_0+decoder_certificate_E`.

Using raw `C_0+C_E` is always valid. This is a refinement of the existing
triangle/contraction baseline, not a new deletion theorem. It supplies no
one-sided monotonicity of actual leaf masses: rebuilds alter query geometry.

## Exact emitted one-row forms

With the pinned default bridge settings, one nonzero logical RHS `v` allocates
`65` cells. The training key's start `j` is zero or one. Its forced leading bit
installs a pivot at `j`; all other cells are free zero. Hence the successful
build has exactly `z_j=v` and every other word zero. This conclusion holds for
all its remaining coefficient bits and is verified by member lookup.

Let `p0,p1` be query start weights, with sum one. If `j=0`, only start-zero
queries see the nonzero word and its coefficient is forced. Therefore

`Pr(Y=v)=p0`, and `delta=|p0-1/2|`.

If `j=1`, start-one queries force `v`, while start-zero queries select it by
coefficient bit one. With `beta=E[(-1)^C_1 | S=0]`,

`Pr(Y=v)=p1+p0*(1-beta)/2`, and `delta=|p1-p0*beta|/2`.

Interpret `p0*beta=0` if `p0=0`. If the active parity bias is bounded by
`epsilon`, the second case has

`max(0,p1-p0*epsilon)/2 <= delta <= (p1+p0*epsilon)/2`.

For balanced starts and conditional fairness, the first case has deviation
zero and the second exactly `1/4`. These are the possible literal output
forms of successful one-row builds, not a guarantee that a particular finite
training-key sample hits both starts. They can arise as nonempty survivors of
logical deletions with repeated RHS values, so the surviving span alone cannot
select the correct law. Actual finite-key instances require observed start
and parity counts; fair coefficients are not assumed for them.

## Counterexamples and finite validation

The independent checker uses only raw XOR, exact fractions, and direct
counting; it imports neither the native experiment nor framework algebra.
Its reduced-band exhaustive cases verify the character identity, error
envelope, Fourier inversion, TV bounds, deterministic-start lower bound, affine
leaf formula, and decoder contraction for every declared layout under two
finite feature laws. Reducing bandwidth tests the algebra, not native hashing.
Literal 64-word witnesses separately verify these limitations:

1. **Equal local rank profiles need not give equal laws.** At 66 cells and three
   equally weighted starts, compare words `z_0=z_65=1` with only `z_65=1`.
   Both span rank one and have tail ranks `(0,0,1)`. Fair selection of cell 65
   yields deviations `0` and `1/3`. Both weighted tail-rank bounds are `1/3`;
   only the first benefits from forced-sign cancellation. These are valid
   window-geometry witnesses, **not asserted to be emitted builder artifacts**.
2. **Full tail rank alone fails for actual queries.** At one window, take
   `z_0=0,z_1=1` and a coefficient law with tail bit one always zero. Output is
   constant although the tail spans the whole rank-one output space. This is
   a coefficient-law witness, not a claim about the declared native query set.
3. **The exact one-row formulas** hold over every enumerated start multiplicity
   and active parity frequency. They require no artificial 63-bit uniformity.
4. **Averaging artifacts can hide failure.** Half the artifacts always output
   zero and half always output one. The averaged law is uniform, while each
   fixed artifact has deviation `1/2`. This elementary example distinguishes
   `TV(E[P_B],U)` from `E[TV(P_B,U)]` and `sup_B TV(P_B,U)`.

Run from the research worktree:

```
python3 research/reviews/native-law-theory-checks.py \
  --output research/reviews/native-law-theory-checks.json
```

The checker passed **8,768** exhaustive layout/law combinations and **56**
one-row feature laws. A coverage run reports all executable statements
covered; this is checker statement coverage, not native C++ coverage or a
measure of mathematical generality. The JSON records exact finite bounds and
counts. It is evidence for these
algebraic statements, not evidence that native hash coefficients obey a
small-bias assumption. Native experiment output must additionally check that
literal XOR of the exported starts/coefficients/words agrees with bridge
outputs on the **entire** declared query universe.

## Build randomness and selection limitations

All bounds above are for fixed emitted artifacts. If training keys or initial
seeds are randomized, a bound proved before conditioning on build success may
fail after conditioning: success and returned retry seed can depend on the
same row mapper that drives query coefficients. For example, a mixture of two
oppositely biased laws can be balanced, while a success event selecting one
law leaves maximal rank-one bias. Averaging the successful artifacts does not
repair this fixed-artifact guarantee.

If a separate random-build analysis proves `Pr(bad)<=alpha` and a common
success event has probability at least `s>0`, the general conditional bound is
only `Pr(bad|success)<=min(1,alpha/s)`. For simultaneous successful rebuilds,
use their joint success event, not each marginal success rate. A union bound
can combine proven per-deletion bad-event probabilities, but an experimental
mean across seeds is not such a probability theorem. Pointwise finite checks
need none of these probabilistic assumptions and claim only their tested
artifacts and query law.

Under unrestricted finite query laws, no small-error guarantee follows from
surviving rank, RHS multiplicities, local tail ranks, or successful construction
alone: a point-mass query law gives `delta_E=1-2^(-r_E)` for every nonzero-rank
fixed artifact. Even if distinct equiprobable query identities are required,
a deterministic artifact has finitely many outputs on infinitely many keys;
one output has infinitely many preimages, and any fixed finite number of
distinct nonmember keys from that fiber realizes the same extremal law.
This does **not** prove impossibility of a sharper bound for the experiment’s
specific predeclared 65,536-key universe. The retained progress is the precise
low-rank mask certificate, its builder-specific sparse-mask sufficient
condition, and bounded falsifiers of stronger shortcuts. Novelty remains
unresolved pending matched primary review.
