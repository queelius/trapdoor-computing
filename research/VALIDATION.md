# Research baseline validation

Validated **October 13, 2026**, against framework base `079a6a5`, using Python
3.11.15, installed phobic 0.4.1, and the built native Ribbon helper. Research
changes add standalone studies and documents; framework algorithms and pinned
native sources are unchanged in this increment.

## Tests and reproduction

From the repository root, with the framework environment and native helper built:

```bash
TRAPDOOR_RIBBON_BRIDGE="$PWD/framework/build/native/ribbon_bridge" framework/.venv/bin/python -m pytest framework/tests research/experiments -q
framework/.venv/bin/python research/experiments/artifact-observation/run.py > /tmp/trapdoor-artifact-results.json
framework/.venv/bin/python research/experiments/history-refresh/run.py > /tmp/trapdoor-history-results.json
cmp /tmp/trapdoor-artifact-results.json research/experiments/artifact-observation/results.json
cmp /tmp/trapdoor-history-results.json research/experiments/history-refresh/results.json
```

The final independent acceptance run passed **265 tests, zero skips**, including
20 new study tests and existing PHF/native integration. Fresh CLI processes
reproduced both saved JSON files byte for byte. Exact probabilities are rational;
reported mutual information uses floating-point arithmetic.

| Result | SHA-256 |
| --- | --- |
| Artifact observation | `e2ad3c7a916951bdb44b83ad1dc71f36b13d9ebec6339ba4ba460ca38cc2db0d` |
| History and refresh | `27018f1363ada32de2526832ae49509db7ecd65194aecc2db37281af9e6478a8` |

## Main finite results

All six AND configurations have zero correctness error. Observing the original
ordered table and execution gives full two-bit input disclosure for every codec
regime. Physical canonicalization retains full disclosure for separate bit
codecs; a uniform joint input permutation reduces posterior guessing from one
to `1/2`, with `0.8112781244591329` bits of information. Prior guessing is `1/4`.
Artifact-only views have zero information about the independently sampled input.

The fiber-size oracle checks **92 surjections**, two priors each, **159,438**
key/input cases and **16,244** posterior rows. Every posterior matches the
predicted restriction of the prior to a fiber-size class.

The GF(4) study enumerates **64 shared-key** and **256 independent-key** cases.
Each epoch alone reveals zero information. Shared-key pairs disclose the entire
two-bit secret; independent-key pairs reveal zero information in this model.
These are finite controls, not general protocol or computational-security claims.

## Coverage and review

Coverage combines the full test suite with both CLI paths:

```bash
mkdir -p framework/build/research-20261013
TRAPDOOR_RIBBON_BRIDGE="$PWD/framework/build/native/ribbon_bridge" framework/.venv/bin/python -m coverage run --rcfile=research/coverage.ini -m pytest framework/tests research/experiments -q
framework/.venv/bin/python -m coverage run --append --rcfile=research/coverage.ini research/experiments/artifact-observation/run.py > /tmp/trapdoor-artifact-results.json
framework/.venv/bin/python -m coverage run --append --rcfile=research/coverage.ini research/experiments/history-refresh/run.py > /tmp/trapdoor-history-results.json
framework/.venv/bin/python -m coverage report --rcfile=research/coverage.ini
```

| Python scope | Statements | Branches |
| --- | --- | --- |
| New research scripts | 261/261 (100%) | 56/56 (100%) |
| Existing framework | 877/904 (97.01%) | 259/280 (92.50%) |

Existing gaps cover defensive/error and demo paths. Native C++ branch coverage
was not measured. Coverage indicates execution, not proof of a research claim.
The implementation recorded 20 expected failing tests before the study code,
then passing focused and full runs. Detailed local logs and coverage data are
in ignored `framework/build/research-20261013/`; this document preserves the
acceptance totals and reproduction commands.

An independent code review found no actionable issues within the declared
scope. Its read-only probe reconstructed all **18 serialized channels**,
confirmed **400 distinct artifact observations**, and checked **432** exact
decoding/posterior targets. Scientific review checked the finite derivations and
claim boundaries; finite tests and internal review do not establish novelty.

The literature catalog contains **35 primary-source records**, with selective
inspection depth recorded for each. No external analysis tool or published
benchmark was reproduced. The five-track program contains **22 claim records**;
the three remaining experiment directories contain designs, not measured results.
