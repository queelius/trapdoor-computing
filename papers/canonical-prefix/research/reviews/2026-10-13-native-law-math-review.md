# Independent mathematical review: native laws after logical deletion

Date: 2026-10-13. Reviewer: independent review agent. Worktree baseline:
`c61df92`; native source pin `be92fa6f1ea982f0758851e830e3a9aee94ee357`.

**Verdict: accept the corrected derivation as a conditional finite-family
certificate and construction-specific structural analysis.** No outstanding
mathematical must-fix issue was found in the reviewed scope. This does not
establish native small bias, a useful bound for every query law, a new general
Fourier theorem, or novelty over the literature. The native experimental
implementation and its numeric results require their separate audit.

Reviewed: `research/derivations/native-law-deletion.md`, the shared-hash
obstruction in `2026-10-13-native-law-prior-art.md`, the conditional window
section of `research/theory-notes.md`, and
`2026-10-13-deletion-native-mapping.md`. I independently inspected the literal
row mapper and elimination/back-substitution in
`papers/codec-controlled-retrieval/artifact/include/lapidary/retrieval/ribbon_retrieval.hpp`
and the Naor–Naor primary source. No production helpers were imported by the
independent checker below.

## Proof audit

1. **The `g/R/B` decomposition is correct.** Applying a character to the raw
   XOR output gives `sigma_s(a) beta_s(h_s(a))`. A zero mask contributes exactly
   its forced-word sign; the absolute sum of remaining signed expectations
   bounds `|b-g|`. This needs the actual artifact's mapper, actual query law,
   and positive-start conditional laws, but no randomness or independence
   assumption. Exact unconditioned `J_s` counts correctly avoid division at
   zero-weight starts. `B=min(1,|g|+R)` bounds the absolute output parity.

2. **The corrected Fourier TV chain is valid.** Orthogonality gives the
   squared L2 energy, and Cauchy–Schwarz gives the stated half-square-root
   bound. A nonzero functional gives the lower bound by testing its zero
   fiber. The exact universal cap against the uniform law on `W` is
   `kappa=1-1/|W|`. The rank-zero empty maximum convention is now explicit.
   The additional bound
   `TV(Q,U)+0.5 sqrt(sum R(a)^2)` follows from the same Fourier argument for
   `P-Q` followed by triangle inequality, capped at `kappa`. It retains
   cancellation in ideal geometry and is a valid optional improvement.

3. **The simultaneous deletion and union-mask arguments are correct.** For
   a fixed common key law, the pair `(returned seed, physical cell count)`
   determines the mapper under the pinned implementation. Within such a
   group, starts, conditional tails, and parity biases are shared. A bound
   over the union of actually exposed masks therefore covers every declared
   artifact. Taking the maximum certificate remains valid for selection
   after observing those artifacts. It says nothing about an untested family,
   future seed, changed mapper, new representatives, or different query law.
   A failed requested build is outside this successful-artifact theorem and
   prevents describing its conclusion as an unconditional deletion contract.

4. **The sparse-mask sufficient condition is code-backed.** Every logical
   row installs at most one pivot. The solution vector starts at zero and
   back-substitution writes only pivot cells. Hence at most `n` physical
   words are nonzero, even when RHS values repeat, some rows are dependent,
   or pivot solutions themselves vanish. Every exposed tail mask consequently
   has weight at most `min(n,63)`. This is not a guarantee of small parity
   bias. Its RHS independence is for a fixed mapper; changed success/retry
   behavior may change that mapper.

5. **The decoder annihilator expression is exact.** An affine prefix leaf
   intersected with a linear span is either empty or an affine subspace.
   Expanding its indicator using the annihilator in the dual of `W` gives
   exactly the stated coefficient and phase. Counting ambient masks without
   deduplicating their restrictions to `W` would be wrong; the formulation
   avoids that error. The triangle bound over leaves and the minimum with
   the raw certificate are valid. The before/after transfer bound needs the
   same decoder and query law. Separate leaf identities are retained when
   semantic labels repeat, as stipulated.

6. **Both emitted one-row forms are correct.** The default bridge allocates
   65 cells for one row. The forced leading coefficient installs the sole
   pivot at training start zero or one; every free cell stays zero. Thus the
   two output laws are exactly `Pr(Y=v)=p0` and
   `Pr(Y=v)=p1+p0(1-beta)/2`, respectively. Their TV formulas and epsilon
   interval follow directly. The second placement has deviation `1/4` for
   balanced starts and a fair conditional active parity. The proof does not
   claim that every finite training-key sample realizes both starts, or that
   actual conditional tails are fair.

7. **Success conditioning is treated correctly.** A balanced average of
   opposite fixed-artifact laws can become biased when success selects one
   law. The generic bound `Pr(bad|success)<=min(1,alpha/s)` is correct, and
   an all-deletion statement needs the joint success event or pointwise
   verification. A deterministic mapper and related seeds do not inherit
   the fresh independent random-function argument merely from distinct
   textual key prefixes.

