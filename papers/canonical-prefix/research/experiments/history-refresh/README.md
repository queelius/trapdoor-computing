# Histories and refresh experiments

The initial study is a finite channel regression with two epochs, not an
implemented stateful or adaptive rekeying system. It tests why individual token
privacy and independent within-value randomizers do not settle joint histories.

Let `X,K` be independent uniform elements of `GF(4)`, with `a^2+a+1=0`, and let
`R0,R1` be independent fair bits. Observe `C0=(X+K,R0)` and
`C1=(aX+K,R1)`. Each token alone should give posterior guessing `1/4` and zero
information; the pair should give posterior one and two bits because its first
components determine `(1+a)X`. Using independent epoch keys should restore zero
paired information. There are 64 elementary cases for the shared key and 256
for independent keys. The [theory note](../../theory-notes.md) derives the targets.

The observer sees these token projections only. Artifact contents and update
mechanisms are absent; no compiled-artifact or computational-security claim is
made. Exact joint masses, assumptions and numerical information values belong in
`results.json`; runnable code and tests live beside it.

Run from the worktree root:

```bash
framework/.venv/bin/python research/experiments/history-refresh/run.py
framework/.venv/bin/python -m pytest research/experiments/history-refresh -q
```

The [recorded results](results.json) match the analytic targets: each epoch alone
hides the input, the shared-key pair reveals both bits, and independent epoch
keys restore zero information in this declared projection.

## Next experiment after the baseline

Use four latent values, two or three nominal epochs, two representations per
value and horizons zero through four. Compare related/independent key worlds,
deterministic/randomized translations, and latest-token/full-history observers.
Declare epoch labels, paired updates and artifact correspondence explicitly.
Retain the same hidden key and construction randomness across transitions.

Measure decoded errors, posterior guessing, total information and each round's
conditional information increment. Information about a fixed target cannot
decrease for an observer retaining all earlier observations. A refresh benefit
must concern an additional disclosure or specified linkage task.

Add adaptive action selection only after explicit state/observation kernels
exist. Verify any Bellman optimizer against exhaustive policies in a tiny case.
Keep active chosen-input/file-injection capabilities in a separate experiment;
do not silently add them to a passive observer.

## Theory and comparison gates

Finite adaptive QIF and hidden-state program semantics are established. Read
`adaptive-qif2015`, `hidden-markov2015`, `refresh-attacks2023`, `updatable2018`
and `forward-backward2017` in the [catalog](../../sources.json). The first source's
stateless conditional independence must not be assumed for persistent artifacts.

A generic bound based only on the number of ciphertexts in a transcript fails;
the number of possible transcripts is a different quantity. Audit the rekeying
PDF section 6 and dependent closure/orbit claims before using them as theory.
The finite counterexample diagnoses that inference, not every possible theorem
with additional independently stated assumptions.

Candidate contribution: a sound concrete-to-kernel correspondence, or state
compression preserving future observations and correctness for a construction
family. General rekeying, matrix composition and history leakage are prior art.
