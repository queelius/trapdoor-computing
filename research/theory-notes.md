# Finite observation theory notes

The later [canonical-realizability derivation](derivations/canonical-realizability.md)
adds a free-label construction theorem and fixed-label obstructions. The
[distribution audit](reviews/2026-10-13-distribution.md) derives the Bayes
allocation correction. Current contribution status is in the
[audited ledger](contribution-ledger.md).


These derivations support narrowly specified experiments. They use ordinary
conditional probability, symmetry, and linear algebra. Their role is to make
assumptions executable; no priority or general cryptographic-security claim is
made. The [related-work map](related-work.md) identifies the closest foundations.

## Public function tables and fiber sizes

Let a known surjection `f: X -> Y` act on finite sets. Draw independent uniform
permutations `a` of `X` and `b` of `Y`, independently of a secret `x` with prior
`pi`. Publish the function table `g = b f a^-1` and query label `c = a(x)`.
The table is an unordered relation, or a canonical representation of that
relation; it carries no original construction order or semantic label metadata.
The observer knows `f` and these laws.

Write `m(x) = |f^-1(f(x))|` and `X_m = {x: m(x)=m}`. The observation determines
`m = |g^-1(g(c))|`. For every positive-probability observation, the posterior is

```text
P(x | g,c) = pi(x) / pi(X_m),  x in X_m;
             0,              otherwise.
```

The class is the union of all fibers of the same size. It need not be one output
fiber: equal-sized fibers have no distinguishable semantic output labels here.

Proof: compatible encodings must send the secret's fiber to the observed fiber,
so their sizes agree. Any two input values in the same size class can be exchanged
by permuting their fibers, relabeling the corresponding outputs, and choosing
bijections inside the fibers. This transformation pairs the compatible encoding
keys for the two values. Uniform independent permutation keys therefore give
equal observation likelihoods within the class. Bayes' rule restricts the prior
as above. This also shows that, conditioned on the revealed size class, the view
contains no additional information about `x`.

Consequently, with `M=m(X)`,

```text
I(X; G,C) = H(M)
V(X | G,C) = sum_m max_{x in X_m} pi(x)
```

For the uniform prior on `n` inputs, posterior guessing probability is the number
of distinct positive fiber sizes divided by `n`. These metric formulas are
standard partition-channel consequences once the observation equivalence is
established. With a known output encoding, a nonuniform key law, repeated related
queries, multiple public operations, or order-bearing artifacts, the experiment
changes and this lemma cannot simply be reused.

### AND and representation granularity

Jointly encode the four inputs of AND with a uniform permutation and independently
encode its two outputs. Fiber sizes are three and one. The canonical-table view
therefore gives posterior guessing `1/2` from prior `1/4`, and mutual information
`h2(1/4) = 0.8112781244591328` bits. Here size identifies the semantic AND outcome.
A balanced function has a single fiber size and gives zero information in this
particular single-query model, even though its encoded output is visible.

With separate input-bit flip codecs, the unique exceptional cell of the AND table
identifies both input labels; this structural asymmetry survives independent bit
keys. With the original reference backend, rows are inserted in latent order, so
the ordered mapping instead reveals the joint input permutation as well. Changing
the observer to ignore order does not remove that public information. The
experiment compares an actual canonicalized artifact construction with the
original construction.

An independent preliminary enumeration checked the posterior restriction law for
all **92 surjective functions** with input sizes one through four, under uniform
and linearly weighted full-support priors: **159,438** key/input cases and
**16,244** posterior rows. The general argument is the proof; finite enumeration
is a regression against implementation and reasoning mistakes.

## Cardinality of one observation is not its information content

For a uniform `n`-valued secret with a known injective encoding and identity-only
operations, each reachable set is the singleton `{c}`. Nevertheless there are
`n` distinguishable singleton observations and the secret is fully disclosed.
Thus the generic inequality `H(X | view) >= H(X)-log2(number of words in view)`
is false. A hidden-key experiment needs an explicit joint key/input law; merely
counting words does not supply one.

