# Independent review: canonical realization of prefix-decoded subspace laws

Date: 2026-10-13. Reviewer: independent delegated review after the historical-family audit. Reviewed `/tmp/prospectus-canonical-realizability.md` in full; SHA-256 at review was `eac177f87a3f7f463394459e51c6193d3a6f1ba527519881e4154424c7875c3e`. Also inspected `papers/codec-controlled-retrieval/paper/codec_retrieval.tex:236–255,1161–1184`, `source/construction-note.md:828–850`, and `FINDINGS.md:91–107` in `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`.

**Verdict: accept the theorem and sharp generator-count corollary under the stated prefix-code/free-label model.** I found no mathematical correction to the filtration argument. The one requested clarification is to state explicitly that each leaf has a distinct label and its own zero-padded canonical representative. Merging several formal reject leaves into one label with one representative is outside this theorem. Fixed training labels and forbidden reject rows are consequential limitations, correctly identified in the proposed report.

No repository sources were edited or built. Independent exact Python snippets were run transiently; this report is the sole saved artifact for this review.

## Hypotheses that carry the result

1. A finite complete binary prefix tree partitions all of `F_2^L` into its leaf cylinders. Distinct leaves are distinct decoded labels. More narrowly, completeness may be replaced by every point of the particular witness subspace reaching an allowed leaf.
2. The canonical representative of a leaf is its prefix followed by **zeros**, in the same coordinate order used for decoding. Arbitrary choices of one representative per class are not the asserted construction.
3. The input law is exactly uniform on a linear subspace `U`. The output target is the leaf-label law of that random vector.
4. Stored labels and rows may be replaced freely. New stored labels can come from any leaf hit by `U`, including labels absent from the original generator list. The theorem preserves the decoded random law, not the training relation or its per-key outputs.
5. The span model is abstract. No conclusion follows here about native Ribbon free-variable choices, physical solution-row span, nonmember coefficient law, or artifact/transcript disclosure.

The manuscript's prefix codec has one codeword per logical value and zeroes low bits, so these hypotheses match its natural complete-codec interpretation. Its generic codec definition alone is broader and is insufficient for the theorem.

## Check of the adapted-basis proof

For each integer `j`, the set `S_j={u in U: ell(u)>=j}` need not be a subspace. The proof correctly takes its span `H_j`. The essential extra property is that the basis of `H_j` consists of actual vectors of `S_j`; an arbitrary flag-adapted basis drawn only from `H_j` would not suffice.

Processing original vectors in decreasing decoded length supplies this property. When all vectors of length at least j have been processed, retained vectors are independent and span every vector of `S_j`, so they form a basis of `H_j`. Later retained vectors have length below j and do not change that selected set. Equivalently, each stage extends the previous basis using generators from `S_j`, which is possible because `S_j` spans `H_j`.

Define `T` on the resulting basis by replacing each basis vector with its zero-padded leaf prefix. For fixed `u` and coordinate `j<=ell(u)`, expand u in the selected basis of `H_j`. Each basis vector in that expansion has decoded length at least j, so zero-padding leaves its jth coordinate intact. Therefore `T(u)_j=u_j`. This works separately for every coordinate through `ell(u)`; no common expansion across all j is needed.

The entire reached prefix is consequently unchanged. Prefix freeness ensures that `T(u)` reaches precisely the same leaf. Thus T is linear and decode-preserving pointwise. Its image of a uniform finite-subspace distribution is uniform because all nonempty fibers are cosets of the same kernel. This last step is necessary: merely showing that the image spans canonical words would not establish the law.

Selected generators lie in supported leaves because the selected original basis vectors belong to U. Duplicate canonical images or zero images cause no problem for the theorem; they can be removed after the map is constructed without changing its image span.

## Sharp count and degenerate cases

Let m be the deepest leaf reached by U. Truncating every vector to m coordinates and zero-padding preserves decoding **pointwise**: every reached leaf has length at most m. The projected subspace has dimension `r=rank(pi_m U)` and a hit leaf at depth m contains exactly one projected point. Its mass is `2^-r`. Every other hit leaf has mass `2^-rank(pi_ell U)`, at least `2^-r`. Hence `k=-log2(min positive mass)=r`.

Applying the canonical theorem to this projected witness yields dimension at most k. Conversely a mass `2^-k` cannot occur under a uniform subspace of dimension d<k, since its nonzero masses are integer multiples of `2^-d`. Therefore canonical image rank, minimal realizing dimension, and minimal nonzero canonical generator count are all k. This is a sharp existence/count result once a law is known to be realizable, not inverse synthesis from the masses alone.

- **Root leaf:** if its length is zero, there is only that leaf; `T=0` is valid and the law is a point mass. The deepest-hit projection has dimension zero.
- **Zero-dimensional U:** U is `{0}`. The empty basis and map are legitimate. The decoded value must be the zero-word leaf, whose canonical word is zero.
- **Nonempty storage requirement:** k=0 uses a single zero canonical row if an empty store is operationally disallowed. The statement about zero nonzero generators remains true.
- **Incomplete codec with no reject mass:** the proof works if every point of U reaches a valid leaf; transformed points stay there. This condition is stronger than merely requiring the originally stored rows to be valid.
- **Reject rows forbidden:** the proposed three-leaf witness correctly refutes the unrestricted conclusion under this constraint.

