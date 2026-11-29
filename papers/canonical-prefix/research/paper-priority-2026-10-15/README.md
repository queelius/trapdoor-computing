# Canonical-prefix paper: priority review and decision

**Decision: keep the reviewed mathematics; do not prioritize an immediate
standalone full-paper submission.** The revised technical note is coherent and
correct in its declared model. This pass makes its dependence on standard
methods clearer, but does not establish sufficient additional value for the
user's quick side-project publication objective. This is an effort-allocation
recommendation, not a proof of prior publication or a prediction of rejection.

Start with the [six-page revision](../papers/canonical-prefix/revision-2026-10-15-priority/paper.pdf),
its [guide](../papers/canonical-prefix/revision-2026-10-15-priority/README.md),
and the independent [scientific/significance review](reviews/significance-review.md).
This bounded pass continues from `300ebe6` following the user's “proceed.”
The [plan](PLAN.md) and [baseline](baseline.json) state its preservation and
completion rules. It does not reopen the completed broad exploration cycle.

## What the closer comparison establishes

| Claim | Established machinery | Specific remaining argument / assessment |
| --- | --- | --- |
| Exact inverse realization | Uniform projection fibers; triangular homogeneous parity checks; linear interpolation | Stopped paths cannot re-enter the decoder tree, so arbitrary consistent extensions are safe. A useful elementary compatibility lemma; no new general code-realization principle. |
| Canonical pointwise image | Greedy bases for nested spanning families; linear extension | Select actual vectors by decoded length, then prove coordinate agreement through each reached leaf. Ordinary shortest-span generators alone do not work. Historical equivalence remains unresolved. |
| Minimum source rank | Smallest-event denominator bound for any bounded fair-bit sampler | The canonical image already attains the bound: its tails vanish past the deepest supported leaf. A preliminary projection and second pass are unnecessary. |
| Exact sampling interpretation | Classical DDG and entropy bounds | Contract deterministic transitions to obtain a distinct-label DDG tree with maximum depth k and expected fair-bit cost H(q). The physical-prefix embedding is the constraint; no new entropy efficiency. |
| Graph-constrained TV hardness | BMT coset-decoding NP-completeness and polynomial input conversion | The biased-trie affine objective identity transfers known hardness. No unrestricted-rank or approximation-factor result follows. |

Read the detailed [sampling comparison](sampling.md),
[trellis/code-tree comparison](trellis.md), and [original hardness audit](hardness.md).
Their structured source records separate complete proofs, selected passages,
metadata-only discoveries, access failures and inherited readings. The
[claim amendments](claim-amendments.json) supplement the frozen first-cycle
ledger without rewriting its history.

## What improved in the manuscript

The new revision explicitly gives triangular parity-check completion and the
DDG contraction, distinguishes fixed seed bits, expected fair bits and physical
decoder reads, and simplifies the minimum-rank canonical proof. It cites the
original decoding-hardness proof at the exact relevant sections. A concrete
XOR-circuit interpretation replaces reliance on the unvalidated retrieval
application. Detailed native timings and the old greedy counterexample remain
in the frozen evidence; their discussion is shortened in this note.

No theorem was disproved. No new software feature, native benchmark, fixture
family or exhaustive search was added. The existing implementation remains
correct; its `minimum_realization` helper still performs a now-unnecessary
projection, while `fiber_canonicalization` already constructs the direct image.
No speed improvement is claimed from the proof simplification.

## Priority coverage and recommendation

The original BMT proof is now fully recovered and read. Original Knuth–Yao
remains unread; Devroye's relevant proofs and later primary formulations were
inspected instead. Kschischang–Sorokine 1995 remains inaccessible, and only
the first two pages of the 1994 code-tree chapter were available. Selected
forward citations of McEliece/Forney were checked; this is not a citation census.
These limitations bound the historical-priority conclusion. No missing search
result is used as novelty evidence.

The sampling and trellis investigators see conditional value in a modest
technical note with a motivated fixed-decoder problem. The independent
significance reviewer recommends against a full-paper submission campaign:
the residual arguments are elementary, coding hardness is transferred, and
the original retrieval application lacks the needed model premises. The
coordinator adopts that recommendation for this peripheral publication task.
More computation would not resolve this concern. Do not restart a broad
literature crawl merely to keep a positive submission narrative alive.

The next scientific option is a bounded **grouped-output-label** gate, tied to
the author's preserved multiple-codeword entropy maps. Its precise proposal
and falsifiers are in [next-goal.md](next-goal.md). It has not been activated.
The [prospectus addendum](prospectus-addendum.md) records this change in priority.

## Validation and author decisions

The fresh unit/integration run passes **514 tests**. The prior study's coverage
report is inspected and preserved: 318/321 statements and 134/138 branches,
98.47% combined; coverage was not remeasured for this manuscript-only change.
The PDF is rebuilt and every page visually inspected. See
[validation.md](validation.md) for commands, hashes and preservation checks.

Human scientific review, the decision to spend further submission effort,
funding/conflicts, final AI disclosure, dissemination history, and artifact
release/licensing remain author decisions. They are not blockers to completing
this local audit. No submission, publication, push, external contact or spending
occurred. Earlier manuscripts, AGENTS.md, archives, the original checkout and
all first-cycle evidence remain preserved.
