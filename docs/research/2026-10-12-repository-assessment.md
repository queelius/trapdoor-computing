# Repository assessment and framework direction

## Scope and conclusion

The strongest common thread is a framework for finite computations whose values
have multiple opaque representations, with explicit construction, decoding,
correctness, and observation contracts. The repository contains useful
mathematical kernels and working retrieval implementations. It does not yet
justify treating their combination as a general confidentiality theorem.

This assessment consolidates the October 12, 2026 review of the ten current
paper families, foundations, formalism, monograph, executable Python library,
pinned C++ artifact, and historical material. The archive inventory covered
eleven families and 988 files; its content review was selective, with 36
duplicate files identified. This is not a claim that every archived file or
every proof was exhaustively verified.

The audit used the original working checkout, including its locally reorganized
archives and separately managed `src/cipher-maps/` checkout. The implementation
branch starts from parent commit `8845791`; uncommitted historical moves and
nested repositories were not copied into the isolated worktree. Paths below
describe the audited checkout. Existing manuscripts and archived code were left
unchanged.

## Current papers: what to keep and what to check

| Paper directory | Reusable contribution | Constraint on reuse |
| --- | --- | --- |
| `papers/cipher-maps/` | Acceptance partitions, homophonic representations, decoder-centered correctness, and coincidence analysis. | Keep the hypotheses attached to identities and bounds. Uniform average error need not survive an upstream pushforward; totality does not establish secrecy. Recheck ambient-versus-image uniformity and the proof equating false-positive probability with set density. |
| `papers/codec-controlled-retrieval/` | The strongest implemented core: GF(2) row spaces, codec restrictions, quotient-rank thresholds, and cogirth. | Native outputs lie in the stored-word span. A uniform draw from that span is a separate model assumption. Saturation alone is insufficient for the randomized-encoding claim; the independent counterexample matters. |
| `papers/algebraic-cipher-types/` | Product versus joint encodings, observable selectors, nominal interfaces, and operation-generated orbits. | A single-output orbit cardinality is not automatically a bound on a complete adaptive transcript. Host types constrain honest composition, not arbitrary byte queries. |
| `papers/maximizing-confidentiality/` | Distribution engineering: how representation multiplicities affect observed frequencies. | Marginal output entropy is not conditional secret entropy. Joint-recovery arguments require their correctness and aggregation assumptions; sampling bounds need their stated regimes. |
| `papers/cipher-rekeying/` | Translation maps and explicit representation epochs. | A history containing several elements is not a history with only that many possibilities. Rotation does not itself erase observed correlations. |
| `papers/cipher-closures/` | Typed entry points, hidden containers, and code/data interaction. | Repeated XOR updates with the same operand return to the old key after two updates; sentinel changes need traversal invariants. These sketches require state-machine tests. |
| `papers/cipher-program-construction/` | Finite graph composition, fusion, and construction planning. | A useful compiler blueprint, not evidence of an existing general compiler. Start with a validated finite DAG. |
| `papers/adaptive-trapdoor/` | Online distribution estimation and representation retuning. | Preliminary experiments and unfinished design do not yet establish a robust adaptation policy or confidentiality guarantee. |
| `papers/trapdoor-paradigm/` | A narrative connecting the construction families. | Use it as motivation; qualify claims using the narrower source results. |
| `papers/cipher-security-model/` | The right question: what can a declared observer infer from its view? | A compositional confidentiality result still needs a correctly specified joint experiment and sound bounds. |

The monograph is a valuable synthesis surface, but repeated claims inherit their
source assumptions and errors. `formalism/cipher-map-formalism.md` remains the
shared vocabulary; this review identifies work needed on claims rather than
silently redefining the project's privacy model.

## Code evidence

The nested Python library was inspected at `fda9043` (package version 1.0.0).
Its baseline suite passed **127 tests**. The pinned C++ bundle passed all
**eight CTest gates**. These establish a working starting point, not validation
of every statement in the papers.

