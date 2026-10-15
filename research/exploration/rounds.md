# Investigation rounds and negative findings

Baseline `8e5249e`; first finite cycle, 2026-10-15. Exact inputs and scope are
frozen in [config.json](../experiments/inverse-prefix/config.json). The old paper,
canonical study, native studies, and archived sources remain unchanged.

## Broad pass and selection

The source and provenance refresh identified three possible directions. Exact
inverse synthesis directly addressed the paper's explicit open boundary. A
simple rank-constrained approximation problem offered a discriminating comparison
to coding hardness. The generic compiler proposal was eliminated by an explicit
reduction to existing finite semantics and constrained assignment, before
implementation. No additional native experiment or fixture family was justified.

## Round 1: structural hypotheses

**A1: inverse recognition.** The parent and prefix investigator independently
derived synchronized fair/deterministic branching from uniform prefix projections.
The remaining question was sufficiency, because stopped paths leave unobserved
coordinates. Completing each deterministic level by an ambient linear form
maintains the actual probability of every still-active prefix. This gives a
candidate polynomial algorithm; any consistent extension should suffice.

Competition: the previous canonical-subset enumeration is exact but exponential;
ordinary shortest-span bases preserve the input code and need not preserve its
decoder law after truncation. The existing greedy canonical counterexample is
retained as a regression. Merely rejecting nondyadic masses is inadequate:
mixed split types and nonlinear deterministic functions are independent obstructions.

Test-first implementation: all 17 initial tests failed because the new solver
was absent, then passed. Tests included impossible targets and a rank-64 comb.
Small realizable examples alone could not resolve the sufficiency hypothesis.

**B1: approximation boundary.** Sources with full first-k projection and rank k
are exactly graphs of binary linear forms. A trie probing selected contexts looks
like a nearest-codeword problem. An initial one-leaf-pair-per-column proof attempt
fails on repeated matrix columns: duplicate contexts cannot be distinct tree nodes,
and contradictory target bits cannot both receive one deterministic target.
Restricting to distinct columns would require an additional hardness theorem.
We did not assume one. The corrected construction aggregates multiplicities into
an exact dyadic bias at each distinct context, preserving every Hamming objective.

## Round 2: adversarial checks and scope control

**A2: try to break completion.** The frozen study checks all 45,805 tree/subspace
pairs through width four, then 6,938 candidate laws through width three against
literal subspace counting. Exactly 278 are feasible. The other 6,660 are rejected
by mixed-split, unbalanced-split, or inconsistent-linear conditions. Regression
cases include excluded zero support, AND as a final deterministic bit, stopped
paths, leaf reordering, and redundant ambient tails. Rank-64 synthesis uses only
the explicit comb and a generator matrix, not its 2^64 support.

The independent mathematical reviewer enumerated every admissible extension in
the small cases, obtaining 514 witnesses, and checked 6,654 linear systems and
their failure certificates. A separate code reviewer used XOR-closed sets and
literal string decoding rather than the shared subspace enumerator; its wider
30,304-target domain includes thirds, fifths and denominator-eight compositions.
These checks support the implementation; the induction proves all explicit trees.

**B2: try to break the reduction.** For all 5,050 matrices/targets with zero to
three input rows and one to three columns, test all 37,462 graph coefficients.
Every exact TV objective equals the stated positive affine transformation of
Hamming distance. Repeated and zero columns are included. Independent checks
also test strict threshold sides and seeded larger cases. Bounds charge the
explicit trie/leaf representation, rational bits and the certificate size.

A deliberately unconstrained control breaks the tempting stronger conclusion:
two-bit uniform targets can be realized by the full rank-two space although
every rank-one graph incurs TV 1/2. Thus the constrained NP-completeness theorem
does not decide unrestricted nearest-law complexity. That remains open here.

## Review corrections and final decision

Review caught a command-line parsing inconsistency: `Fraction` coercion accepted
floating-point/Boolean values rejected by the exact API. Red regressions reproduced
it; validation now precedes conversion. A second review caught strings/dictionaries
accepted as leaf arrays; explicit object/array checks and red regressions fixed it.
The algorithms and frozen numerical results did not change. The paper now states
maximum depth k+1 in the approximation decision input, handles k=0 size bounds,
qualifies unspecified values as reachable prefixes, and renders the pinned author
source link despite the bibliography style's ignored URL field.

Both substantive rounds are complete. A and B strengthen one coherent paper;
C has a reasoned no-go in its generic form. This is the finite stopping point,
not a reason to enlarge searches. Priority and publication significance remain
unresolved. Next work is specified in [next-goals.md](next-goals.md).
