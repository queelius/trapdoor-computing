# Independent mathematical review: fixed-label feasibility and deletion loss

Date: 2026-10-13. Reviewed on `codex/finite-trapdoor-framework`, baseline
`198228a`, in `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`.

**Verdict: accept the stated mathematical claims within their explicit scope.**
No must-fix mathematical error or counterexample was found. This verdict covers
the proofs in [fixed-label-feasibility.md](../derivations/fixed-label-feasibility.md),
the minimum-realization argument reused from
[canonical-realizability.md](../derivations/canonical-realizability.md), and the
theorem-match wording in the
[prior-art review](2026-10-13-fixed-label-prior-art.md). It does not certify
historical novelty, an inverse-law algorithm, native Ribbon query behavior, or
the implementation and coverage claims of the separate full experiment.

## Proof audit

1. **Partial independent-transversal criterion: correct.** Tagging candidates
   by row slot handles identical vector values without confusing them with
   independent elements. In Edmonds' minimum, the partition rank of the
   complement counts precisely the nonempty fibers not wholly included in the
   chosen ground subset. Taking whole fibers attains the bound. A basis-sized
   partial selection can be completed because every fiber is nonempty and is
   contained in `U`. Thus redundant rows, zero fillers, `m>d`, `m=0`, and
   `d=0` behave as stated. Nonemptiness is a separate necessary condition; the
   text correctly retains it.

2. **Grouped quotas and affine actual-point compression: correct.** Filling
   every copy of an already included identical fiber only lowers the subset
   objective, giving the grouped formula. For `p+K`, the points `p,p+k_j`
   generate both `p` and every `k_j`, so they preserve each fiber span and
   hence every union span. They remain actual legal points. A zero-only fiber
   must remain available even though its rank is zero. The polynomial claim
   is correctly confined to explicitly represented affine constraints and
   the relevant input/output sizes. Compression is not asserted to preserve
   robustness, and the provided counterexample is valid.

3. **Collapse to stored-depth inequalities: correct.** For a nonempty slot
   subset with shallowest depth `ell`, one shallowest fiber supplies the
   entire kernel `K_ell` by differences. All other fiber directions lie in
   this kernel. Quotienting by it gives exactly the listed truncated prefix
   vectors, proving equation (3). For fixed `ell`, equation (1) becomes
   `m-|J|+rank(prefixes(J)) >= r_ell`. Adding any eligible long-row prefix
   increases list size by one and rank by at most one. Therefore the largest
   eligible set `I_ell` is hardest, even with repeated prefixes or zero
   prefixes. The empty subset supplies the separate condition `m>=d`.
   The argument includes depth zero and arbitrary ambient depth.

4. **Realizability-promised law criterion: correct.** For any witness, let
   `h` be the deepest hit leaf. Monotonicity of prefix rank implies that the
   smallest positive leaf mass is `2^{-r_h}`. Projection to `h` followed by
   zero padding preserves each point's reached prefix; it cannot newly reach
   a deeper leaf, because every projected point comes from an original point
   that already stopped by depth `h`. The image therefore realizes the law
   in dimension `k=r_h`. Integer point counts give the matching lower bound.
   Positivity and masses at stored depths then provide precisely the data
   needed to apply Theorem 2 to any minimum-dimensional witness. This proves
   the existence claim without choosing a particular witness orientation.
   It does not produce a witness from a bare promised law. An arbitrary
   nonrealizable law is explicitly outside the corollary; the supplied
   `q=(0,1)` boundary example is valid.

5. **Nested-space TV and exact preservation: correct.** If an affine cell is
   described by `Ax=b`, its nonempty intersection probability under uniform
   `W` is `2^{-rank(A|W)}`. Restriction to `V<=U` cannot increase this rank,
   so a still-hit cell never loses mass. All negative probability changes
   are consequently complete losses of baseline-hit cells, proving (5).
   Distinct leaf identities are essential. For a prefix partition, equality
   of laws forces the correct mass at a deepest hit leaf and hence the full
   projected rank there. Inclusion converts rank equality to equality of
   projected spaces. Conversely that projected space determines every
   reached leaf. Thus (6) is an equivalence, not merely a sufficient test.

6. **Deletion onset and coding orientation: correct.** A deletion lowers
   projected rank precisely when a nonzero functional vanishes on all
   retained columns. Its evaluations are a nonzero codeword supported on
   deleted positions. Minimum weight therefore equals the first positive-TV
   deletion budget. The matrix has representatives as columns, as required;
   it is the generated code's minimum distance and the column matroid's
   cogirth. Rank zero gives no positive-loss deletion budget. Higher rank
   deficits correspond to generalized support weights, with the dual-matroid
   orientation used in the review.

