# Independent review of inverse prefix synthesis

October 15, 2026. Reviewed `inverse.py`, `approximate.py`, `run_study.py` and
`test_inverse.py`, with the imported codec types inspected for input validation.
The exact source hashes and reproducible observations are recorded in
[`independent-results.json`](independent-results.json). No study source was
edited by this reviewer.

**No core mathematical or implementation correctness blocker was found in the
reviewed version.** Two CLI boundary defects were found, corrected by the
parent, and independently retested. No reported issue remains open in the
reviewed scope.

## Findings and disposition

1. **Resolved: CLI conversion bypassed exact-input validation.** The original
   `Fraction(*pair)` conversion accepted singleton float arrays and Boolean
   numerators before `synthesize` could reject their original types. The leaf
   parser also accepted whitespace through Python's base-two integer parser.
   The revised `inverse.py:181–186` rejects nonbinary characters and requires
   two integer, non-Boolean components per rational. Independent subprocess
   checks now reject `[[0.5],[0.5]]`, `[[true,2],[true,2]]`, and the otherwise
   complete leaf list `[" 0","01","10","11"]`, without writing a result.

2. **Resolved: JSON collection types were not enforced.** At the earlier
   hash `60c78a813494856e5a49f073d7e891ed236bf7b0fdca0c5975508de5d970087c`,
   `leaves: "01"` and `leaves: {"0": true, "1": true}` are both silently
   interpreted as the two-leaf list. Both return a realizable half/half law.
   [`cli-shape-observations.json`](cli-shape-observations.json) preserves the
   exact requests and responses. The final `inverse.py:177–180` now validates
   the top-level object, required keys and `leaves`/`masses` array types. Both
   malformed container fixtures are independently confirmed to reject without
   a result file. The final reviewed source hash is
   `e2f7026afd54051a397be761b5b6f3158cf3d4e4d694f439e605e00776d573a8`.
   This does not change a valid input's law or the frozen study.

## Independent reproduction

Run from the repository root:

```bash
python3 research/exploration/reviews/reproduce_inverse.py \
  --output research/exploration/reviews/independent-results.json
python3 -m pytest -q research/experiments/inverse-prefix/test_inverse.py
```

The independently written oracle uses **all XOR-closed cube subsets containing
zero**, not the study's Gaussian basis enumerator. It generates complete trees
by splitting literal string leaves and evaluates each law by matching strings.
It neither calls the study's rank-law routine nor uses its linear-system solver
to determine ground truth. The production solver and input classes are still
the subjects under test, so this is an independent oracle, not an independently
implemented efficient inverse solver.

On Python 3.10.20:

| Check | Result |
| --- | --- |
| All complete trees and all subspaces through width four | **45,805 pairs passed**; independently obtained 677 trees and 67 subspaces at width four |
| Proposed rational laws through width three | **30,304 cases passed**, including all denominator-eight compositions at width three and denominators three/five at smaller widths |
| Realizable cases | Literal witness law and minimum rank agree with the complete oracle's minimum |
| Impossible cases | **30,010** valid obstruction certificates checked: 23,332 leaf-mass, 582 linear-conflict, 736 mixed-split, 5,360 unbalanced-split |
| Constrained approximation identity | **5,050 exhaustive instances**, 37,462 graph objectives, all passed |
| Additional approximation cases | **100 seeded instances** with ranks up to six and up to 24 columns, all passed |
| Corrected malformed CLI inputs | Five subprocess cases rejected; no result file |
| Existing final unit suite, independently rerun | **40 passed in 7.08 seconds** |

Target cases include repeated rational laws arising from different denominator
representations; 30,304 is a case count, not a count of distinct distributions.
The reproduction validates every successful witness and the minimum source
dimension, not just Boolean feasibility. Its 18.75-second elapsed time is a
record of this run, not a benchmark or an algorithmic speed claim. Checks use
explicit exceptions and remain active under Python optimization.

