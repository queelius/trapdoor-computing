# Finite trapdoor framework

A Python 3.11+ research package connecting finite, nominally typed computation
graphs to opaque byte representations, explicit evaluator contracts, and exact
finite correctness and observation laws. The core has no runtime dependencies.

From `framework/`:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -e '.[dev,phf]'
make native
make test
make coverage
make demo
make ensemble-demo
```

If Python 3.11 is unavailable locally, `uv venv --python 3.11 .venv` is an
alternative. CMake 3.20+ and a C++23 compiler are required for the native backend.
`make test` and `make coverage` build the helper first. Install the `phf` extra to
exercise PHF integration; without it dependency-specific tests may skip. The
JSON demo always reports optional backend availability. With both integrations
installed, it executes reference lookup, token-output PHF, masked PHF with
explicit recovery, and actual native ribbon for all eight representations of
the four-element parity-then-NOT graph. It reports the public-only masking
rejection, exact errors, public traces, and conditional stored-span laws.

A runnable standard-library example:

```python
from fractions import Fraction
from trapdoor_framework import (
    FiniteType, FiniteFunction, InputRef, NodeRef, Node, Program,
    Space, Codebook, compile_program, analyze_program,
)
from trapdoor_framework.backends import ReferenceBackend

four, bit = FiniteType("four", 4), FiniteType("bit", 2)
parity = FiniteFunction("parity", (four,), bit, (0, 1, 0, 1))
negate = FiniteFunction("not", (bit,), bit, (1, 0))
program = Program(
    (four,),
    (Node(parity, (InputRef(0),)), Node(negate, (NodeRef(0),))),
    (NodeRef(1),),
)
inputs = (Codebook(Space(four, 4), tuple(
    (i.to_bytes(4, "big"), (i + 4).to_bytes(4, "big")) for i in range(4)
)),)
nodes = tuple(Codebook(Space(bit, 4), ((bytes(4),), (b"\x00\x00\x00\x02",)))
              for _ in range(2))
plan = compile_program(program, inputs, nodes, (ReferenceBackend(),) * 2)
run = plan.run((inputs[0].encode(0),))
assert nodes[-1].decode(run.outputs[0]) == 1
exact = analyze_program(
    program, plan, inputs, nodes[-1:],
    {(i,): Fraction(1, 4) for i in range(4)},
    observer=lambda trace: trace[-1].response,
)
assert exact.cases == 8 and exact.error_probability == Fraction(0)
assert exact.observation.posterior_guessing == Fraction(1, 2)
```

## APIs and contracts

`FiniteType(name, cardinality)` uses indices `0..cardinality-1` and a fresh UUID;
equal labels do not make types equal. `FiniteFunction(name, inputs, output,
table)` stores a lexicographic Cartesian table. `from_callable` evaluates once
at construction and discards the callable. `Program(inputs, nodes, outputs)`
validates tagged references, nominal types and earlier-node ordering. Constants,
shared inputs, fan-out, repeated nodes, empty graphs and multiple outputs work.

`Space(type, width_bytes, identity=fresh_uuid)` identifies a representation
contract, normally including its key/epoch. Alternative ensemble hypotheses may
share nominal spaces when their public representation contracts agree; this
does not permit mixing their key-dependent codebooks within one execution.
`Codebook(space, words)` holds a nonempty tuple
of distinct byte representations for each latent value. `encode(value,
representation=0)` and `decode(word)` are trusted operations; decode returns
`None` for an unknown well-formed word. Widths and indices are validated.

```python
compile_program(
    program: Program,
    input_codebooks: tuple[Codebook, ...],
    node_codebooks: tuple[Codebook, ...],
    backends: tuple[Backend, ...],
    mode: ExecutionMode = ExecutionMode.PUBLIC_ONLY,
) -> ExecutionPlan

ExecutionPlan.run(encoded_inputs: tuple[bytes, ...]) -> ExecutionResult
```

Supply one backend **object** per node. The compiler derives ports from graph
edges and rejects a backend that returns a different space, even at the same
width. `ExecutionResult.outputs` contains selected token bytes;
`ExecutionResult.trace` contains immutable `PublicEvent(node_index, inputs,
response, output_port)` records. Each node runs once per execution.
`plan.steps` contains execution edges and public artifacts;
`plan.recoveries` contains separate trusted objects, and `plan.recovery_steps`
gives their node indices. The plan retains neither semantic tables nor
codebooks.

`BuiltMap(artifact, recovery=None)` can describe a raw masked artifact without
recovery. Such a map cannot be compiled for semantic execution in either mode.
`PUBLIC_ONLY` rejects every required recovery before queries run.
`ALLOW_TRUSTED` explicitly installs recovery; for example use
`PhfBackend(masked=True)` and `ExecutionMode.ALLOW_TRUSTED`. A plan containing
recovery material is a trusted orchestration object. Hand only its public
artifacts to an untrusted evaluator. Public events include masked responses
before recovery. A recovered token becomes public only when supplied to a later
public evaluator; private selected outputs are not inserted into the trace.
Honest host-language validation does not constrain adversarial byte queries.

```python
analyze_program(
    program: Program,
    plan: ExecutionPlan,
    input_codebooks: tuple[Codebook, ...],
    output_codebooks: tuple[Codebook, ...],
    input_law: Mapping[tuple[int, ...], Fraction],
    *, observer: Callable[[tuple[PublicEvent, ...]], Hashable] | None = None,
    secret: Callable[[tuple[int, ...]], Hashable] | None = None,
    max_cases: int = 100_000,
) -> ExactAnalysis

