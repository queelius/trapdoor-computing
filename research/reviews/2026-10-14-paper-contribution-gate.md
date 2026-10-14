# Independent contribution gate: one bounded paper

Date: 2026-10-14. Reviewed at worktree baseline `4655d2b`. This is an internal
scientific assessment, not external peer review or an acceptance prediction.
Only this review was written; no experiment, manuscript edit or commit was made.

**Decision: reject the native-rebuilding study as the lead for the proposed
research paper; give a bounded go to a compact theory note on canonical
realizations of prefix-decoded linear sources.** The backup has a precise,
general theorem and constructive result that the inspected prior-art records
do not subsume literally. That is enough to justify writing one modest note,
not enough to assert historical priority or promise peer-reviewed publication.
Do not launch another experiment or enlarge the research program for this pass.

Elementary proofs and unresolved priority are not a joint disqualification.
The native candidate's
problem is the combination of a directly known mathematical method, no measured
computational benefit, and narrow empirical scope. The backup is different:
there is a specific theorem-level distinction whose mathematical content can
be stated independently of the author's previous unpublished model.

## 1. Native rebuilding: useful evidence, insufficient lead contribution

The strongest accurate one-sentence claim is:

> For four pinned banded-retrieval fixtures and a fixed finite nonmember query
> law, keeping physical geometry and the actual mapper unchanged makes all
> 256 single-deletion rebuild comparisons small and certifiable, including
> strongly biased laws whose separate-artifact error bounds are ineffective.

That is a coherent construction-specific observation. An outside reader who
uses retrieval answers outside the stored domain as a probability generator
could use the warning: logical representative spans do not determine those
answers; physical windows, mapper identity, and free-variable choices matter.
The matched controls and exact signed evaluation make the evidence substantially
better than an unsupported assertion of uniform nonmember answers.

The existing result menu is adequate to explain this observation:

| Result | Defensible interpretation |
| --- | --- |
| Exact affine-prefix Fourier expansion; A and coupled B bounds | Standard Fourier expectation, TV duality and triangle inequalities, specialized to the decoder |
| Difference-word rank at most the number of deleted equations | Elementary zero-free Gaussian-solution invariant, restricted to successful builds with a common mapper |
| All 256 fixed192 comparisons pass 1/8; maximum B `8343/131072`; actual maximum `365/16384` | Exact finite-family fact under the declared query law |
| All 128 default concentrated comparisons violate 1/8 | A matched negative control when default resizing changes the mapper |
| Stable concentrated laws remain roughly 0.435–0.455 from uniform-span laws | Stability and marginal uniformity are different properties |
| Same 57,781 nonzero parity-mask keys for A, B and exact Fourier; B slower | No demonstrated computational advantage for the proposed certificate |

The reduction is direct. If a decoder event has character coefficients `c`,
its probability is the linear functional `sum c J`. The before/after event
difference is `sum (c_after-c_before) J`; replacing signed summands by absolute
values gives B. The exact evaluator retains the signs. Algebraic independence
from output counts does not make the coefficient bank a cheaper source of
information: here the bank contains what exact evaluation needs, and the matched
measurement confirms that cost objection. An application of this identity can
still be publishable, but the identity itself supplies no substantial new
theorem claim.

Three qualifications materially limit the empirical contribution:

1. The 256 comparisons are all deletions of four fixtures, not 256 independent
   workload families. Rank-three values, one four-leaf decoder and 65,536 fixed
   keys establish a finite control, not a typical-build or deployment claim.
2. Every ideal span-law deletion loss is zero. On this family, certifying
   prediction error is certifying the actual deletion TV itself. There is no
   demonstrated prediction gain over a nontrivial analytic baseline across
   changing target laws. The 1/8 threshold is a declared study target, not an
   externally justified application requirement.
3. This is static rebuilding under a fixed nonmember population. Deleted
   training keys never join that population. It is neither an in-place deletion
   algorithm nor a guarantee for changing client traffic, future seeds, failed
   builds, or other free-cell choices. Fixed cell count must also be retained as
   a resource/configuration condition when reporting practical value.

The strongest attempted generalization already has a decisive counterexample.
The zero-free systems `z0=1,z1=1` and, after deletion, `z1=1`, on three cells
give `(1,1,0)` and `(0,1,0)`. A fixed mapper always querying cell zero produces
TV one although geometry and output span agree and the difference rank is one.
This refutes a structural stability theorem based on those hypotheses alone.
It is not evidence that this adversarial map occurs in the pinned native hash.

