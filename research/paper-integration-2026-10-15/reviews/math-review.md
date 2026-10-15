# Independent mathematical review of the integrated short paper

Date: 15 October 2026. Reviewed working tree: `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`, branch `codex/finite-trapdoor-framework`.

## Verdict

**Mathematically sound in the explicitly stated model; no consequential flaw found.** The prescribed-leaf characterization, minimum-rank construction, arbitrary consistent completion argument, unrestricted-rank sparse reduction, NP-completeness proof, and full quadratic spectrum withstand independent proof checking. No mathematical correction is required before retaining these results in a local reviewable draft. Two minor wording/citation edits are recommended below.

The initial review applies to the original bytes listed below; the closure addendum extends the verdict to the final bytes in `math-reviewed-files.json`. It is an internal mathematical review, not external peer review, a novelty certificate, a submission recommendation, or certification of every computational artifact. The manuscript remains subject to human author review and separate significance/layout/reproduction review.

## Scope and method

I read root `CLAUDE.md`, the actual integrated manuscript and bibliography, and the specified model/family and priority notes. I rederived the central arguments rather than treating the earlier derivations or their reviews as certificates. For the cited mathematical identifications, I inspected preserved AABS v3 Sections 2.3–2.4, the Geelen–Nelson introduction, Carlet Section 5.2.1 and Proposition 55, the preserved image containing Garey–Johnson–Stockmeyer Theorem 2.1, and the Rameshwar–Kashyap counting passage. The priority report supplied bounded context for the remaining literature comparisons. I did not undertake new literature discovery or claim exhaustive historical exclusion.

No new experiment, parameter sweep, enumeration, code change, manuscript edit, commit, or external action was performed. Numerical evidence is supporting finite validation, not a premise needed to complete the proofs. Existing evidence records were consulted without rerunning them.

## Proof audit

### Model and representation

The source is genuinely homogeneous: zero belongs to every source with positive probability, and no affine translation enters any construction. Independent fair seed coefficients induce the uniform image law even with redundant generators. Projection from width L to D and zero extension establish equality of both feasibility and optimum; the explicit width-L printing cost is separately charged. The tree is explicit and complete, and D is at most its number of internal nodes. Ordinary numerator/denominator bit encoding is explicit.

The two observation laws are separated correctly. A grouped total leaves a refinement unspecified; a supplied source remains easy to evaluate. The grouping/tree are fixed inside each instance and vary across instances. The text does not claim hardness for one constant finite tree, a fixed target probability, feasible-only optimization, native retrieval, or a security observer with extra timing/artifact information.

### Leaf synthesis and stopped paths

The synchronized-branch lemma follows from an onto one-coordinate projection with kernel dimension zero or one. Its law statement uses equal-size linear fibers, so all reachable length-(j−1) prefixes share the fair/deterministic alternative.

Necessity of the theorem follows: positive internal-prefix masses are actual cylinder probabilities; fair and deterministic active parents cannot coexist at a level; a deterministic graph functional extends from the current prefix space to the ambient prefix space. Its interpolation must include all active prefixes, including the origin when active.

For sufficiency, the right induction is that each actual tree node encountered at its depth has its target subtree mass. A fair product or a consistent graph step gives exactly each active split; a zero-mass parent stays unreachable. A reached leaf permanently retains its event mass. A prefix extending an already stopped leaf cannot become a later internal tree node, since prefix-tree cylinders are disjoint. Thus a choice on those stopped prefixes cannot invalidate a later active constraint. Values outside the current prefix source have no effect at all. This establishes the claimed arbitrary consistent completion without assuming that the raw source is preserved.

At every level through m an active parent exists unless m=0. Every positive depth-j node has mass 2^(−r_j), where r_j counts fair levels. A positive leaf of maximum positive depth therefore attains the smallest positive leaf mass, and the constructed dimension is exactly its exponent. Any dimension-s source gives every nonempty leaf event mass at least 2^(−s), proving minimality. Root-only and earlier-stopping positive laws cause no exception; zero tails after m cannot change any reached leaf.

