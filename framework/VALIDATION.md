# Validation and review record

## Finite-world ensemble milestone

Validated October 12, 2026, extending `198bb83` on the same local branch and
managed worktree described below. `AnalysisWorld` specifies a weighted plan,
codebooks, conditional input law, and declared public context. `analyze_ensemble`
mixes exact joint laws before calculating guessing probabilities and mutual
information. It shares enumeration with `analyze_program`, preserving that API.
See the [design](../docs/superpowers/specs/2026-10-12-finite-world-ensembles-design.md)
and [implementation plan](../docs/superpowers/plans/2026-10-12-finite-world-ensembles.md).

Implementation commits: `4edf005` (shared analyzer and weighted worlds),
`2915265` (reference-program compatibility clarification), and `5d265fb`
(executed key-reuse experiments, documentation, and packaging checks).

### Current acceptance evidence

| Check | Result |
| --- | --- |
| Complete framework suite, real PHF and native ribbon | **245 passed; zero failures or skips** |
| Native helper unavailable, external working directory | **223 passed; 22 intentional skips** |
| Independent installed-wheel check, without optional dependencies | JSON matches the source demo exactly; empty stderr |
| Statement coverage | **877/904 (97.01%)** |
| Branch coverage | **259/280 (92.50%)** |
| Combined coverage opportunities | **1136/1184 (95.95%)** |
| Shared analyzer and ensemble module | **100% statement and branch coverage** |
| Scope and provenance | Only framework and design/plan documentation changed; canonical author metadata; no whitespace errors |

These checks were rerun by the controller after implementation and independent
task reviews. Both task reviews approved specification compliance and quality
with no findings. Final whole-change review of `198bb83..d799c22` found no
actionable defects. Its independent focused probe matched hand-derived results
combining unequal representation counts, dependent input laws, faulty execution,
and overlapping observations. No implementation fixes were needed or findings
deferred. The implementer also verified
both demos, `make ensemble-demo`, the README example, and fresh source/wheel
builds. Its external wheel environment is
`/tmp/trapdoor-ensemble-wheel-nhx1enqt/venv`; the controller confirmed imports came
from that installation and phobic was absent. The unchanged legacy Python and
C++ suites retain the earlier milestone results below; they were not rerun for
this extension.

Run from `framework/`:

```bash
TRAPDOOR_RIBBON_BRIDGE=build/native/ribbon_bridge .venv/bin/python -m pytest tests -q --cov=trapdoor_framework --cov-report=term-missing --cov-report=json:build/ensemble-final-coverage.json
.venv/bin/python -m trapdoor_framework.ensemble_demo
```

Current local evidence: `build/ensemble-final-tests.log`,
`build/ensemble-final-coverage.json`, `build/ensemble-no-native-tests.log`,
`build/ensemble-final-wheel-demo.json`, and `build/task-2/` (builds, demo outputs,
and wheel-install records). Generated evidence remains ignored. The two new
demo CLI lines missed by coverage run successfully in subprocess checks;
remaining gaps are mainly the existing defensive/error paths listed below.
Native branch coverage remains unmeasured.

### Executed experiments and interpretation

All examples compile and execute reference-backed identity graphs with exact
decoding and zero correctness error. They use independent uniform latent bits,
uniform key groups, and the one-byte encoding `x XOR k`.

| Declared experiment | Worlds / cases | Prior guessing | Posterior guessing | Mutual information (bits) |
| --- | --- | --- | --- | --- |
| One bit, hidden key | 2 / 4 | 1/2 | 1/2 | 0 |
| One bit, revealed key | 2 / 4 | 1/2 | 1 | 1 |
| Two bits, reused key | 2 / 8 | 1/4 | 1/2 | 1 |
| Two bits, independent keys | 4 / 16 | 1/4 | 1/4 | 0 |

For the reused key, ciphertext equality matches latent equality with probability
**1**; with independent keys that agreement is **1/2**. These are sums of exact
joint-law masses. Each fixed-key conditional channel fully reveals its input,
which demonstrates why averaging conditional leakage gives the wrong mixture
answer when the observer does not know the key.

The examples explicitly project ciphertext input bytes and declared context.
Artifact contents, fingerprints, and nominal port metadata are outside that
projection; no artifact secrecy is asserted. The default ensemble view retains
public events and their nominal metadata. Callers must declare observed side
information. This is a finite experiment, not a general cryptographic guarantee.

Preflight validates every world, including zero-probability worlds, and checks
the global positive-world case cap before execution or observer/secret callbacks.
World-dependent input laws and weighted per-input errors are supported. Uniform
representation draws remain independent across root ports within each world.
Correlated representation draws, adaptive interaction, and general key-family
security require further work. Mutual information remains floating point.

### Decisions for this extension

1. Continue the authorized autonomous work and retain a local reviewed branch.
   A mistaken direction costs reversible local rework; no merge or publication.
2. Prioritize weighted key/codebook worlds, addressing the known-codebook
   limitation. The cost is deferring general compilation and non-member studies.
3. Require explicit public context and retain the default full public event
   view. The examples choose a narrower projection; extending their conclusions
   to artifacts, correlated representations, or adaptive security costs further
   modeling and research.
4. Treat the semantic program as a behavioral reference, allowing alternative
   or faulty internal plans with compatible nominal inputs/outputs. This
   preserves the existing analyzer contract; internal structural safety still
   relies on honest plan construction.
5. Accept the final review's six scope exclusions, with these costs if expanded:
   general cryptographic/artifact/adaptive guarantees need additional models and
   proofs; correlated root draws need a joint representation sampler; forged
   plans or mutated backend contracts need API hardening; mutable custom
   hashable context needs a stronger ownership protocol; arbitrarily large demo
   key groups need construction-time resource controls (worlds grow exponentially
   before the analyzer's execution cap applies); and manuscript correctness or
   native coverage needs a separate evidence audit. Stable caller-owned context
   and supported plan construction remain the intended usage.

## Original framework milestone (historical)

The remaining sections record the preceding milestone through `198bb83`.
Their test counts and then-open extensions describe that earlier revision;
finite key/codebook ensembles are now implemented as described above.

### Delivered scope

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

### Acceptance evidence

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

### Coverage and regression targets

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

### Limits and next research steps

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

### Autonomous decisions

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