7. **Parity obstruction and losses: correct.** At `m=d+1`, full rank leaves
   a one-dimensional relation space. Survival of every single deletion
   forces that relation to use every coordinate. Since each row starts with
   one, the relation has even support. This forbids `d+1` for even `d`.
   The odd-dimensional circuit construction and the even-dimensional
   circuit-plus-duplicate-pair construction meet the bounds, including
   `d=1` and `d=2`. Below the robust threshold, a damaging single deletion
   gives a hyperplane still containing a one-leading vector when `d>=2`.
   Its zero-leading slice has dimension `d-2`; exactly half of the baseline
   zero-leading singleton mass is lost, giving TV `1/4`. The one-row,
   one-dimensional exception gives `1/2`.

8. **Rank profile does not determine positive-loss magnitude: correct.**
   In the displayed three-row store, retaining printed `100` or `110`
   gives rank one at all three prefix depths. The surviving nonzero points
   hit different leaves, producing TV `1/4` and `3/8`. This is a within-store,
   equal-budget comparison. It does not imply complexity or novelty of the
   remaining optimization question.

## Classical-result wording

I independently opened the cited primary documents on 2026-10-13. Welsh's
Section 2, p.1324 explicitly attributes the partial-transversal extension to
Perfect; Theorems 3–4 use repeated copies for quotas. This supports describing
Theorem 1 as a classical partial-transversal specialization.
[Welsh, publisher PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/F01356CBECD75DDB09C199FBCF127380/S0008414X00042735a.pdf/transversal-theory-and-matroids.pdf).

Bérczi et al., Theorem 2.1 gives the exact Edmonds common-independent-set
minimum used in the proof.
[Bérczi et al., author preprint](https://arxiv.org/pdf/2209.14516).

DiPasquale et al., Section 2.2, Theorem 2.1 and Remark 2.3 identify code support
weights using parity-check ranks and the dual code matroid. This agrees with
the review's deliberate transpose/dual distinction.
[DiPasquale et al., primary preprint](https://arxiv.org/pdf/2406.13658).

The wording makes no priority claim for the prefix specialization, parity
example, or severity optimization. That is appropriate. I did not repeat the
global literature search or claim direct inspection of the original Rado,
Perfect, Edmonds, or Wei papers.

## Independent bounded probes

The new [probe script](fixed-label-review-checks.py) imports neither production
code nor the existing theory-check script. It explicitly forms finite point
sets by XOR, enumerates attainable spans, and counts decoded masses with
exact `Fraction` arithmetic. It is a counterexample probe, not a proof.

Command executed successfully:

```bash
python3 research/reviews/fixed-label-review-checks.py
```

The retained [JSON report](fixed-label-review-checks.json), seed
`13720261013`, records zero mismatches across:

- 400 arbitrary-set rank cases, including possible empty fibers;
- 400 supplied-prefix cases with ambient depths up to seven;
- 2,360 nonempty prefix-union identities;
- 300 realizability-promised fixed-law cases with ambient depths up to four;
- 13,079 deletion cases and 150 code-distance/onset comparisons;
- 1,229 spanning row multisets in the parity family through dimension four;
- independent checks of both the compression robustness gap and the
  equal-rank/unequal-TV example.

The independent parity minima are `2,4,4,6` for dimensions `1,2,3,4`.
Compression changes the optimum single-deletion TV from `0` to `1/4` in the
given example; the unequal-TV pair gives `1/4` and `3/8`.

## Scope to retain in subsequent work

No revision is required for mathematical acceptance. Preserve the following
boundaries in any later summary or manuscript promotion: uniform sampling
from a logical row span; distinct affine leaf identities for (5); full
unrestricted prefix fibers for Theorem 2 and Corollary 2a; an explicit
realizability premise for Corollary 2a; and a supplied witness for the
polynomial representative-construction claim. Solving inverse realizability,
optimizing severity, and choosing a different realizing witness remain
separate tasks. A future optimization statement should explicitly say
whether its supplied witness is fixed as the required span or is merely an
initial feasible law witness.

Only this review and its two standalone probe artifacts were written. No
derivation, manuscript, source catalog, archive, or original checkout was
edited; no commit was made.
