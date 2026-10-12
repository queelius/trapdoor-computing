# Task 2 implementation report

Status: DONE. Task 2 is implemented and validated in
`/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`, branch
`codex/finite-trapdoor-framework`. No unresolved implementation blockers. Only
Task 2 backend modules, native helper, backend tests/helper and this report are
owned by this task. No runtime, compiler, analysis, demo, package-root exports,
archived sources, nested library, manuscripts or pinned headers were changed.

## Exact API handoff

Import from `trapdoor_framework.backends`; importing this namespace does not
import phobic or invoke a native executable.

- `ReferenceBackend(max_rows: int = 100_000)`
- `PhfBackend(masked: bool = False, max_rows: int = 100_000)`
- `RibbonBackend(executable: Path, max_rows: int = 100_000)`

Each is a frozen dataclass. Every construction row cap must be a positive actual
integer, excluding bool. Each implements:

```python
build(function: FiniteFunction,
      input_codebooks: tuple[Codebook, ...],
      output_codebook: Codebook) -> BuiltMap
```

Input collections are normalized before the shared `training_rows` helper, so
iterable/list callers cannot cause a consumed-generator contract mismatch.
Nominal input/output types and the expansion cap are checked before dependency
construction. Every input representation is trained. Constants have the framed
empty tuple as their single member. All query entrypoints use `validate_inputs`
and all output paths use `validate_word`.

`ReferenceArtifact` stores spaces, token port, evidence and an immutable mapping
of framed encoded keys to encoded outputs. Unknown well-formed queries use a
domain-separated SHAKE-256 fallback at the complete declared output width.
There are no retained codebooks, callable functions or latent tables.

`PhfArtifact` stores spaces, output port, evidence, the real phobic PHF and a
fixed tuple `slots` whose length equals `phf.range_size`. Every slot has the full
output width. Unused slots contain reproducible SHAKE-256 words; query application
does not grow or modify the slot array. PHF seed 42 makes token-mode construction
reproducible. Masked mode returns `PortForm.MASKED_RESPONSE` and a separate
`PhfRecovery(input_spaces, output_space, secret)` with a newly generated 32-byte
secret. The artifact contains neither recovery nor its secret. Recovery's
`recover(inputs, response)` validates the exact spaces/widths and XORs the
response with an HMAC-SHA256 counter expansion. The context domain separates the
construction, includes the output width, and includes the shared ordered tuple
framing. Counter blocks cover arbitrary output widths; 16, 32, 48 and 64 bytes
are exercised. Tuple boundary changes alter the mask even when raw concatenated
input bytes and the secret agree. `secret` is suppressed from repr.

`RibbonArtifact` stores spaces, token port, evidence, resolved executable path,
actual native `serialized` bytes, `stored_words: tuple[bytes, ...]` representing
its **physical solution entries**, and `basis: tuple[bytes, ...]`. `rank` is a
property returning `len(basis)`. It implements the contract `apply(inputs)` and
also `apply_many(queries: tuple[tuple[bytes, ...], ...]) -> tuple[bytes, ...]`,
including empty batches. These expose no semantic decoder. Use
`idealized_output_law(artifact.stored_words, output_codebook)` on the trusted side
for the demo; no output codebook needs to be retained inside the artifact.

### GF(2) utilities and conditional law

- `gf2_basis(stored_words: tuple[bytes, ...]) -> tuple[bytes, ...]` performs
  highest-pivot GF(2) elimination, returning independent words of the same width.
  All nonempty input words must be immutable bytes, nonempty, and share a width.
  Empty input returns an empty basis.
- `gf2_rank(stored_words: tuple[bytes, ...]) -> int` returns basis size.
- `idealized_output_law(stored_words: tuple[bytes, ...], codebook: Codebook,
  max_words: int = 65_536) -> SpanOutputLaw` validates word widths and a positive
  actual-integer cap. It checks `2**rank` before span allocation or decoder calls.
