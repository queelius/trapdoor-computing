# Exact and approximate inverse prefix-law studies

The source is uniform on a binary linear subspace and leaves are distinct.
`inverse.py` decides exact feasibility from rational leaf masses and returns a
minimum-rank witness or a checkable obstruction. It reuses the frozen codec
geometry types; the existing framework and studies are unchanged.

The first test run failed all 17 tests because the new solver did not exist.
After implementation, all 17 passed in 6.56 seconds. This includes 6,938 candidate
laws across all trees through width three (278 feasible), compared against
literal counting of independently enumerated subspaces. Tests also cover the
previous greedy counterexample, nonlinear/mixed branch rejection, stopped paths,
malformed inputs, CLI round trips and a rank-64 comb without support enumeration.
These are development results, not the final independent validation.

## Reviewed results and reproduction

The final study has **40 passing tests** and **98.47% combined statement/branch
coverage**. The full repository unit/integration suite passes **514 tests**.
The frozen [results](results.json) contain 45,805 known-law checks, 6,938 candidate
law checks (278 feasible), 5,050 reduction instances and 37,462 exact objective
checks. Independent reviews use separate subspace enumeration and literal decoding;
see the [cycle validation](../../exploration/validation.md) for the broader domains,
failure certificates, coverage limits and logs. Finite tests support the code;
the [proof](../../exploration/prefix-prior-art.md) establishes the general theorem.

From the repository root:

```sh
framework/.venv/bin/python -m pytest research/experiments/inverse-prefix/test_inverse.py -q
framework/.venv/bin/python research/experiments/inverse-prefix/run_study.py --output /tmp/inverse-study.json
```

Python 3.11+ standard library is sufficient for the study; tests require pytest.
Keep the adjacent `codec-geometry/run.py`, which supplies the frozen data types
and canonical witness transformation. `config.json` fixes the domains; do not
expand them without a discriminating question. Runtime fields vary. Compare all
other fields exactly when reproducing; setup, synthesis and validation timings
are separated and do not establish a speed claim against an optimized baseline.

The CLI accepts a JSON object with integer `width`, an array of binary strings
`leaves`, and integer numerator/denominator pairs `masses`:

```json
{"width":2,"leaves":["00","01","1"],"masses":[[1,4],[1,4],[1,2]]}
```

```sh
framework/.venv/bin/python research/experiments/inverse-prefix/inverse.py --input request.json --output response.json
```

The response contains a structured minimum-rank witness or a typed obstruction.
Inconsistent linear equations include an XOR certificate. Floating-point values,
Booleans, nonarray leaves, malformed bit strings and invalid distributions are
rejected before exact conversion. The API itself accepts only `int`/`Fraction`
masses. Repeated generator values remain legal in the underlying model, but
this free-generator inverse problem does not preserve a fixed training relation.

## Frozen investigation questions

Round 1 asks whether levelwise fair/deterministic splitting plus linear
consistency exactly characterizes every complete distinct-leaf prefix law.
Round 2 challenges nonlocal consistency and arbitrary choices on stopped paths,
then tests a constrained approximate inverse boundary. Candidate approximate
sources have rank k and full projection onto their first k coordinates, so are
graphs of linear forms. A fixed explicit trie converts nearest-codeword instances
to decoded TV minimization; repeated columns require an aggregated-bias target.
This is a reduction to known decoding complexity, not a new decoding algorithm.

Do not infer hardness for unrestricted source dimensions or changeable decoders.
All target laws, fixtures and primary-source comparisons are recorded separately.
