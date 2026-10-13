# Public artifact and encoding experiments

Question: what changes when an observer sees the encoded function table as well
as an encoded query? This study compares independent input encodings with a joint
encoding and measures an implementation detail separately from table structure.

## Declared experiment

Use uniform two-bit inputs to AND. Compare a shared bit-flip key, independent
bit-flip keys, and all 24 permutations of the joint four-value input. Every case
has an independent uniform output-bit encoding. Compile actual reference-backed
programs and retain the complete public execution trace. Nominal spaces stay
fixed across alternative worlds.

The public context includes the artifact's actual ordered row mapping. Compare
the current construction, which inserts rows in latent order, with a study-local
construction that physically stores rows in canonical encoded-key order.
Canonicalization solely inside an observer would discard real public information
and is not the comparison intended here. The fallback evaluator is fixed; these
finite known label universes do not model computationally hidden hash preimages.

## Predictions and falsifiers

| Construction | Input codec | Worlds / cases | Predicted posterior guessing | Predicted MI |
| --- | --- | --- | --- | --- |
| Original ordered rows | Shared bit key | 4 / 16 | 1 | 2 bits |
| Original ordered rows | Independent bit keys | 8 / 32 | 1 | 2 bits |
| Original ordered rows | Joint permutation | 48 / 192 | 1 | 2 bits |
| Canonical rows | Shared bit key | 4 / 16 | 1 | 2 bits |
| Canonical rows | Independent bit keys | 8 / 32 | 1 | 2 bits |
| Canonical rows | Joint permutation | 48 / 192 | 1/2 | h2(1/4) bits |

All prior guessing probabilities are `1/4`; all correctness errors should be zero.
These targets follow from the [finite-table lemma](../../theory-notes.md).
Unexpected posterior masses, nonzero errors or different artifacts than those
observed falsify the model/implementation correspondence. A canonical table alone
need not identify a latent input; the input query is part of the observed view.

## Reproduction and extensions

Run from the worktree root with the Python 3.11 framework environment:

```bash
framework/.venv/bin/python research/experiments/artifact-observation/run.py
framework/.venv/bin/python -m pytest research/experiments/artifact-observation -q
```

[`results.json`](results.json) records executed outcomes and assumptions. All six
predictions matched: five configurations disclose both input bits; the canonical
joint codec gives posterior `1/2` and `0.8112781244591329` bits. All errors are zero.
Artifact-only controls disclose no input information under the independent input
law; disclosure here uses the artifact together with the query trace.
The study also checks the fiber-size posterior law for every surjective function
on domains up to four elements, with uniform and nonuniform priors. This finite
check is separate from program-backed AND execution and from a general proof.
It checked 159,438 world/input cases and 16,244 posterior distributions, with no
violations.

Next controls: equal-sized fibers; multiple named public operations; constants;
nonuniform key laws; repeated queries under the same codec; and homophonic
representations. The next theoretical target is the appropriate automorphism
action on typed structures and query tuples. Graph anonymization and black-box
algebra are close prior art; see source IDs `structural-reidentification2008` and
`blackbox-algebra2020` in the [catalog](../../sources.json).

Success is a reproducible observation characterization or counterexample.
Information-theoretic finite disclosure is not an efficient attack theorem for
arbitrary cryptographic encodings, and sorting tables is not a general privacy
repair.