- `SpanOutputLaw` is frozen, with `rank: int`, `span_size: int`,
  `decoded_masses: tuple[Fraction, ...]` in latent-index order,
  `rejection_mass: Fraction`, and `evidence: tuple[Evidence, ...]`.

An empty basis produces the singleton all-zero span at the codebook width.
The small two-bit example `[0,2]`, represented as byte words, has rank one and
span `{0,2}`. Tests check both decoding all this span and rejecting one member,
including exact normalization of decoded and rejection masses. A 64-dimensional
span is rejected before any decoder call or exponential allocation.

The law's evidence is `MODEL_CONDITIONAL`: it assumes a uniform draw from the
supplied stored-word span and the supplied decoder. It expressly does not assert
actual ribbon non-member uniformity or any adaptive query guarantee. Ribbon's
separate `EXACT` structural evidence asserts that every native query is an XOR
combination of physical stored solution words and therefore has at most
`2**rank` possible outputs. Its rank is computed from the actual pinned-format
serialized solution vector, not inferred from training output rank. No equality
of those ranks is needed for this claim. The larger regression fixture verifies
the actual rank is two for its 512-row construction.

## Native implementation and provenance

`framework/native/CMakeLists.txt` builds a C++23 `ribbon_bridge` with the
repository's actual headers under
`papers/codec-controlled-retrieval/artifact/include`. It requires neither Catch2
nor an additional download. Pin:
`be92fa6f1ea982f0758851e830e3a9aee94ee357`, as recorded in the existing
`papers/codec-controlled-retrieval/artifact/PROVENANCE.md`. No upstream or synced
header was modified.

The helper uses `lapidary::ribbon_retrieval<32>::builder`, `serialize`,
`deserialize` and `lookup`; there is no generated lookup-table replacement.
Python rejects output widths other than four bytes before subprocess invocation.
Native build and Python batch apply each verify every expanded member.

The binary process protocol is `TFR1` followed by unsigned 64-bit big-endian
counts and blob lengths. Output words are four-byte big-endian integers:

- `build`: row count, repeated key blob and output blob. Response: native
  serialization blob.
- `apply`: native serialization blob, query count, repeated key blobs. Response:
  query count and repeated output blobs.

The outer protocol checks magic, short reads, lengths, counts, duplicate/empty
build keys, output width, trailing requests, helper modes and errors. Responses
are assembled before writing stdout; failures produce a nonzero exit code and
stderr without a partial successful response. Counts are bounded by actual
remaining request bytes before count-based allocation, avoiding allocations from
huge declared counts. There is no unrelated hard transport-byte ceiling: a
successfully built artifact has no separate artificial input-byte bound beyond
its declared shape. Input bytes are accumulated under normal host memory limits.

The pinned native serialization is little-endian `uint32 width`, then `uint64`
seed, row count, key count, vector count, followed by physical `uint32` solution
words. Inspection found that upstream `deserialize` does not validate consistency
between row count and vector count or reject trailing bytes. The adapter checks
these, width 32, positive key count, at least 64 solution rows, and solution
length before any lookup. Regression tests mutate width, row count, vector
count, empty solution and trailing artifact bytes. Python validates the same
pinned layout when exposing stored words, and checks native response framing.
This remains framework-generated local serialized state, **not** an advertised
hardened interchange format for arbitrary remote artifacts. The parser is
intentionally tied to the documented pin.

## TDD and validation

Read the Task 2 brief, design, Task 1 API report, root CLAUDE.md, TDD skill and
its `writing-good-tests.md` reference before implementation. Created behavioral
backend tests before writing backend production modules.

Initial RED command, from `framework/`:

```text
.venv/bin/python -m pytest tests/test_reference.py tests/test_phf.py tests/test_gf2.py tests/test_ribbon.py -q --tb=short
```

Result: **35 failed, 12 skipped**. Failures were explicit test failures from the
absent backend namespace; collection succeeded. Native behavior cases initially
skipped because the not-yet-built helper was unavailable. An explicit configured
native-helper run exposed **2 failed, 12 setup errors** from its absence. These
are dependency/setup failures, not evidence that malformed native requests were
behaviorally rejected. Native behavioral cases were then run against the actual
compiled helper in every final GREEN suite. During implementation a shell command
used root-relative paths from `framework/`, so those writes/build attempts failed;
corrected the working-relative paths, then configured and built successfully.
No unreported final failures remain.

