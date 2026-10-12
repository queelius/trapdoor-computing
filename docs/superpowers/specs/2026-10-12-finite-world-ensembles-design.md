# Finite-world ensemble analysis

## Intent and authorization

Continue the framework after the user's request to proceed. His earlier request
to work autonomously and review afterward remains in force. Preserve the local
branch and original research sources; neither publication nor merging is needed.

The first framework conditions every experiment on one fixed set of codebooks
and artifacts. The next useful research question is how observations change
when several possible secret keys/codecs induce different meanings for the same
public bytes. Deliver exact finite mixtures, with visible side information
declared explicitly and key-reuse examples whose answers can be derived by hand.

An ensemble layer is preferable now to a general compiler or a new empirical
non-member study: it closes a concrete modeling gap while reusing the existing
execution and channel analysis. General compilation needs new operational
semantics; empirical non-member studies need sampling/error models. Both remain
separate work.

## Constraints

- Python 3.11+; standard-library production code only; no new dependencies.
- Preserve the existing `analyze_program` signature and default results.
- Code and tests live in `framework/`; do not edit legacy libraries, papers, archives, or pinned native headers.
- All probability masses and guessing probabilities remain exact `Fraction` values; only mutual information uses floating point.
- World identities, trusted codebooks, latent inputs, and recovery secrets are never implicitly supplied to observers.
- Public metadata is explicit; results describe the declared finite experiment, not hidden-key cryptographic security.
- Construction/execution use objects and typed records, not string dispatch registries.
- Author metadata: Alexander Richard Towell <lex@metafunctor.com>.

## Data model and API

Add `ensembles.py` with frozen dataclasses:

```python
AnalysisWorld(
    probability: Fraction,
    plan: ExecutionPlan,
    input_codebooks: tuple[Codebook, ...],
    output_codebooks: tuple[Codebook, ...],
    input_law: Mapping[tuple[int, ...], Fraction],
    public_context: Hashable = (),
)
PublicView(public_context: Hashable, trace: tuple[PublicEvent, ...])
EnsembleAnalysis(
    cases: int,
    joint_outputs: Mapping[tuple[LatentInput, DecodedOutput], Fraction],
    error_probability: Fraction,
    per_input_error: Mapping[LatentInput, Fraction],
    observation: ChannelAnalysis,
    per_world: tuple[ExactAnalysis | None, ...],
)
analyze_ensemble(
    program: Program, worlds: tuple[AnalysisWorld, ...], *,
    observer: Callable[[PublicView], Hashable] | None = None,
    secret: Callable[[LatentInput], Hashable] | None = None,
    max_cases: int = 100_000,
) -> EnsembleAnalysis
```

Normalize collection inputs to tuples and copy probability mappings behind
read-only views. Validate probability types/nonnegativity and public-context
hashability when constructing a world. The analyzer requires total world mass
exactly one and at least one positive world. World-local input laws normalize
to one, permitting correlations between the latent input and world. Validate
codebooks, nominal types/spaces, all latent tuples, and zero-mass rows/worlds.
Unhashable observer or secret results fail clearly. Arbitrary user-supplied
hashable objects and trusted backend objects are expected to remain stable.

`per_world` follows supplied world order, with `None` for zero-probability worlds.
It is trusted diagnostic data. It is not part of `PublicView`. The default
secret is the latent input tuple; the default observer returns the whole view.
The view includes the supplied public context and existing public events,
including their nominal port metadata, but no automatic world index or label.
A caller can deliberately include a revealed key or artifact fingerprint in
`public_context`. The framework cannot infer every adversary-visible artifact
detail; the caller must declare that information or an appropriate projection.

## Exact semantics and shared machinery

For world `w`, latent tuple `x`, and one root-representation tuple `r`, the mass
is `P(w) * P(x | w) / N(w,x)`. As before, representation draws are uniform and
conditionally independent across distinct root ports; shared references reuse
the same draw. Correlated representation draws remain out of scope.

Aggregate joint output and secret/observation masses across worlds first. Then
call the existing channel analyzer on that mixed law. **Do not average
world-conditional mutual information or posterior guessing.** Per-input error
uses the aggregate erroneous mass for that input divided by its aggregate
input mass. Include only positive-marginal inputs in that mapping. Aggregate
correctness is measured against the same semantic `Program` for all worlds;
output codebooks may differ between worlds but output types must match it.
The reference program does not require each execution plan to use identical
internal nodes or output references. Preserve existing analysis of alternative
or faulty implementations with compatible input/output representation contracts.

Extract private preparation and execution helpers from `analysis.py` so the
single-world and ensemble entry points share validation, enumeration, decoding,
and observation accumulation. Preserve existing public behavior and the tiny-
probability MI regression. Avoid two copies of the analysis loop.

Preflight **all** worlds and the sum of positive-world representation cases
before any plan execution, observer call, or secret callback. The global cap
counts cases, not probability magnitude; even a very unlikely positive world
counts. Zero-probability worlds are validated, then never executed and contribute
zero cases. Calculate product sizes before Cartesian expansion. Invalid later
worlds or a cumulative cap breach must not execute earlier valid worlds.

## Acceptance experiments

Build actual finite identity graphs with the reference backend. A bit under
key `k` is represented by the byte for `x XOR k`. Compiled codebooks and plan
spaces agree independently in each world. Nominal spaces may be shared across
alternative hypotheses; this does not authorize mixing keys within an execution.
The examples observe ciphertext inputs and declared public context only. They
do not assert that opaque artifact contents or other metadata are hidden.

The executable experiment module `python -m trapdoor_framework.ensemble_demo`
emits structured JSON with cases, exact error, prior/posterior guessing, MI,
world count, observer scope, and model assumptions for:

| Experiment | Worlds | Cases | Prior guessing | Posterior guessing | MI |
| --- | --- | --- | --- | --- | --- |
| One uniform bit, hidden independent uniform key | 2 | 4 | 1/2 | 1/2 | 0 bits |
| Same bit/key, key revealed in public context | 2 | 4 | 1/2 | 1 | 1 bit |
| Two independent uniform bits, one reused uniform key | 2 | 8 | 1/4 | 1/2 | 1 bit |
| Two independent uniform bits, independent uniform keys | 4 | 16 | 1/4 | 1/4 | 0 bits |

Every graph is exactly correct. In the reuse example ciphertext equality
reveals input equality: use this as a tested interpretation of the joint law.
The per-world channels in the hidden-key case disclose the bit fully; the
mixed channel does not. This distinguishes correct mixing from averaging.

Additional tests cover unequal world weights, input/world dependence,
world-dependent correctness, zero-probability worlds, malformed laws,
global preflight limits, collection mutation, public nominal metadata, and
trusted-recovery trace boundaries. A single-world ensemble must agree with the
existing analyzer when observer projections are equivalent.

## Delivery and limits

Document APIs and examples in `framework/README.md`; add a practical
`make ensemble-demo` target. Extend `framework/VALIDATION.md` with new evidence
without erasing the original milestone. Run full framework tests with both
existing integrations, branch coverage, both demos, and an installed-wheel smoke
outside the source tree. Maintain the existing optional-native skip behavior.

This version adds finite uncertainty over explicitly supplied worlds. It does
not sample arbitrary keys, discover priors, constrain adaptive adversaries,
hide artifact identity automatically, or establish a new security theorem.
