# Independent fixed-geometry code review

October 13, 2026; worktree baseline `0f02543`. Independent reviewer
`/root/fixed_geometry_code_review`; report saved by the coordinating agent from
the reviewer's final findings. The reviewer did not implement the study.

## Verdict and scope

No unresolved findings at the reviewer's confidence threshold of 80 percent.
Reviewed the new `research/experiments/fixed-geometry/` implementation, with
emphasis on numerical correctness, frozen inputs, certificate/oracle separation,
failure accounting, and matched benchmark costs. This is an internal code review,
not external peer review or a novelty assessment.

Certificates are saved and hashed before nonmember output enumeration. Exact
fractions and upward square-root rounding preserve conservative bounds. Oracle
validation compares the scalar TV prediction error with its certificate; capped
fields are not claimed to bound every intermediate signed-measure norm.

## Findings resolved before the full run

1. **Original-build failure:** a successful deletion rebuild originally reached
   a missing original-state lookup. It now retains its successful build and law
   records while marking the before/after comparison unavailable. Summaries
   separate successful builds, available comparisons and unavailable comparisons.
2. **Frozen inputs and provenance:** the loader now verifies the prior study's
   independently validated result digest, rather than merely checking fixture
   count and shape. Source hashes include the validation record, benchmark helper
   and CMake configuration.
3. **Native timing helper validation:** the new helper initially trusted the
   upstream deserializer's layout metadata. Strict row/word-count and header
   checks now reject invalid layouts cleanly. Regression tests preserve both
   reproduced failure cases. The pinned native source was not changed.
4. **Matched workload accounting:** initial summaries compared B's fixed-mapper
   subset with a larger A/exact workload and treated repeated original-state
   work asymmetrically. The fixed192 table now charges original preparation once,
   uses actually measured comparison keys, and compares identical deletion keys
   across warm methods. Broader A/exact totals remain a separate workload.

Each method receives its own cold coefficient banks, with the same mapper
lifetime and cross-fixture reuse. Hashing, transport, bit-plane construction,
new mask evaluations and model construction are charged. Exact Fourier avoids
unneeded ideal-span construction. Original-state reuse is allowed equally.

## Independent checks and limits

The reviewer independently ran six focused tests and 240 random full-width,
rank-at-most-three certificate cases against literal XOR laws. One hundred
rational square-root cases rounded upward. Coefficient/native equality was
checked on all 65,536 queries for each of four original fixtures: 262,144 queries
in total, including the unchanged framework bridge and query/member disjointness.

Final revisions were inspected without heavy execution during timing preparation.
The author reports 15 passing study tests; the parent separately runs the full
suite and reproduces the complete experiment in the
[validation record](../FIXED-GEOMETRY-VALIDATION.md). The review does not claim to
have independently reproduced full-run timing numbers.

Use the **matched fixed192 table** for cross-method cost conclusions. Bank byte
estimates and peak Python process RSS measure different quantities; native child
and compiler peaks are not measured. Warm trials recompute artifact-specific
answers using coefficient caches, with a cached original reference. They are
not independent new builds or evidence that future, unseen masks are free.
Python/Fraction versus native C++ timings establish implementation-specific costs,
not a general complexity separation.

## Full-result addendum, October 14

The reviewer subsequently audited the saved results, benchmark records and
certificate snapshot. No arithmetic or conclusion errors were found. All 516
successful builds, 256/256 B passes, 0/256 A passes, 128 default concentrated
violations and 23 unchanged control word vectors were independently verified.
Maximum B is `8343/131072`; maximum fixed actual prediction error is `365/16384`.

Every fixed-control B leaf/event bound was recomputed from the sealed
coefficients and J values. The snapshot digest, 48 source hashes, prior result
digest and saved probabilities against counts all matched. An independent
reconstruction verified exact equality of the fixed192 nonzero mask sets:
57,781 keys and 918,559 bit-plane XORs for A, B and exact Fourier. The latter
adds 258 zero-mask entries.

On the matched two mappers, A and B each use an estimated 32,586,564 bytes;
exact Fourier uses 32,636,100. Larger A/exact totals cover four mappers and do
not support a twofold B memory advantage. Peak whole-process RSS is 936,480 KiB.

Recomputed warm totals over identical 256 deletion keys are 14.548643 s for B,
4.767520 s for exact Fourier and 0.861473 s for C++ native lookup/aggregation.
Native process time amortized over two trials is 5.705774 s. Every algorithm's
warm pass has zero new parity-cache misses; original costs are charged upfront.
These are limited observational measurements on a shared host, with background
load and implementation differences. They are not confidence intervals,
asymptotic comparisons or a general performance theorem.