The deterministic-start lower bound also checks out:
`(|g|-u)_+/2 = (2 max(d_plus,d_minus)-1)_+/2`. Equal local ranks can hide sign
cancellation, so the displayed geometry witnesses are useful. Their express
separation from emitted native artifacts is necessary and present.

## Shared 64-bit mapper obstruction

The prior-art report's local deduction is correct. Odd multiplication modulo
`2^64` and XOR with a right shift are bijections. Under the stated added
uniform-`h` idealization, dropping one output bit gives a marginally uniform
63-bit tail. Conditioning on start `b` leaves exactly `2^32 k_b` possible
inputs, so the number of conditional tail outputs is at most that count.
Testing their support yields the stated TV lower bound. The entropy argument
is also correct: independence with a uniform tail requires joint entropy
`63+H(B)`, which exceeds 64 when `H(B)>1`.

This is **only a coefficient-law obstruction**. A linear projection onto the
stored word span can discard all the detected dependence. The independent
checker includes a two-bit coefficient distribution with TV `1/2` from
uniform whose one-bit raw output is exactly uniform. Thus neither the support
nor entropy argument supplies a raw-output-TV lower bound. The prior-art
report explicitly preserves this distinction, and its calculation does not
assume that the actual finite key law produces uniform fingerprints.

## Correction made during review

The initial display incorrectly chained the untruncated quantity
`0.5 sqrt(sum b(a)^2)` below a certificate clipped at one. At rank three, a
point-mass output has seven unit biases, TV `7/8`, and untruncated squared
bound `7/4`; the intermediate bound exceeds one. The parent had already
flagged this issue. The author corrected both intermediates to use the
sharper uniform-reference cap `7/8` in that example. I verified the corrected
display, explicit rank-zero convention, and the explanation that the cap
uses a uniform reference. The concluding impossibility claim was also
qualified to unrestricted query laws, with no impossibility asserted for the
experiment's particular predeclared 65,536-key universe.

## Established tools and contribution limits

The Fourier identity, L2-to-TV inequality, parity pullback, affine-coset
indicator expansion, contraction, triangle inequality, and simultaneous
finite maximum are standard tools. I independently opened
[Naor–Naor, *Small-bias probability spaces*, §2](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf)
and verified its character setup and L1 variation convention; the factor
one half used here is appropriate for TV. This review did not independently
repeat the entire search or inspect all other cited primary papers.

The retained construction-specific work is the mapping of those tools to
actual Ribbon windows and artifact groups, the sparse-mask deduction from
zero free cells, the exact one-row output forms, and the precise boundary
between native observations and idealized span laws. These are legitimate
research artifacts without implying a new general theorem. A realized-mask
certificate may be useful computationally, but computing all signed output
biases exactly is just reconstructing the observed output law in Fourier
coordinates. No unconditional distribution-quality theorem for the pinned
fingerprint/mixer was established.

## Independent validation

Executed from the research worktree:

```bash
python3 research/reviews/native-law-review-checks.py
```

Result: **pass**. The checker uses only Python standard-library exact
fractions, direct counting, raw integer XOR, and independently selected
restricted characters. Its retained output is
[`native-law-review-checks.json`](native-law-review-checks.json).

- 3,072 exhaustive layout/law cases: all five-word layouts over two-bit words,
  with three declared finite feature laws, including point masses and absent
  starts. These check the character decomposition, ideal-law coefficients,
  reconstruction, deterministic lower bound, raw and decoder bounds,
  annihilator intersections, and the optional exact-geometry perturbation
  bound.
- 18 union-mask checks across the shared feature-law groups and 12,288
  physical sparse-mask checks.
- 510 exact native-width one-row cases over enumerated start and active-bit
  frequencies.
- 326 positive-start reduced-width shared-mapper cases, verifying permutation
  mixing, conditional support counts, and the support TV obstruction.
- Explicit clipping, coefficient-projection, and success-selection witnesses.

Reduced bandwidth and synthetic coefficient laws test algebra, not the
native hash's distribution on real key populations. The sparse-mask checks
validate the mask consequence; the pivot-count premise was checked directly
against native source. This review makes no claim about C++ branch coverage,
future deletions, production regressions, or the native experiment results.
The parent task owns unit/integration runs, coverage, and native report audit.

## Final dossier and prospectus scope check

The independent mathematical reviewer also read the final native-law dossier
and updated doctoral prospectus against the accepted derivation and retained
results. The review accepts their distinction between conditional improvement,
finite-family exact deviations, structural certificate slack and unresolved
predictive value. It found no new-theorem, all-keys or construction-average
claim. The fixed-192-cell proposal correctly checks returned seeds before
asserting a shared mapper.

The reviewer requested one refinement to the next goal: a certificate above 1/8
cannot show that pivot rearrangement prevents every useful guarantee. The parent
revised both documents to require an actual same-mapper threshold violation for
that negative conclusion, or explicitly bound a negative finding to the tested
certificate. A slack-only or inconclusive outcome remains valid. This is a
resolved wording finding; the proposed control has not been executed.