Consequently, the study remains a useful reproducible application/cautionary
note. It is not a demonstrated defect in published Ribbon, whose retrieval
contract does not specify arbitrary nonmember answers. Positioning it as a
correction to an unpublished uniform-span abstraction does not itself give
an outside reader a new result. On the user's low-effort objective, I would
not spend the remaining budget trying to make it the central research paper.

## 2. Backup: the exact theorem that survives the known-result reductions

**Suggested title:** *Canonical Realizations of Prefix-Decoded Linear Sources*.

**One-sentence contribution:**

> Every leaf distribution obtained by applying a finite complete binary prefix
> decoder to a uniform linear subspace has a realization spanned by zero-padded
> leaf words, using exactly `k = -log2(min positive leaf mass)` nonzero generators;
> a decode-preserving linear map and a polynomial construction are available
> from an explicit witnessing subspace.

This is a theorem about linear sources and prefix partitions, not just a
repair to a particular retrieval manuscript. The pointwise map is stronger
than equality of two histograms. The sharp generator count makes the
normalization quantitative. The witness construction avoids enumerating all
subspace points. Together these form a coherent, modest mathematical note.

The existing proof/result menu is sufficient:

1. **Canonical-map theorem.** For each witness `U`, choose a basis from actual
   vectors in decreasing decoded-leaf depth, adapted to
   `H_j = span{u in U : decoded_length(u) >= j}`. Send each chosen vector to its
   zero-padded leaf word and extend linearly. At every coordinate before any
   vector's reached leaf, the relevant adapted basis vectors are unchanged.
   Thus `decode(Tu)=decode(u)` for every `u`. Uniformity pushes forward to the
   uniform image because all linear-map fibers have equal size.
2. **Sharp realization dimension and canonical generator count.** Truncation
   to the deepest hit leaf gives a witness of dimension `k`; its smallest
   positive mass is `2^-k`. Any lower-dimensional uniform subspace has masses
   in integer multiples of `2^-d`, so cannot realize that mass. Canonicalizing
   the truncated witness and extracting a basis attains the bound.
3. **Polynomial construction from a witness.** Solve each leaf's affine
   intersection with `U`; process actual spanning points
   `u0,u0+k1,...,u0+kt` in decreasing leaf depth. Incremental Gaussian elimination
   yields the required adapted basis. The existing `O(n L^3)` naive field-work
   bound is for `n` explicitly listed leaves and an explicit basis in width `L`.
4. **Necessary boundary examples.** Fixed labels `C,C` in leaves `00,01,1`
   permit legal rows `10,11` with law `(1/4,1/4,1/2)`, whereas canonical C rows
   alone cannot realize it. A forbidden stored reject leaf blocks the same
   unrestricted construction. These examples explain exactly what the theorem
   preserves and what it is allowed to change.
5. **Optional constrained-label corollary.** Full-tail fixed-label feasibility
   for a supplied witness reduces from Rado–Perfect to one rank inequality per
   stored depth. For an already realizable law, positivity, `m>=k`, and those
   inequalities decide whether the labels suffice. This is explicitly a
   specialization/application of the classical theorem, not the main novelty.

The inspected Welsh/Rado–Perfect statement concerns selecting independent
representatives from prescribed sets. It does not literally state or alone
imply the decoder-preserving linear map above: the needed extra argument is
the depth-adapted basis whose canonical images preserve every reached prefix.
Partition enumerators and ordered-code objects likewise identify surrounding
mathematics without supplying that exact normalization theorem in the inspected
records. Conversely, a successful elementary construction does not establish
that no equivalent theorem exists elsewhere. The precise novelty position is
**a candidate specialized realization theorem, not subsumed by the inspected
closest results, with historical priority unresolved**.

The strongest case against the note is external significance, not a discovered
mathematical error. A reader with a supplied witness can already evaluate its
law, while practical stores often cannot change their training labels. The
construction is a structural normal form, not an inverse-law synthesis algorithm
or a native retrieval optimization. A short introduction must explain why
normalizing prefix-decoded linear sources and isolating the fixed-label
obstruction are useful questions in their own right. It must not invent a
deployed use, a security consequence, or an efficiency gain not measured here.
These limits warrant modest positioning; they do not make the theorem vacuous.