analyze_channel(
    joint_law: Mapping[tuple[Hashable, Hashable], Fraction],
) -> ChannelAnalysis
```

The law must normalize **exactly**, use nonnegative `Fraction` masses, and key
full latent input tuples. Omitted tuples have zero mass; supplied zero-mass
rows still undergo domain validation. Output codebooks follow program output
order, including repeats and direct-input outputs. Each positive tuple is
expanded over uniform representations per root value, conditionally independent
across distinct root ports. All uses of one root share its sampled bytes.
The case cap is checked before execution. Thus latent correlations and repeated
nodes survive enumeration. More general correlated representation laws are not
implemented in this version.

`ExactAnalysis` returns `cases`, the exact `joint_outputs` mapping over
`(latent_input, decoded_output_tuple)`, aggregate `error_probability`,
conditional `per_input_error` for positive-mass inputs, and `observation`.
Unknown decoded outputs count as errors. The semantic reference determines
correctness through full graph evaluation; there is no marginal-stage error
shortcut. `ChannelAnalysis` returns the immutable `joint` law, exact
`prior_guessing` and `posterior_guessing` Bayes probabilities, and floating-point
`mutual_information_bits`. The default secret is the full latent input; the
default observer is the full public-event tuple. Observer and secret projections
must produce hashable values. Logs use exact-rational ratios before floating
point evaluation; extremely small information contributions may round away.

Single-world observations condition on the **supplied codebooks, fixed built
artifacts, input law, secret projection, and observer**. The ensemble API below
adds finite uncertainty over explicitly supplied alternatives. Explicit codebooks
make this an enumerable research model. Results do not establish hidden-key
cryptographic security, active-query security, or any guarantee over unspecified
keys/codecs. Uniform output marginals can coexist with full disclosure: the
uniform eight-symbol identity channel has guessing probabilities `1/8` and `1`
and mutual information `3` bits. A constant observation changes neither guessing
probability nor information. Likewise a downstream error of `1/100` under a
uniform domain can become composite error `1` when its predecessor always sends
the single failing value.

## Finite worlds and key reuse

`AnalysisWorld(probability, plan, input_codebooks, output_codebooks, input_law,
public_context=())` supplies one key/codebook/artifact hypothesis. Probabilities
and local input laws use exact `Fraction` masses and each law normalizes to one.
The world probabilities also sum exactly to one. Input laws may depend on the
world, so input and key need not be independent. Collection inputs are copied;
hashable context objects and trusted backend objects must remain stable.

```python
from fractions import Fraction
from trapdoor_framework import analyze_ensemble
from trapdoor_framework.ensemble_demo import (
    build_identity_ensemble, ciphertext_inputs,
)

# One uniform key shared by two independent uniform input bits.
program, worlds = build_identity_ensemble((0, 0))
result = analyze_ensemble(program, worlds, observer=ciphertext_inputs)
assert result.cases == 8 and result.error_probability == Fraction(0)
assert result.observation.prior_guessing == Fraction(1, 4)
assert result.observation.posterior_guessing == Fraction(1, 2)
assert result.observation.mutual_information_bits == 1.0
# Input equality is observable in every positive row of the executed channel.
for (latent, (context, ciphertext)), mass in result.observation.joint.items():
    assert (latent[0] == latent[1]) == (ciphertext[0] == ciphertext[1])