## Scope clarification: aggregated reject labels

The report should explicitly distinguish leaves from coarser logical output labels. Suppose the four depth-two leaves are `00,01,10,11`, with `00` labeled A and the other three merged into one reject label. Give A the canonical word `00` and the reject label the single canonical word `01`. Uniform `F_2^2` yields the logical law `(1/4,3/4)`. The only span generated by these canonical representatives with nonzero rank is `{00,01}`, yielding `(1/2,1/2)`. Thus the theorem is false for this more general decoded-label partition.

Applying the theorem before merging, with a separate canonical word for every completed leaf, remains valid if all required representatives may be stored. The original report's one-prefix-per-v notation appears to intend this leaf-level model, so this is a clarification rather than a counterexample to its intended theorem. The assertion that every positive mass is a reciprocal power of two also belongs to the leaf-level model, not an arbitrary merged-output law.

## Independent exact checks

I used two separate finite procedures, with ordinary most-significant-bit string prefixes; I did not reuse the author's test code.

**Direct law-set comparison:** enumerate all subspaces of `F_2^d`; separately form every reachable span of a subset of the canonical leaf words by dynamic programming; compare their sets of exact rational decoded laws. For every law, also record the minimum rank among canonical spans and compare it with `-log2(min positive mass)`. This tests the existence conclusion without relying on the adapted-basis algorithm.

| Maximum depth d | Complete trees, including root | Subspaces | Tree/subspace pairs | Outcome |
| --- | ---: | ---: | ---: | --- |
| 0 | 1 | 1 | 1 | Law sets equal; sharp rank |
| 1 | 2 | 2 | 4 | Law sets equal; sharp rank |
| 2 | 5 | 5 | 25 | Law sets equal; sharp rank |
| 3 | 26 | 16 | 416 | Law sets equal; sharp rank |
| 4 | 677 | 67 | 45,359 | Law sets equal; sharp rank |

**Pointwise map check:** for the same 45,805 pairs, build a map dictionary by adding independent original witness vectors in descending leaf length and propagating their canonical images by XOR. Check (a) every u in U is represented, (b) `T(u+v)=T(u)+T(v)` for every pair, (c) pointwise decoded-label equality, (d) equal fiber sizes, and (e) equality of spans at every length threshold. All checks passed. Image dimension decreased in 4,153 pairs; those cases confirm why injectivity must not be assumed in the main theorem.

**Fixed-label obstruction:** for `{A=00,B=01,C=1}`, legal C rows `10,11` yield `(1/4,1/4,1/2)`, whereas repeated canonical C rows `10` yield `(1/2,0,1/2)`. If B is forbidden as a stored reject label, all canonical spans using only A and C miss the target. Both were checked exactly.

The minimality argument is correct: a complete binary tree of depth at most one has only the root or the two single-bit leaves; with two leaves completeness forces this latter tree. One generator gives only `{0,x}`, so its decoded law is determined by its label and the zero-word label, unchanged by canonicalization. Thus depth two, three leaves, and two rows are individually minimal for the fixed-label gap. The distinct-label variant `{A=0,B=10,C=11}`, with rows `01,10`, is also correct.

**Failed direct inverse greedy:** checked the given depth-four tree and all three generating sets exactly. Target and corrected canonical witness have law `(1/4,1/8,1/8,1/8,1/8,0,1/8,1/8)`. The stated greedy selection has `(1/4,1/4,0,1/4,0,1/8,1/8,0)`. This refutes that greedy heuristic; it does not establish hardness of inverse synthesis.

## Constructive complexity and effect on the agenda

The proposed affine-fiber implementation is sound. A nonempty leaf fiber is `u0+K`; the actual points `u0,u0+k1,...,u0+kt` span the fiber's linear span because they recover both u0 and every kernel direction by addition. Processing these points by descending leaf depth therefore gives the same `H_j` spans. Feeding bare kernel directions into the weighted procedure would be wrong because they can reach shorter leaves. The report correctly warns against that shortcut.

For an explicit leaf list and a supplied basis of U, linear-system solving plus at most O(L) candidate points per leaf gives a straightforward polynomial construction; `O(n L^3)` field operations is a reasonable naive upper bound. This includes input/witness dimensions, not an exponentially succinct tree representation. The construction does not decide whether a proposed probability vector is realizable.

The general canonical-subset coincidence question in `source/construction-note.md:840–846` is resolved affirmatively for complete all-valid prefix codecs with free labels. Research notes should no longer use this particular unrestricted gap as the main obstacle. Prescribed training labels, representative restrictions, forbidden reject rows, inverse-law synthesis, and correspondence with actual native query laws remain separate questions. Correctness of this elementary linear-algebra application does not itself establish external novelty.
