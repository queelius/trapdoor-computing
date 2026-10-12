# Finite Trapdoor Framework Design

## Purpose and authorization

Build a small executable framework connecting finite typed computations to
opaque representation spaces, concrete retrieval constructions, and explicit
correctness and observation models. Alexander authorized proceeding from the
repository assessment, then requested autonomous execution while away and review
of the results afterward. Design, plan, implementation, and local verification
therefore proceed together; publication and upstream changes are outside scope.

The first application is a finite two-stage Boolean computation, checked against
an exact semantic reference. This is a research tool. Opaque bytes, totality,
uniform marginals, and host-language types alone confer no security guarantee.

## Decisions

Use a separate Python 3.11+ package, `framework/`, import name
`trapdoor_framework`. The core uses only the standard library. Optional PHF
support uses `phobic>=0.4,<0.5`. A small C++23 process adapter invokes the pinned
lapidary ribbon implementation already in this repository. Do not edit the
nested Python repository, archived sources, or pinned artifact headers.

A standalone semantic core is the recommended starting point: it can expose
backend differences and check claims exactly. Extending only the current Python
package would conceal its trusted-unmask boundary; starting with a general
compiler would require control-flow and higher-order semantics before the basic
composition contract is established. Those larger directions remain extensions.

## Finite semantics

`FiniteType(name, cardinality)` names a finite nominal type with integer value
indices `0..cardinality-1`. Name is a display label, not identity: distinct type
instances have distinct UUID identities. Cardinality is positive; indices must
be actual integers (not booleans). This avoids Python's `True == 1` ambiguity
and arbitrary object serialization. Product function inputs are ordered tuples
of these types; no parallel registry of supported primitive types is needed.

`FiniteFunction(name, inputs, output, table)` stores an immutable table in
lexicographic Cartesian-product order. Zero-argument functions are constants.
`from_callable` evaluates each finite input once at construction, validates
results, and retains only the table. Runtime reference evaluation has no hidden
callable effects. Cardinalities and table size derive from the input types.

References are tagged dataclasses `InputRef(index)` and `NodeRef(index)`.
`Node(function, arguments)` references program inputs or earlier nodes.
`Program(inputs, nodes, outputs)` validates arity, nominal types and topological
order, and supports shared inputs, fan-out, constants and multiple outputs.
Forward references and cycles fail at construction. Evaluation returns a tuple
of value indices. A reused node is evaluated once, preserving shared state.

## Representation and evaluator contracts

`Space(type, width_bytes, identity)` is a nominal representation space, with a
fresh UUID by default. Width must be a positive integer. Identity explicitly
distinguishes keys/epochs even for the same latent type and width.

`Codebook(space, words)` contains one nonempty tuple of byte representations per
latent value. All words must have exactly the declared width and be globally
distinct. `encode(value, representation=0)`, `representations(value)`, and
`decode(word)` are trusted-side operations. Unknown well-formed words decode to
`None`; wrong widths fail. There is no cryptographic-security claim for explicit
finite codebooks. Codebooks and latent tables are not stored in public artifacts.

`Port(space, form)` distinguishes `TOKEN` from `MASKED_RESPONSE` through an enum.
An `Artifact` protocol exposes `input_spaces`, `output_port`, `evidence`, and
`apply(tuple[bytes, ...]) -> bytes`. Validate count and exact input/output widths.
Public totality means every correctly sized tuple receives correctly sized
bytes; malformed API calls may raise errors.

`TrustedRecovery` has the same input-space tuple, an output space, and
`recover(inputs, response) -> bytes`. `BuiltMap(artifact, recovery=None)` keeps
the public artifact separate from any trusted recovery material. A recovery
must agree with the artifact's spaces and width. There is no implicit decoding,
key fetch, or public fallback for an unavailable trusted operation.

`Backend.build(function, input_codebooks, output_codebook) -> BuiltMap` is the
construction interface. Backends are passed as protocol objects, not selected
by string-name dispatch tables. Common training data is derived once from the
function and Cartesian products of all input representations. Training expansion
has a caller-visible positive limit, default 100,000 rows, checked before
materializing the expansion. Codebook types must match the function nominally.
Output uses the first representation of its value in this first version.

Evidence uses an enum (`EXACT`, `MODEL_CONDITIONAL`, `EMPIRICAL`) and an immutable
record with statement, assumptions, and provenance. It is descriptive evidence,
not a proof assistant. Never label statistical uniformity a structural theorem.

## Concrete constructions

### Reference lookup

A standard-library backend stores encoded input/output rows and computes a
deterministic SHAKE-256 fallback for every other correctly sized input. Ordered
input tuples are encoded with unambiguous length framing. This is the executable
reference for representation behavior, not a confidentiality construction.

### PHF