The algorithm is polynomial in the actual input. A nonzero feasible leaf mass must be 2^(−e), e≤its depth, by projection rank. Reduction/checking of binary rational inputs and scaling to 2^D are polynomial ordinary bit arithmetic. The total number of interpolation rows is at most n−1. Elimination costs at most O(nD²) binary field operations. Basis updates cost O(D³), which is also O(nD²) for a complete nontrivial tree because D≤n−1. No support enumeration is hidden in this bound.

### Sparse avoidance and classification

For a dimension-r realization, the equation 1+|E∩U|=2^(r−k) is exact and implies r≥k. When h=r−k>0, each forbidden nonzero point belongs to the kernel of a uniform linear map U→F_2^h with probability 2^(−h). The strict union bound uses exactly 2^h−1 forbidden points; no independence or full-row-rank condition is assumed. An avoiding kernel has dimension at least k, so taking a k-subspace completes the unrestricted-rank converse. This closes the possible higher-dimensional escape. The probability estimate is expressly existential, as it should be.

Critical number agrees in span(E) and in the larger ambient space: direct-complement extension proves one inequality, and dim(V∩span(E))≥dim(V)+dim(span(E))−D proves the other. The empty-set convention is consistent. AABS equation (19) and Definition 4 directly support the classifier/kernel equivalence specialized to {0},E. Minimum classifier rank maximizes the avoiding dimension; it is not confused with the minimum source dimension at an already feasible fixed target.

### Explicit NP-completeness reduction

The trie follows only the listed forbidden words and zero, terminates missing siblings, and has the stated O(D(|E|+1)) node and conservative O(D²(|E|+1)) prefix-storage bounds. No ambient truth table is expanded.

A four-coloring assigns vectors in F_2² to standard basis images; edge sums avoid its kernel. Even when fewer than four colors are used, the kernel has dimension at least D−2 and contains a suitable subspace. Conversely, a dimension-(D−2) avoiding space has a two-dimensional quotient giving four colors. Adding one universal vertex gives the valid ordinary 3-colorability to 4-colorability reduction; the preserved GJS Theorem 2.1 states the requisite NP-completeness premise.

The target (2^(D−2)−1)/2^(D−2) has O(D) ordinary bits. The supplied-basis verifier solves affine prefix-fiber consistency systems and uses the correct nonempty-fiber mass 2^(−projection rank). Summing at denominator 2^D stays polynomial. The basis certificate is at most D² bits. Therefore general and dimension-bounded decisions are NP-complete; optimum-or-infeasible computation is NP-hard. The text correctly declines stronger fixed-target, feasible-promise, approximation, and unconditional P-versus-NP separation conclusions.

### Quadratic spectrum and rank gap

For a restriction Q with Q(0)=0, its alternating polar form has even rank 2s. Expanding the squared sign sum and summing the polar characters gives S²=2^r sum_(a in R)(−1)^Q(a). Q restricted to R is linear. Thus either the law is balanced or its bias has magnitude 2^(−s); the nonconstant unbalanced cases require r≥2s. This agrees with Carlet's inspected proposition. The origin condition removes the constant-one possibility, and s=0 contributes only zero or one-half.

The first s hyperbolic coordinate pairs attain each lower branch in dimension 2s. For the proposed upper-branch plane, a, b, and a+b have pair contributions 1, 1, and 1 respectively. Its sign bias is −1/2. Orthogonally adjoining s−1 disjoint coordinate pairs multiplies this by 2^(−s+1), yielding dimension 2s and bias −2^(−s). It uses s+1 ambient coordinate pairs, exactly the s<m restriction. At s=m, dimension at least 2m forces the whole ambient space, whose bias has positive sign, excluding the missing upper endpoint. This proves both completeness and every listed minimum rank without affine normal-form transformations.

At m=2 the full source has six ones, giving 3/8. Rank below three fails the denominator condition, and rank three cannot have weight three by the quadratic formula; rank four attains it. In general (2^m−1)/2^(m+1) has reduced denominator exponent m+1 for m≥1 and minimum rank 2m. Hence the additive gap m−1 is unbounded. The full explicit tree is exponentially large in m, which the manuscript states; there is no succinct-input complexity conclusion or universal approximation bound.

## Worked examples and sampling interpretation

The stopped-path example has fair levels one and two, with only active parent 11 at level three. Both proposed functionals give zero on 11; their disagreements occur only below stopped leaves 01 and 10. Both rank-two laws are as stated.