The valid general statements are

```text
H(X | V) = H(X) - I(X;V) >= H(X) - H(V)
H(V) <= log2 |support(V)|          (finite support).
```

The number of possible views is different from the number of words inside one
view. Operation-generated reachability and automorphisms preserving a public
algebra are also different notions of orbit. The canonical spine's section 4A.2
and the rekeying/closure bounds require a hypotheses-and-proof audit on this
point; none is silently repaired here.

### Individually hidden epochs can reveal everything together

Work in `GF(4)` with `a^2+a+1=0`. Let `X,K` be independent uniform field elements,
and let `R0,R1` be independent fair bits, independent of them. Define

```text
C0 = (X + K, R0)
C1 = (a X + K, R1).
```

Each epoch alone is independent of `X`: prior and posterior guessing are `1/4`,
and mutual information is zero. The pair determines
`X=(1+a)^-1(C0.first+C1.first)`, so posterior guessing becomes one and information
becomes two bits. Fresh independent keys `K0,K1` restore zero information for the
pair in this model. The within-value randomizers are independent in both cases;
that independence does not eliminate correlations in the key/codec law.

This is a finite counterexample to a transcript-length-only bound, not a claim
against a particular cryptographic rekeying protocol. Whether a manuscript's
intended extra assumptions exclude it must be checked explicitly. Any public
artifacts omitted here would enlarge the observer's view, not erase the
disclosure already present in these two tokens.

For an observer retaining history, `I(X; V0,...,Vt)` and Bayes guessing probability
cannot decrease as observations are appended. Refresh can limit additional
disclosure under stated conditions; it cannot remove information from retained
history. These are standard information/decision-theoretic facts.

## A conditional window model for native ribbon

Fix physical stored words `s_i` spanning `W` of dimension `r`. At start position
`b`, suppose a query XORs `s_b` with an independently uniform choice of the next
63 words. This is an artificial coefficient model motivated by the native
64-word band and forced leading coefficient. Let `U_b` be the span of those 63
tail words, of rank `r_b`. The conditional output law is uniform on
`A_b = s_b + U_b`, by the equal-size fibers of a linear map.

For start weights `p_b`, write `Q=sum_b p_b Uniform(A_b)`. Because `A_b` is a
subset of `W`, elementary counting and convexity give

```text
TV(Q, Uniform(W)) <= sum_b p_b (1 - 2^(r_b-r)).
```

For an actual query distribution, use its actual start weights and conditional
output laws `P_b`. The triangle inequality gives

```text
TV(P, Uniform(W))
  <= sum_b p_b TV(P_b, Uniform(A_b))
     + sum_b p_b (1 - 2^(r_b-r)).
```

The first term captures departures from the artificial coefficient model. The
second describes local span geometry. Full tail rank at every positive-weight
start is necessary and sufficient for the second term to vanish. It is sufficient
but not necessary for `Q` to be uniform: smaller affine cosets can mix to uniform
while the bound stays positive. Equivalently, uniformity of `Q` requires, for every
nonzero linear functional `ell` on `W`,

```text
sum_{b: ell vanishes on U_b} p_b (-1)^ell(s_b) = 0.
```

These are standard finite linear-image and Fourier facts. The research target is
a useful construction-specific bound or characterization, plus tests against
actual hashing. The local codec manuscript already explains why uniform band
coefficients do not automatically imply a uniform global output span. Discovering
that caveat again is not a new contribution.

### A finite-query baseline that experiments must report

A deterministic artifact queried over `N` distinct non-members has at most `N`
observed outputs. If `|W|=2^r`, its empirical law satisfies
`TV(P, Uniform(W)) >= max(0, 1-N/2^r)` solely by support size. Exact equality of
the law to uniform additionally requires `2^r` to divide `N` for uniform finite
query sampling. Use low-rank outputs for exhaustive raw-law comparisons, or
state this unavoidable floor. A large raw total variation at rank 32 and a tiny
query universe is not, by itself, evidence of a defective hash or construction.