```

Call `analyze_ensemble(program, worlds, *, observer=None, secret=None,
max_cases=100_000)`. All plans are judged against the same semantic program;
compatible alternative implementations and world-dependent output codebooks
are permitted. For world `w`, input `x`, and one root-representation tuple, the
mass is `P(w) * P(x | w) / N(w, x)`. As in single-world analysis, distinct root
ports sample independently and shared references reuse the same sampled bytes.
The analyzer mixes the joint laws **before** computing guessing probabilities
and mutual information. Averaging world-conditional metrics would be wrong:
each fixed-key bit channel discloses the bit, while the uniform hidden-key
mixture has zero information under the declared ciphertext projection.

`EnsembleAnalysis` provides `cases`, `joint_outputs`, `error_probability`,
`per_input_error`, `observation`, and `per_world`. Per-input error conditions on
the mixed input marginal and includes only positive-mass inputs. `per_world`
preserves supplied order and contains trusted conditional diagnostics, with
`None` for zero-probability worlds. Zero worlds and zero input rows still undergo
validation; zero worlds never execute or call observer/secret callbacks. Every
world and the total positive-world representation count are checked before any
execution or callback. The global case cap counts even very unlikely positive
worlds; invalid later worlds or a cap breach cannot partially run earlier ones.

The default observer receives `PublicView(public_context, trace)`, whose trace
contains existing public responses and nominal output-port metadata. It never
automatically receives a world index, trusted codebook, recovery secret, latent
input, or the `per_world` diagnostics. The default secret is the full latent
input tuple. A custom observer or secret must return a hashable value.
Public metadata can distinguish worlds: callers must declare visible keys,
artifact fingerprints, and other side information in `public_context` or their
observer model. The framework cannot infer all adversary-visible information.

`python -m trapdoor_framework.ensemble_demo` and `make ensemble-demo` need only
the standard library. They execute reference-backed identity graphs with byte
encoding `x XOR k`. Key groups derive the Cartesian key worlds: `(0, 0)` shares
one key, `(0, 1)` uses independent keys, and `reveal_keys=True` places the key
tuple in public context. JSON includes exact rational strings, executed joint
laws, and these results:

| Experiment | Worlds | Cases | Prior guessing | Posterior guessing | MI (bits) |
| --- | --- | --- | --- | --- | --- |
| One uniform bit, hidden independent uniform key | 2 | 4 | 1/2 | 1/2 | 0 |
| Same bit/key, key revealed in context | 2 | 4 | 1/2 | 1 | 1 |
| Two independent uniform bits, one reused key | 2 | 8 | 1/4 | 1/2 | 1 |
| Two independent uniform bits, independent keys | 4 | 16 | 1/4 | 1/4 | 0 |

Every experiment has zero error. The demo deliberately projects observations
to ciphertext **input bytes plus declared public context**, omitting other
default-view fields. Its shared nominal spaces describe alternative hypotheses,
and its exact joint law verifies that reused-key ciphertext equality reveals
input equality. These results do not assert secrecy of artifact contents or
establish a cryptographic security theorem. The model supplies finite worlds,
priors, and observations explicitly; arbitrary key sampling, inferred priors,
correlated root-representation draws, and adaptive adversaries remain outside
its scope.

## Backends and provenance

| Backend | Output and integration | Evidence and limits |
| --- | --- | --- |
| `ReferenceBackend(max_rows=100_000)` | Token; standard library | Exact expanded members, framed SHAKE-256 fallback; no secrecy claim |
| `PhfBackend(masked=False, max_rows=100_000)` | Token or masked response; lazy `phobic>=0.4,<0.5` | Verified members; masked mode has separate trusted HMAC-SHA256 counter expansion for arbitrary widths |
| `RibbonBackend(executable: Path, max_rows=100_000)` | Token; actual `lapidary::ribbon_retrieval<32>` native process | Four-byte output only, verified members; structural rank of physical stored solution words |

Training expansion enumerates all input representations, is capped before
allocation, and uses the first output representation. Inputs use a shared
length-framed tuple encoding. Evidence records distinguish `EXACT`,
`MODEL_CONDITIONAL` and `EMPIRICAL` descriptions; they are not formal proofs.

`idealized_output_law(stored_words, codebook, max_words=65_536)` enumerates the
GF(2) stored-word span under an explicit **uniform draw from that span** and
returns exact decoded and rejection masses. This is a conditional model, not a
measurement or proof of actual ribbon non-member uniformity or adaptive security.

The helper builds against the existing pinned artifact headers under
`papers/codec-controlled-retrieval/artifact/include`, pin
`be92fa6f1ea982f0758851e830e3a9aee94ee357` (see that artifact's `PROVENANCE.md`).
No synced header is modified. Transport uses checked `TFR1` binary length
framing. Serialized native artifacts are framework-generated local state, not
an untrusted interchange format; stored-word inspection depends on the pinned
little-endian format. Native branch coverage is not measured by Python coverage.
Subprocess-per-query overhead favors small experiments.

The wheel includes Python modules; native source/build and pinned headers live
in the repository. Build the helper from this checkout and supply its absolute
path when running an installed wheel elsewhere:

```bash
.venv/bin/python -m build
trapdoor-demo --ribbon-helper /absolute/path/to/framework/build/native/ribbon_bridge
# or: python -m trapdoor_framework.demo --ribbon-helper /absolute/path/to/helper
```

`TRAPDOOR_RIBBON_BRIDGE` also selects the helper. No general source compiler,
loops, higher-order functions, optimizer, or security proof is implemented.