## 3. Representation ambiguities and counterexample checks

The following are load-bearing assumptions, not optional notation:

- Each leaf is a distinct output identity. Merging `01,10,11` into one reject
  output in the full depth-two tree produces masses `(1/4,3/4)` under the full
  space; one canonical representative for the merged output cannot generally
  preserve them. Likewise, the reciprocal-power mass and sharp-count statements
  are leaf-level statements. Refining an output to leaves changes the object.
- Canonical means the reached prefix padded specifically with zeros, in the
  decoder's coordinate order. Arbitrary class representatives are not covered.
- The law is uniform on a linear subspace. General input weights, affine
  sources, or an actual native query mapper do not inherit the theorem without
  further argument.
- Free choice of labels is substantive. The basis may introduce a supported
  label absent from the supplied training rows. The theorem preserves decoded
  random outputs, not a per-key training relation or label multiplicities.
- The witnessing subspace and leaf list are explicit. The result neither tests
  arbitrary proposed laws for realizability nor synthesizes a witness from
  probabilities alone. The documented longest-hit-word greedy counterexample
  rules out that tempting shortcut, not all inverse algorithms.
- At `k=0`, the empty generator set realizes the zero-word leaf; a deployment
  requiring a nonempty store needs a zero row. Repeated zero rows should not
  be counted as nonzero generators.

The canonical and fixed-label independent reviews check these issues and accept
the proofs. I found no counterexample within their stated hypotheses. Exact
deletion preservation reducing to one deepest-prefix rank and code distance is
also sound, but should be omitted from this note's main story: it adds another
known-result application without strengthening the canonical realization claim.

## 4. Bounded manuscript and stopping rule

A coherent 5–8 page draft can contain roughly one page of motivation, model and
main result; two pages for the map and sharp-count proof; one page for the
witness algorithm; one page for fixed-label obstructions and, if space permits,
the attributed depth-rank specialization; and one page for related work and
limitations. Existing independent exact checks may be supplied as a small
reproducibility appendix. They support correctness rather than historical
novelty. Do not append the native timing study, allocation search, deletion
optimizer or a general trapdoor-computing framework to make the paper longer.

**No extra experiment is recommended.** For the native candidate, one additional
workload might widen evidence but cannot establish the missing theorem or turn
the measured certificate into an efficient algorithm. For the selected backup,
the blocker is positioning/closest-theorem comparison rather than an empirical
unknown. Its proofs and existing independent checks suffice for drafting.

Proceed with this one bounded draft if the parent confirms that the exact
canonical theorem remains distinct in the focused primary-source comparison.
No claim of first discovery is required in order to describe the proved result
accurately. If a matched prior theorem is found that immediately yields the map,
sharp count and construction, or if drafting requires a new inverse-synthesis
or native-construction result to explain significance, stop and record no-go.
Do not convert either obstacle into another research program.

This is a **go for a credible modest manuscript**, with the ordinary risk that
an editor or reviewer may judge the contribution too small. It is not a claim
that a submission is ready, that any venue will accept it, or that the desired
peer-reviewed outcome has already been achieved.

## Sources inspected for this review

Local records supplied the needed theorem and source comparisons; no fresh
web search was needed for this internal assessment:

- [Publication triage](../publication-triage.md), [native-law dossier](../dossiers/native-law-deletion.md), [fixed-geometry dossier](../dossiers/fixed-geometry.md), and [codec-construction dossier](../dossiers/codec-construction.md).
- [Fixed-geometry derivation](../derivations/fixed-geometry-certificates.md), [mathematical review](2026-10-13-fixed-geometry-math-review.md), and [primary-source comparison](2026-10-13-fixed-geometry-prior-art.md).
- [Canonical realization proof](../derivations/canonical-realizability.md) and [independent review](2026-10-13-canonical-independent.md).
- [Fixed-label feasibility proof](../derivations/fixed-label-feasibility.md), [independent mathematical review](2026-10-13-fixed-label-math-review.md), and [matched prior-art review](2026-10-13-fixed-label-prior-art.md).

The source-comparison statements above report the scope of these inspected
records; they do not imply an exhaustive new historical literature search.