The depth-two mixed-split example violates synchronization. The depth-three support {000,010,100,111} induces the four inconsistent AND interpolation equations as stated. Both examples remain ordinary dyadic-sampling laws.

The 3/4 grouped example has a feasible full-plane law. The three positive free-tree homophone masses 1/2,1/4,1/4 cannot occur at equal-depth leaves of a uniform linear source because every occupied full-depth leaf has the same mass; an unused fourth leaf may have zero mass. Thus rejection of one refinement does not decide grouped infeasibility.

Pruning zero branches and contracting deterministic edges of a feasible leaf law preserves distinct positive leaves, since their divergences are fair. Their resulting fair-bit depths are exactly −log2(q(v)). Consequently maximum seed cost k, expected fair-bit cost H(q), and expected physical-coordinate reads sum q(v)ell_v are correctly distinguished.

Finite-count sanity checks are consistent: 1,024·374=382,976 graph/source pairs; on five vertices only K5 needs more than four colors; the m=0,1,2 source counts sum to 1+5+67=73; the rank-three refinement count is C(6,3)C(10,5)=5,040, with C(6,3)C(9,5)=2,520 omitting zero. For m=3 the spectrum has seven entries. These arithmetic checks do not replace the separate reproduction audit or certify the implementation's reported exhaustive outcomes.

## Minor recommended edits

1. In the construction/bit-cost paragraph, replace “solve each homogeneous interpolation system” with “solve the interpolation equations for each homogeneous linear functional.” The equations in the coefficients h_j have potentially nonzero right-hand sides b(a), so the system itself need not be homogeneous. The mathematics already uses the correct equations; this is terminology only.
2. Split the joint Devroye/Saad citation so “Chapter XV, Sections 2–3” attaches only to Devroye. Saad is a separate article, so a shared chapter locator is ambiguous. This affects source navigation, not the sampling argument. The coordinator has already independently proposed this edit.

No consequential correction, extra experiment, or expanded research cycle is requested. A later source edit should be recorded against the hashes below; content-changing edits require proportionate rereview. A display-only split of the two worked-example source sets does not alter this mathematical verdict.

## Reviewed file hashes

- `research/papers/canonical-prefix/revision-2026-10-15-grouped/paper.tex`: SHA-256 `8fe9bc812b297072255f3d24f0d2f857bc104c99423bb1af3dc640fe3c60e735` (28891 bytes).
- `research/papers/canonical-prefix/revision-2026-10-15-grouped/references.bib`: SHA-256 `73da578cba883be4640a12015300c86aed7be0061695f8fb3a06aed5bebe8c16` (4683 bytes).

## Closure addendum: final prose and citation changes

I reread the changed contribution paragraph, stopped-path example and display,
construction terminology, separated sampling citations, AABS attribution,
and finite-evidence paragraph. Both minor findings above are **resolved**:
the manuscript now speaks of interpolation equations for a homogeneous
functional, and the chapter locator attaches only to Devroye.

Giving mass 1/4 to the first four named leaves and zero to 111 specifies
exactly the originally reviewed law. The vertically split source display
preserves both sets. The revised contribution and AABS paragraphs accurately
separate the established avoidance/classification threshold from the
arbitrary-rank probability extraction and explicit-trie encoding. The final
evidence paragraph correctly assigns general claims to proofs and bounded
validation to finite checks. No new mathematical assertion or changed
assumption requiring a new proof was introduced by these edits.

**Final verdict: mathematically sound in the stated model; no consequential
flaw found and no open mathematical correction requested.** This remains an
internal review, without novelty, external-peer-review, submission-readiness,
or acceptance certification. No new research, experiment, or test was run for
this closure.

Final reviewed hashes (the original hashes above are retained for provenance):

- `research/papers/canonical-prefix/revision-2026-10-15-grouped/paper.tex`: SHA-256 `2e33e25d0bd01d69ed5fe1a24bca7a7cd27a0afa2a7cdafd4fb4d0b153822766` (29127 bytes).
- `research/papers/canonical-prefix/revision-2026-10-15-grouped/references.bib`: SHA-256 `73da578cba883be4640a12015300c86aed7be0061695f8fb3a06aed5bebe8c16` (4683 bytes).