The important Python boundary is between a public masked response and a decoded
semantic result. A two-stage identity experiment produced **0/20 correct
compositions** when raw responses were chained, and **20/20** when the trusted
unmasking operation was included. Existing integration tests already use that
trusted operation. The new framework makes this boundary explicit in its types
and compiler modes.

The old HMAC masking path also used a fixed digest where a variable-width word
was expected: a requested 64-byte output became 32 bytes; a multi-output case
requested 48 bytes and exposed slot-array shrinkage. New PHF recovery uses
counter expansion and tests 16-, 32-, 48-, and 64-byte outputs.

Other gaps to avoid inheriting include an unused requested error parameter,
hard-coded reported zero error, decorators that are metadata rather than a
compiler, and experiments that inject error after trusted decoding rather than
observe an actual public computation. Passing their current tests does not
remove these distinctions.

For the native family, preserve
`papers/codec-controlled-retrieval/artifact/PROVENANCE.md` and its lapidary pin
`be92fa6f1ea982f0758851e830e3a9aee94ee357`. The framework invokes the actual
`ribbon_retrieval<32>` implementation and inspects its physical stored words.
`CLAIMS.md`, `FINDINGS.md`, and the independent Python verification programs are
particularly useful bridges between mathematics and executable evidence.

## Historical ideas worth recovering

- **Decoder-first synthesis:** choose acceptance classes and target error
  behavior before choosing a storage construction.
- **Error propagation through expression graphs:** preserve shared inputs and
  joint distributions rather than multiplying marginal success rates.
- **Entry tokens as traversal capabilities:** useful for finite container and
  state-machine designs, provided reachability and termination are specified.
- **Nominal representation identities:** distinguish type, key, and epoch at
  composition boundaries without advertising type checking as confidentiality.
- **Time-series attacks and refresh policies:** evaluate adaptation against
  observed histories, not just a fresh marginal distribution.
- **Separate task approximation from representation error:** a lossy task and
  an incorrectly represented exact task require different measurements.

Recover the concepts, not every old mechanism. XOR-combined type tags lose
ordering and can reveal reusable tag components. Repeated XOR state updates
cycle. The authentic Boolean construction uses ANDs of ORs of hashes; do not
replace its semantics with an assumed exact latent set intersection.

## Why the first framework is finite

The design in
[`2026-10-12-finite-trapdoor-framework-design.md`](../superpowers/specs/2026-10-12-finite-trapdoor-framework-design.md)
separates four questions:

1. What latent function does the graph compute?
2. Which words represent each value, in which nominal space?
3. What does each public artifact return, and is trusted recovery required?
4. Under a declared joint input law and observer, what are correctness and
   inference outcomes?

Exact finite enumeration gives checkable answers before adding optimization,
loops, higher-order closures, or novel confidentiality claims. Reference lookup,
PHF, and native ribbon share the same contracts, making construction differences
visible. Evidence records distinguish exact facts, model-conditional laws, and
empirical observations.

Two regression targets capture the main conceptual corrections. A downstream
map can have uniform-input error `1/100` yet composite error `1` when its
predecessor always supplies the failing input. An eight-symbol public identity
channel has uniform output, but posterior guessing probability `1` and mutual
information `3` bits.

The immediate review surface is the executable framework and its
[`VALIDATION.md`](../../framework/VALIDATION.md). Subsequent research should
prioritize construction-specific non-member distributions, joint error kernels,
explicit key/codec ensembles for observer analysis, and finite transition
systems for closures and rekeying. Paper revisions can then cite tested
contracts and separately stated assumptions.

Follow-up, October 13, 2026: the [research program](../../research/README.md)
organizes separate studies, a primary-source comparison and a claim ledger. The
[doctoral agenda](../../research/doctoral-agenda.md) identifies conditional
contribution targets and research decision gates. These updates build on this
dated assessment without treating every candidate as an established novelty.