Use the installed phobic API directly over framed encoded keys. Verify every
training entry after construction. Fill unused slots with reproducible fixed-
width fallback bytes. Provide explicit token-output and masked-response modes.
Masked mode uses a separate randomly generated secret and HMAC-SHA256 counter
expansion with domain separation and framed inputs, supporting arbitrary widths
(including 64-byte output). Recovery is a separate trusted object. The artifact
stores PHF/slots/contracts, never the mask key, codebooks or latent table.

This is an adapter to the existing PHF construction family, not an import of
the nested legacy package. It preserves the observed trusted-unmask distinction
and avoids the fixed-digest-width defect without changing legacy artifacts.
Token-output PHF permits direct chaining but makes no secrecy promise.

### GF(2) ribbon

Use `lapidary::ribbon_retrieval<32>` through a native helper built against the
repository's pinned headers. Output codebooks therefore require four-byte words;
reject other widths before invoking native code. Input keys use the same tuple
framing as other backends. Member verification is mandatory.

The helper has build and apply modes with length-framed binary input/output and
checked lengths, counts, errors, and trailing data. Build returns the library's
serialized artifact; apply batches queries against it. Python receives actual
native outputs, not a Python replacement presented as ribbon. The helper has
no Catch2 or additional network dependency. Treat serialized native artifacts
as framework-generated local data, not an untrusted interchange format.

Compute a GF(2) basis from stored output words. Attach rank and span evidence
from construction structure. An explicit `idealized_output_law` enumerates the
span only below a caller-visible size limit (default 65,536 words) and returns
exact rational decoded masses including undecodable mass. Its evidence is
`MODEL_CONDITIONAL` on a uniform draw from the stored span. Do not infer actual
ribbon non-member uniformity or adaptive security from this law. Cogirth and
automatic codec optimization are future extensions.

## Compilation and execution

`compile_program(program, input_codebooks, node_codebooks, backends, mode)` takes
one backend per node. It derives input spaces from graph edges, constructs each
map, and checks every resulting contract. `ExecutionMode.PUBLIC_ONLY` rejects
any node requiring trusted recovery to yield its semantic output, before running
any query. `ALLOW_TRUSTED` installs explicit recovery steps. The returned plan
stores execution edges and public artifacts, plus separate trusted recovery
objects when permitted; it does not retain latent function tables or codebooks.
An orchestration plan with recovery secrets is a trusted-side object. Only its
public artifacts may be handed to an untrusted evaluator.

`ExecutionPlan.run(encoded_inputs)` evaluates each node once in order, validates
all edge widths/spaces, performs permitted recovery, and returns selected token
outputs plus a trace. Public trace events contain actual public input/output
bytes and node identity, including masked output before trusted recovery. A
trusted recovered token is not silently added to a public event; it becomes
observable when passed to a later public evaluator. Host type checks describe
honest execution and do not constrain arbitrary adversarial byte evaluation.

## Exact analysis

Represent input laws as normalized nonnegative `Fraction` masses over full
input tuples. A joint law is primary: do not invent independence from marginals.
Exact checking enumerates positive-probability inputs and all equally likely
input representations with an explicit case cap (default 100,000). Shared inputs
and deterministic node reuse remain shared in each execution. Report joint mass
over `(latent_input, decoded_outputs)`, overall error, and per-input error.
An unknown decoded output counts as an error. The semantic reference supplies
the expected tuple; never estimate composite error from marginal stage rates.

Observer analysis accepts a caller-supplied function of the public trace and
derives the exact joint law of the designated secret (default: input tuple) and
observation. Report prior/posterior Bayes guessing probability (exact fractions)
and mutual information (floating point bits). These are conditional on the
declared finite ensemble, key/codec knowledge, and observer, not universal
cryptographic guarantees. Provide a separate finite-channel utility so a known
public identity channel can have uniform outputs and full disclosure.

## Acceptance and verification

The public demo uses a four-element input, a parity map to a bit, then Boolean
negation. Use four-byte output codebooks compatible with ribbon. Exhaustively
check reference, token PHF and native ribbon two-stage evaluation against the
same semantic graph. Masked PHF must be rejected in public-only mode and succeed
with explicit trusted recovery. JSON output reports backends, cases, exact
correctness, recovery steps, and conditional span-law evidence.

Unit/property tests cover nominal identity, malformed indices/references,
duplicate or wrong-width codewords, expansion limits, zero-argument functions,
framing ambiguity, widths above 32 bytes, repeated nodes and input correlations.
Integration tests use real phobic and the compiled native helper. Add the
100-input composition counterexample (downstream uniform-input error 1/100 but
composite error 1), and the uniform public identity observation counterexample.
Collect branch coverage and report uncovered behavior; run the existing Python
and C++ suites as regression baselines. Build an installable wheel and smoke-test
the installed package. Leave design, implementation plan, tests, demo and a
review/validation report on a local branch for later review.

Out of this version: general source rewriting, loops, higher-order closures,
automatic optimizer, novel security proofs, publishing, and paper rewrites.