Installed optional `phobic>=0.4,<0.5` into the existing Python **3.11.15** venv.
Resolved **phobic 0.4.1**, built and imported the real C extension. Tests exercise
real build/query and serialize/from_bytes roundtrips in both token and masked
modes, preserving every member and non-member output through PHF serialization.

Commands:

```text
cmake -S native -B build/native
cmake --build build/native -j 4
TRAPDOOR_RIBBON_BRIDGE=build/native/ribbon_bridge .venv/bin/python -m pytest tests -q
TRAPDOOR_RIBBON_BRIDGE=build/native/ribbon_bridge .venv/bin/python -m pytest tests -q --cov=trapdoor_framework --cov-report=term-missing --cov-report=json:build/task-2-coverage.json
PYTHONPATH=src .venv/bin/python -S -c 'from trapdoor_framework.backends import ReferenceBackend, PhfBackend, RibbonBackend; print("stdlib-only backend import succeeds")'
git diff --check
```

First GREEN: **110 passed**. Expanded GREEN: **147 passed**, **zero skipped**,
including all 63 Task 1 cases and all 84 Task 2 cases. Final plain suite after
native transport-ceiling removal and helper rebuild: **147 passed**. Native
compiled with GNU C++ 13.3.0 and `-Wall -Wextra -Wpedantic`, with no emitted
warnings. Dependency-free import and diff whitespace checks passed.

The coverage JSON reports Python coverage only, with branch tracing enabled.
Overall: **483/502 statements = 96.22%**, **137/156 branches = 87.82%**;
**620/658 combined statement-and-branch opportunities = 94.22%** (terminal rounds
to 94%). It is incorrect to describe that combined percentage as statement-only
coverage. Backend details:

| Module | Statements | Branches | Combined branch-enabled coverage |
| --- | --- | --- | --- |
| backends exports | 5/5 (100%) | 0/0 | 100% |
| reference | 30/30 (100%) | 2/2 (100%) | 100% |
| PHF | 61/62 (98.39%) | 7/8 (87.50%) | 97.14% |
| GF2 | 55/56 (98.21%) | 23/24 (95.83%) | 97.50% |
| ribbon | 88/92 (95.65%) | 16/20 (80%) | 92.86% |

Uncovered backend statements/branches are GF2 rejection of a mutable word after
an initial immutable word (initial mutable-word rejection is covered); PHF's
post-construction verification failure with a faulty dependency; ribbon's failed
native-process response, response-count mismatch, non-Path constructor input,
and failed member verification after native build. The real dependency/native
success paths, shape validations, early caps and parser-corruption paths are
covered. Native branch coverage was not measured; native behavior is exercised
by actual process integration tests. Existing research-artifact and nested
legacy-library regression suites are parent-wide validation responsibilities;
this task edits neither component. The full framework test command was run,
not just isolated backend files.

## Self-review and concerns

Reviewed each brief requirement against implementation and test behavior. All
backend widths remain byte widths; no digest-width truncation defect exists.
Masks use secret material exclusively in separate trusted recovery. Public
artifacts contain only representation contracts and encoded construction state.
All input tuples use the shared length framing. Training row caps are enforced
before expanded rows/dependency work; span enumeration caps precede exponential
allocation. Backend choice uses objects/protocols without a registry. Optional
imports are lazy, and parsing uses typed binary structure rather than regex or
parallel feature mappings. Constant functions, nominal mismatches, malformed
query shapes, all representations and real native/PHF behavior are checked.

The ordinary limits are deliberate design limits: local C++23 helper, pinned
little-endian serialized state, subprocess-per-evaluation overhead, four-byte
ribbon output words, explicit trusted PHF recovery, and conditional-only span
laws. No security, uniformity or confidentiality claim was added. No unresolved
concerns remain beyond these documented limitations.