## Full-support codec invariance as an affine-partition corollary

Let `{A_v}` be a complete partition of `F_q^M` into affine subspaces. Let `W` be
a linear subspace meeting every class. If `A_v=a_v+L_v` is hit, then its
intersection with `W` is a translate of `W intersect L_v`. The dimension
inequality gives

```text
|W intersect A_v| / |W| >= |A_v| / q^M.
```

Both sides sum to one over the partition, so equality holds for every class.
Consequently, the span of any choice of at least one representative from every
class realizes the ambient class shares under its uniform-span law. No prefix
structure, independent sampling or uniform representative choice is needed.
This is a direct corollary of elementary coset counting, not a priority claim.
It simplifies the codec manuscript's full-support sufficiency proof and shows
why that result alone is weak evidence for foundational novelty. The statement
concerns the uniform-span model; it does not establish a native query law.

### A dual criterion for robustness under every representative choice

For a complete binary prefix codec with maximum depth `L`, let `S` be the stored
classes, with repetitions allowed. Project representatives onto these `L`
coordinates. Class `v` fixes prefix `c_v` of length `ell_v` and leaves the suffix
free. Under the uniform-span model, obtaining all Kraft shares is equivalent to
the projected representatives spanning `F_2^L`: a depth-`L` leaf has mass
`2^-L`, which forces full projected rank.

Full span for **every** allowed choice of representatives is equivalent to:

```text
For every nonzero a in F_2^L, some v in S satisfies
  a[ell_v:L] = 0  and  dot(a[0:ell_v], c_v) = 1.
```

Proof: failure of full span means all selected representatives lie in a
hyperplane `ker(a)`. Such a selection exists exactly when every stored affine
class intersects that hyperplane. A class fails to intersect it exactly when
the displayed fixed-prefix condition holds. Negating this existential failure
gives the criterion. Repetitions do not improve this worst-case guarantee,
because repeated choices can coincide. They can affect probabilistic guarantees.

This elementary dual reformulation identifies a structured covering problem
for minimal robust support. It is a proposed starting point for an algorithmic
and priority investigation, not a claim that covering or robust spanning is new.

Checking a fixed support does not require enumerating all hyperplanes. For each
`t=1,...,L`, let `V_t` span the first `t` bits of stored codewords with length at
least `t`. The criterion is equivalent to `e_t in V_t` for every `t`, where `e_t`
is the last standard basis vector in `F_2^t`. To see this, group nonzero `a` by
its last nonzero coordinate `t`. Shorter classes cannot block this `a`; the
remaining condition says no vector in `V_t`'s orthogonal complement has last
coordinate one. Orthogonal duality gives the stated span test. These polynomial
rank tests verify a support; optimizing which support to select is a separate
question.

## Deletion distance equals lost baseline class mass

Assume a complete partition into affine decoder classes. Delete a set `D` of
stored row occurrences, so the span of surviving representatives satisfies
`W_D subseteq W_0`. Write `q_D` and `q_0` for the decoded **uniform-span** laws.
This deletion model does not mean deleting physical artifact bytes, and these
laws are not automatically the native query distributions.

Every class still hit by `W_D` satisfies `q_D(v) >= q_0(v)`. Apply the same
dimension inequality inside `W_0`, intersecting `W_D` with the direction space
of `W_0 intersect A_v`. A previously missed class cannot become hit. Therefore
the total-variation distance is exactly the original mass of classes lost:

```text
TV(q_D, q_0) = sum_{v: W_D intersect A_v is empty} q_0(v).
```

This is another elementary reduction. It sharpens the proposed whole-law
robustness problem to weighted loss of class hits under common row deletions.
A non-affine rejection region in an incomplete codec may invalidate the
per-class monotonicity argument; the complete affine partition hypothesis is
essential to this proof. A candidate new algorithm must be compared with this
simpler formulation and its closest weighted interdiction problems.
