# Independent AI review: composition and flatness

**15 November 2026.** Reviewer: a separate AI agent from the composition packet's author and the clean manuscript's integrating author. This is independent AI mathematical/code review, not human review, formal verification, or publication approval. I reviewed `composition/{README.md,replacement-prose.md,exact.py,test_exact.py,config.json,results.json,coverage.txt}` and the clean manuscript's `sec:composition` and `sec:flatness`. I did not edit those files. The primary-source bibliography and the rest of the manuscript are outside this review's certification scope.

**Assessment:** the retained finite-chain conditional composition theorem and flatness calculations are defensible. Two manuscript findings were fixed and the fixes were checked. The requested interface clarification was also added and checked. The standalone replacement prose now includes the same explicit budget range in both proposed statements; both locations were verified. The composition packet accurately distinguishes supported probability facts from assumptions still needed for a concrete implementation.

## Findings and dispositions

1. **Missing probability-budget range, medium, fixed.** The first manuscript version did not explicitly require `eta_i in [0,1]`. Without that restriction its implication is false: two always-failing stages satisfy the displayed hypothesis with `eta_1=eta_2=2`, but the advertised upper bound is `1-(1-2)^2=0`. The current proposition explicitly includes the range. The proof then correctly applies the prefix recurrence, including zero-probability prefixes, and the subsequent union bound. The proposed standalone Property 4 and section 3 statements in `composition/replacement-prose.md` now also explicitly state `eta_i in [0,1]`; I verified both locations. The dossier README already states it. This finding is closed throughout the reviewed packet.

2. **Claimed preservation of the actual input law, medium, fixed.** The initial text said that an absorbing-error example preserved the “unconditioned input law.” It does not: the first stage transfers positive mass to an error token. The revision correctly says “ideal latent intermediate law.” This still demonstrates the intended survival-conditioning issue: standalone errors `1/4,1/4`, actual second-stage conditional error `1/3`, final error `1/2`, and unsupported product `7/16`. The packet's configured witness uses ordinary total tables rather than an added absorbing error symbol, but both have the same stated correctness-event calculation. They should not be described as identical concrete artifacts.

3. **Decoder-valid versus encoder-admissible inputs, low, fixed.** The packet's semantic-class formulation handles this correctly. A shared decoder alone does not discharge a downstream contract restricted to its encoder image. For example, let two intermediate tokens 0 and 1 both decode to the sole semantic value 0. Let the downstream encoder emit only token 1; let its table be correct on 1 and wrong on 0. A correct upstream map can always produce 0. Both stages are exact on their separate encoder-generated benchmarks, but the composition fails. The main theorem remains sound because it assumes the downstream bound under the actual conditional execution law, which in this example has error one. Suggested clarification: if a guarantee covers only the encoder image, upstream tokens must belong to that admitted image or the guarantee must be established for their actual conditional law. This is a pedagogical condition for applying the theorem, not an additional missing hypothesis in its probability proof. The exact requested clarification is now present immediately after the codec-incompatibility example and was checked.

No additional mathematical blocker was found in the reviewed scope. The elementary product proof does not need independence. The exact accounting identity subtracts masking mass, so independent failures do not in general make final error equal the any-failure probability. Fresh representation randomization need not fix a shifted semantic input law. The allocation formula requires disjoint token sets and uniform conditional selection, both explicitly stated. The entropy-continuity proof, singleton caveat, ambient-support distinction, and balanced-hypothesis classification statement are correct as scoped.

## Independent reproduction

I copied the three executable inputs `exact.py`, `test_exact.py`, and `config.json` to a temporary directory, leaving the author's packet untouched, and ran:

```text
python3 -m unittest -v test_exact
python3 -m coverage run --branch --source=exact -m unittest test_exact
python3 -m coverage run --append --branch --source=exact exact.py
python3 -m coverage report -m
```

All commands exited zero. All 11 tests passed. Re-running `exact.py` reproduced the saved `results.json` exactly after JSON parsing. Coverage independently reproduced 80/80 statements and all 34 branches, reported as 100%. The coverage run includes both the import and script-entry paths. This is code-execution coverage, not evidence that every possible mathematical claim or adversarial application has been verified.

The tests include meaningful independent expected values, exhaustive small maps, two million input representations, shifted semantic and representation distributions, incompatible codecs, survival conditioning, masking, pairwise-independence insufficiency, zero/one rates, TV transfer, and malformed numerical/table interfaces. The harness is a finite analysis tool, not a general contract verifier: it does not encode an initial decoder or downstream encoder-image membership. The configured scenarios supply their intended initial encodings and semantic meanings externally. Its 100% coverage must not be used to claim validation of arbitrary caller-provided semantic contracts or arbitrary untyped JSON inputs.

