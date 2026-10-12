# Validation and review record

## Delivered scope

Validated on October 12, 2026, on branch `codex/finite-trapdoor-framework`,
starting from `8845791`. This is an executable finite research framework, not a
general source compiler or a new cryptographic security result. Start with
[`README.md`](README.md) for installation and a runnable example; the
[repository assessment](../docs/research/2026-10-12-repository-assessment.md)
connects the implementation to the papers and historical code.

Implementation commits:

- `c3ddbf4`: design and implementation plan.
- `1b6b7fe`: finite semantics, representations, contracts, and training.
- `459277b`: reference, PHF, native ribbon, and GF(2) analysis.
- `1d59b72`: graph execution, exact observations, demo, and documentation.
- `39d97ed`: shared optional-native test availability handling.

The managed worktree is
`/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`. The original working
checkout, its existing `AGENTS.md`, historical moves, nested Python repository,
manuscripts, and pinned headers were preserved. The branch is local for review.

## Acceptance evidence

Environment: Python **3.11.15**, phobic **0.4.1**, GNU C++ **13.3.0**, CMake
**4.4.4**. Native code uses lapidary pin
`be92fa6f1ea982f0758851e830e3a9aee94ee357`. The shell's default Python 3.10 is
not used for this package.

| Check | Result |
| --- | --- |
| Framework unit/property/integration suite | **188 passed; zero failures or skips** |
| Existing nested Python library | **127 passed** |
| Existing pinned C++ artifact | **8/8 CTest gates passed** |
| Real backend demo | Reference, token PHF, masked PHF, and native ribbon: **8 cases each, exact error 0** |
| Masked PHF boundary | Public-only compilation rejected; trusted mode uses recovery at nodes 0 and 1 |
| Package build | Source distribution and `trapdoor_framework-0.1.0-py3-none-any.whl` built |
| Installed-wheel smoke | External venv/cwd; standard-library import, module demo, and console CLI passed; all four backends exercised after installing phobic |
| Optional imports | Core, backend namespace, and demo import without loading phobic or site packages |
| Native dependency absent | **166 passed, 22 intentional skips**; an explicitly configured missing helper fails clearly |

The controller independently reran the three test suites, source demo, and
installed-wheel CLI after the implementation reports. The installed wheel was
tested under `/tmp/trapdoor-framework-wheel-task3-a4avqsj1`, with `PYTHONPATH`
removed and an absolute native-helper path. Native compilation emitted no
warnings. Independent task reviews approved both specification compliance and
quality for each of the three stages, with no deferred findings. Whole-branch
review of `8845791..8daac58` found no blocking issue and one minor test-harness
portability issue. Commit `39d97ed` fixed that issue; independent scoped review
confirmed it addressed with no new findings. The controller then reran the full
188-test suite with both integrations and refreshed coverage. No findings remain.

Run from `framework/`:

```bash
make native
TRAPDOOR_RIBBON_BRIDGE=build/native/ribbon_bridge .venv/bin/python -m pytest tests -q --cov=trapdoor_framework --cov-report=term-missing --cov-report=json:build/final-coverage.json
.venv/bin/python -m trapdoor_framework.demo --ribbon-helper build/native/ribbon_bridge
.venv/bin/python -m build
```

Session-specific baseline commands (their environments were prepared during the
repository audit):

```bash
ctest --test-dir /tmp/trapdoor-code-evidence-cpp --output-on-failure
# From the original checkout's src/cipher-maps/:
PYTHONDONTWRITEBYTECODE=1 /tmp/trapdoor-code-evidence-py/bin/python -m pytest tests/ --timeout=120 -p no:cacheprovider -q
```

Local generated evidence is under `framework/build/`: `final-coverage.json`,
`final-demo.json`, `final-wheel-demo.json`, `task-3-build.log`, and wheel-smoke
logs. Generated evidence and environments are ignored, not published artifacts.

## Coverage and regression targets

Python coverage: **725/750 statements (96.67%)**, **228/248 branches (91.94%)**,
or **953/998 combined opportunities (95.49%)**. Execution and analysis each
have 100% statement and branch coverage. No numerical threshold is configured.

Uncovered paths include defensive constructor/type checks, some error paths for
faulty backend dependencies or subprocess responses, and CLI lines executed
outside the coverage process. Native branch coverage was not measured; real
process tests exercise member retrieval, batch queries, malformed framing,
duplicate keys, output widths, and corrupted pinned serialization.

Substantive regression targets include:

- Caller mutation cannot alter semantic tables, graph collections, or codebooks.
- Nominal type/space mismatches fail even when names and widths match.
- Shared roots and reused nodes preserve their joint behavior; constants and
  multiple outputs obey the same contracts.
- Training and exact enumeration reject excessive expansion before execution.
- PHF masks preserve 16-, 32-, 48-, and 64-byte outputs and ordered tuple framing.
- A downstream uniform-input error of `1/100` becomes composite error `1` when
  the predecessor concentrates on its failing value.
- An eight-symbol public identity channel has prior guessing `1/8`, posterior
  guessing `1`, and mutual information `3` bits despite uniform outputs.
- Public events contain masked responses before recovery. A recovered token
  appears only if it becomes a later public evaluator input.
- GF(2) laws use exact rational decoded/rejection masses and state the
  uniform-stored-span assumption explicitly.

The demo's default full-trace observer has posterior guessing probability `1`
for all four constructions under its fixed, known-codebook ensemble. Correct
execution and masking do not turn that experiment into a confidentiality proof.

## Limits and next research steps

The package uses finite integer-indexed nominal types and acyclic graphs. It
enumerates all positive-probability inputs and uniform representations per root
value, with independent representation draws across distinct root ports.
Latent input laws may be correlated. Correlated representation choices, random
key/codec ensembles, adaptive observers, loops, higher-order closures, and an
optimizer remain extensions. Mutual information uses floating point; extremely
small contributions can round away. `compile_program` is the supported plan
construction path; manually forged execution records and mutation of trusted
third-party backend contracts are outside the validation model.

Ribbon outputs are four bytes. Its subprocess adapter favors small experiments,
depends on the pinned local serialization, and is not an advertised untrusted
interchange format. The wheel does not bundle its executable or repository
headers. A stored-word span bounds output support; actual non-member uniformity
and adaptive behavior require separate analysis. Public artifact exports exclude
codebooks and recovery secrets; a plan containing recovery is trusted state.

## Autonomous decisions

1. Proceed through design and implementation while the user is away, and retain
   a local reviewed branch. A mistaken direction costs reversible implementation
   rework; no merge or publication was performed.
2. Use nominal finite types with integer value indices and display-only names.
   This avoids Python equality and serialization ambiguities; richer value
   adapters will require additional work.
3. Build a separate package using actual phobic/lapidary backends while
   preserving the legacy sources and pins. This makes the trusted-unmask
   boundary explicit; the cost is maintaining adapters alongside those sources.
4. Keep final code review scoped to the delivered finite tool. Accept its five
   explicit exclusions: hidden-key/adaptive/non-member guarantees; correlated
   representations and general compiler extensions; native throughput, hostile
   remote artifacts, and binary wheels; forged execution records or mutated
   trusted extensions; and repeating the prior manuscript/archive audit. These
   are documented limits or earlier assessment work. Expanding them costs
   further research, API hardening, packaging/performance work, or a new
   historical evidence audit.
