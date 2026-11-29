# First systematic research cycle: review dossier

**Outcome:** retain and strengthen one coherent prefix paper. Exact inverse
realization is now solved for explicit complete distinct-leaf trees. A separate
rank-constrained approximation problem is NP-complete by reduction to known
decoding hardness. The generic compiler proposal is eliminated in its current
form. Mathematical correctness is supported; historical priority and publication
significance remain unresolved.

This executes the user-activated [goal](../exploration-program-goal.md) from
`8e5249e` on `codex/finite-trapdoor-framework`. One broad mapping pass and two
investigation rounds are complete. Three directions were shortlisted, two
investigated deeply, and the third stopped at its prior-art gate. Original
sources, archived material, AGENTS.md and older publication packages are preserved.
No submission, publication, push, external contact or spending occurred.

## Read first

- [Revised six-page paper](../papers/canonical-prefix/revision-2026-10-15/paper.pdf)
  and [revision guide](../papers/canonical-prefix/revision-2026-10-15/README.md).
- [Problem/literature map](problem-map.md), [candidate dossiers](candidates.json),
  [round-by-round decisions](rounds.md), and [next bounded goals](next-goals.md).
- [Claim-level ledger](../contribution-ledger.md) and
  [updated doctoral prospectus](../doctoral-prospectus.md).
- [Provenance audit](provenance.md), [version catalog](corpus/catalog.json),
  and [restartable refresh procedure](corpus/README.md).
- [Validation](validation.md), independent [math](reviews/mathematical-review.md),
  [code](reviews/code-review.md), [manuscript](reviews/manuscript-review.md), and
  final [integration](reviews/integration-review.md) reviews.

## What changed mathematically

At each depth of a uniform binary linear source, every reachable prefix either
gets an independent fair next bit or a deterministic linear next bit. For a fixed
prefix tree, test only positive-mass internal nodes. Fair splits must synchronize
across a depth; deterministic choices must solve one binary linear system.
These necessary conditions are also sufficient. Arbitrary consistent extensions
affect stopped branches without changing future active prefixes. Gaussian
elimination therefore gives a polynomial synthesis algorithm with minimum rank
`k = -log2(min positive leaf mass)`. The earlier canonical transformation then
extracts exactly k independent canonical leaf generators.

This removes the old draft's inverse-synthesis gap. It uses established projection
and linear-extension facts, with a problem-specific stopped-tree completion
argument. The source comparison does not certify that this formulation has never
appeared before. Distinct leaves, exact rational input, an explicit tree, free
generator labels and uniform source sampling are essential to the stated result.

For graph sources `U_h={(x,h·x)}`, a context trie and biased dyadic target give
an exact positive affine conversion from Hamming nearest-codeword distance to
decoded TV. Repeated and zero columns are retained. The resulting decision
problem is NP-complete under its prescribed rank profile. A full-space control
explicitly prevents transferring that hardness to unrestricted source ranks.
This is a reduction to established decoding hardness, not a new decoding method.

## Evidence and earlier contributions

The isolated [study](../experiments/inverse-prefix/README.md) validates 45,805
known-law pairs, 6,938 target laws including 6,660 impossible cases, and 37,462
approximation objectives across 5,050 instances. Independent implementations
use separate subspace generation, literal decoding, a wider rational-target
domain, and checks of every small extension and failure certificate. The final
repository suite passes **514 tests**; study combined coverage is **98.5%**.

The provenance increment preserves the author's history precisely: the recovered
2024 entropy-map source already contains multiple acceptance prefixes, asymmetric
loss and seed search; the 2015 thesis already proposes hybrid distances, caches
and joint rank/index tuning. The current theorem is not attributed retrospectively
to those texts. Private Bernoulli channel formulations and public Zenodo versions
are identified separately. The audit corrected a DOI and version dates, and
retains the older entropy-equality and confidentiality objections without editing
historical sources.

The generic compiler candidate reduces to known joint-state probabilistic
semantics and constrained assignment when all inputs and costs match. Its
explicit state/table can be large; no compact or fast general checker was proved.
Recent retrieval/OKVS discovery supplied no verified premise for reopening the
completed negative native benchmarks. No shared framework extension was needed.

## Completion boundary

This is a completed finite cycle, not exhaustive literature coverage or external
peer review. The main remaining scientific task is a bounded equivalence check
through code-tree/trellis and exact-sampling sources. Full original BMT and
Knuth–Yao proof coverage, some recent OKVS proofs, and original 2021/2023 public
snapshots remain gaps. Human scientific approval, declarations and release
decisions remain author-only matters, outside this local research goal.

After the paper review, fixed **grouped-label** inverse synthesis is the most
direct research extension: it matches the author's earlier multiple-codeword
formulation while changing an assumption the current theorem requires. It is
proposed with a fresh prior-art gate, not asserted novel or activated here.