The independent checks are now saved as `check_composition_flatness.py`, which imports no colleague implementation and reads only the declarative `composition/config.json`. Run from the repository root:

```bash
python3 monograph/revision-2026-11-15/reviews/check_composition_flatness.py > monograph/revision-2026-11-15/reviews/composition-flatness-results.json
```

The script exits nonzero on a failed check. Its raw JSON records the configuration hash, interpreter version, exact rational results, enumerated case counts, numerical tolerance, visible-bit control, and pairwise-independence outcomes. This executable handoff preserves the same bounded review calculations and introduces no further theory investigation.

I independently obtained:

| Quantity | Independent result |
| --- | --- |
| Latent-law shift | Standalone errors `(0,1/4)`, final error 1, prefix survival `(1,1,0)` |
| Representation-law shift | Standalone errors `(0,1/2)`, final error 1, prefix survival `(1,1,0)` |
| Codec mismatch | Standalone errors `(0,0)`, final error 1, prefix survival `(1,1,0)` |
| Disjoint failures | Standalone errors `(1/4,1/4)`, final error `1/2`, prefix survival `(1,3/4,1/2)` |
| Three-stage budget | `1-(99/100)(98/100)(99/100)=19751/500000=0.039502` |
| Fixed-table representation count | `2(100^3-99*98*99)=79004` failures among 2,000,000 inputs |
| Two independent quarter-probability flips | Any failure `7/16`, odd parity/final error `3/8`, masked mass `1/16` |

For each configured scenario, the independent calculation directly propagated the initial atom through its latent and concrete integer arrays, compared the final decoded value, and accumulated each prefix event using rational arithmetic. It did not reuse the implementation's probability helpers or stage analyzer.

For flatness, I independently enumerated 525 cases: latent alphabet size 2 through 4, every nonnegative integer source-count vector summing to 4, and every positive integer multiplicity vector summing to 6. In every case, explicit token-level TV from the uniform law on six tokens equaled `0.5*sum_x abs(D(x)-K(x)/6)` exactly as a `Fraction`. This includes zero-mass semantic values, verifying the formula while showing why assigning them tokens prevents exact flatness.

For entropy continuity, I enumerated 714 distributions: alphabet size 2 through 5 and all nonnegative integer count vectors summing to 8. Direct entropy was never below `log2(N)-h2(d)-d*log2(N-1)` within `1e-12` floating-point tolerance; minimum displayed slack was negative zero. This finite numerical check supports the already valid coupling proof; it does not replace that proof. The visible-bit witness can be counted in eight equally likely `(L,B,K)` worlds: every two-bit token has probability `1/4`, but the observed first coordinate fixes `L`, leaving only one bit of uncertainty in `(L,B)`.

The exact TV-transfer inequality in the packet is valid for a common bounded failure function and laws including all state that affects that function. Its stated requirements prevent silently applying a token-marginal distance while omitting hidden build/input correlations. The pairwise-independence counterexample has outcomes `(0,0,1),(0,1,0),(1,0,0),(1,1,1)`: every bit and pair has the claimed marginal, but every world contains a failure. Mutual independence cannot be weakened to pairwise independence in the product argument.

## Reviewed snapshots and limits

The composition packet's hashes at review were:

```text
README.md   b1ca43b18251274980966385c5ac69fbefdcf106fec13cddb537b54f3ea775b3
exact.py    163f24ab1da2dec473130a304a0a50c2cfeda145bea349f8a3c01d5f1561abf0
test_exact.py 199207fac3fc7bb15cccb69f2f0b79b304cce0297f92c24a1002685ca42af477
config.json 7ff899f67865fd2b8469e59339006529fe8dab65cbc9fbb463887a4ecf6c26ba
```

The checked manuscript after all three manuscript dispositions had SHA-256 `6b15f40c0ff841c50b2994aac7451cc3ea81be44d3324e7f0a68320904aacd48`. The integrating author is editing citations and layout concurrently; this hash identifies a reviewed snapshot, not a final release. Section labels, rather than page or line numbers, identify the review scope. The replacement-prose budget-range disposition is closed; its checked SHA-256 is `70bfe340bebdb20ae13f9eb47456adb613a883547833d2e52695633235ad18e2`. No independent novelty assessment, proof-assistant check, human peer review, or examination of an actual hash-based implementation is implied by this review.