The parent's coverage data after the first CLI fix were independently read with
`python3 -m coverage report --rcfile=research/experiments/inverse-prefix/coverage.ini`:
98% aggregate branch-aware coverage; `approximate.py` 100%, `inverse.py` 98%,
`run_study.py` 98%. Uncovered statements are the wrong-codec type guard, a main
entry point, and the incomplete-tree oracle guard. The four later container
regressions passed in the final 40-test run; the percentage above is not an
unmeasured claim about that later run. Coverage is not a proof;
the additional oracle directly addresses the shared-enumerator weakness in the
original exhaustive tests.

## Mathematical and cost review

The mass precheck correctly requires each positive leaf probability to be a
reciprocal power of two with exponent no greater than its prefix length. Mere
dyadicity would be insufficient. The level test distinguishes a fair split,
a deterministic split and an unbalanced split, then requires a common choice
across active parents. Its homogeneous linear equations preserve the zero word;
the all-mass-on-leaf-1 example correctly yields the certificate `0=1`.

The elimination routine records XOR ancestry correctly, and its ascending-pivot
substitution is consistent with its descending-leading-bit elimination. The
independent checker verifies that each cited conflict equation comes from an
actual deterministic target branch, as well as checking XOR left side zero and
right side one. The other certificate kinds are checked against the original
target rather than accepted from their tags.

Appending a new coordinate basis row makes a fair level globally independent.
Extending each existing basis row by the selected linear functional realizes a
deterministic level. Stopped leaves impose no future equations, and the solver
stops once no positive internal node remains. No support enumeration occurs
inside synthesis; exhaustive enumeration belongs only to the validation oracle.
The computed rank is the minimum number of independent fair source bits, not
expected decoding depth, Shannon entropy, seed-search time, or encoded storage.

The current Python implementation is polynomial for explicit trees and exact
rational inputs, but is not the optimized scalar-bit algorithm described in the
theoretical cost discussion. In particular, `Fraction` normalization and sums,
pairwise codec validation, repeated prefix accumulation and the elimination
routine's ancestry integers all have costs. An ancestry integer may have one
bit per input equation rather than one bit per prefix coordinate. Therefore a
tight `O(S+B+nD^2)` bit bound should remain attached to a separately justified
implementation, not be claimed as a measured or literal bound for this Python
code. The parent's final formulation, `O(nD^2)` field operations with polynomial
bit arithmetic and an explicit implementation distinction, avoids that issue.
Large-comb timings do not establish a speedup against a competing method.

For the approximation reduction, a zero aggregate bias remains in `Counter`'s
keys, so its context is still represented; repeated and zero columns are handled
correctly. With `M` columns, `N` distinct contexts and aggregation power of two
`W`, the returned values satisfy exactly

`TV = (N*W-M)/(2^(k+1)*W) + HammingDistance/(2^k*W)`.

The oracle also verifies nonnegative normalized dyadic target masses and a
linear bound in context-path length on the number of trie leaves. An explicit
leaf-word list can contain quadratically more symbols than the shared trie;
that remains polynomial and must be charged in an encoding-size argument.

## Scope retained and remaining limits

The hardness boundary is for **rank-k graphs with full first-k projection**.
It is not established for arbitrary source ranks, arbitrary dimensions or
changeable decoders. The explicit decoder varies with the reduction instance;
the result should not be described as hardness for one globally fixed constant
tree. The positive affine identity establishes threshold equivalence, not an
approximation-ratio bound. The implementation does not solve nearest codeword
in polynomial time. The external hardness source is assessed in the separate
prefix literature review; this code review does not claim to have reread its
original proof.

All decoded leaves are distinct, including leaves carrying REJECT metadata.
`may_store` restrictions, fixed training labels and native retrieval laws are
outside the inverse solver's promise, as its docstring states. None of these
tests establishes privacy or an observer-history property.

The frozen study uses a valid bounded configuration and ordinary Python
assertions. Arbitrary configuration validation and behavior under `python -O`
are not hardened service interfaces: optimization disables the study's asserts.
Use the recorded command/environment for its scientific evidence. The separate
independent reproduction keeps checks active under optimization, but remains
exponential and intentionally bounded to small examples.
