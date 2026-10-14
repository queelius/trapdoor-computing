# Internal scientific and package review: canonical prefix note

Date: 2026-10-14. Scope: the local short-paper draft in
`research/papers/canonical-prefix/`, its copied reproduction bundle, the
canonical-realizability derivation, and the bounded prior-art assessment.
This is an internal assistant review, not external peer review or author approval.
No new experiment, literature search, publication, contact, or spending was
performed. Only this review file was written.

## Verdict

**No blocking mathematical or claim-scope defect found. GO for a local theorem
note for human author review.** The result is defensible within the explicit
uniform-subspace, complete binary tree, distinct-leaf, freely replaceable
generator-label model. Historical priority and whether this elementary normal
form is substantial enough for a particular journal remain unresolved. This
verdict does not mean the paper is peer reviewed, accepted, or ready to submit
without the author's verification and a completed release package.

## Actionable findings

1. **Minor — make the failed greedy rule self-contained.**
   `paper.tex:231–236` refers to “the artifact's stated tie order,” while the
   paper alone does not define it. The actual rule in
   `reproduction/run.py:412–423` sorts supported leaves by descending length,
   then ascending canonical integer with the first prefix coordinate at bit
   zero, and retains independent canonical words until reaching the target
   rank. State that tie order in the manuscript (or explicitly give the
   relevant three-bit ordering). The supplied words and displayed laws are
   correct; this is a reproducibility clarification, not a counterexample
   failure.

2. **Minor — connect the native timings to their separate evidence.**
   `paper.tex:270–282` reports precise measurements from another study, whereas
   the copied `reproduction/` directory contains the prefix study only.
   The planned README/claim map should identify the retained fixed-geometry
   dossier and original result files, make clear that the minimal copied
   bundle does not regenerate the native measurements, and preserve their
   overhead conventions. Alternatively the short note can omit the numeric
   native paragraph and keep its already adequate model distinction at
   `paper.tex:260–268`. This is an evidence-navigation issue for the local
   package, not a reason for another experiment.

3. **Minor — bibliography correction already assigned.**
   The inspected `references.bib` Ribbon entry has `7:1--7:42`. The parent
   reviewer reports that the verified article length is 45 pages and is
   correcting it. Bibliographic metadata verification is owned by that
   reviewer; this review does not duplicate or independently certify it.

No major or critical issue was identified. The missing README/build/claim-map
material was explicitly in progress during this review and is not reported as
a discovered scientific defect.

## Mathematical checks

- **Leaf masses (`paper.tex:75–83`).** A nonempty cylinder intersection is an
  affine fiber of the restricted prefix projection. Its probability is exactly
  the reciprocal power of two given in the lemma. The claim depends on leaf
  identities, not arbitrary unions of leaves.
- **Canonical map (`paper.tex:85–127`).** Greedy selection from actual points
  in descending decoded length gives a basis of every span in the nested flag.
  For each coordinate read on a point, its expansion uses basis points that
  also retain that coordinate. Linearity therefore preserves its entire
  reached prefix. Equal linear-map fibers justify the uniform image law.
  The warning that an arbitrary flag-adapted basis is insufficient is correct.
  Zero rank and a root-only tree are covered.
- **Sharp minimum (`paper.tex:129–156`).** Projection to the deepest supported
  leaf preserves the decoded law. Its projected rank is exactly the exponent
  of the smallest positive mass, since ranks of initial projections are
  monotone. The denominator lower bound applies to every realizing uniform
  subspace. Extracting a basis from the canonical image attains both the
  dimension and nonzero-generator minima, including the empty-list case.
- **Witness algorithm (`paper.tex:158–203`).** The listed affine-fiber points
  span that fiber and retain its leaf label; bare kernel directions would not.
  There are at most `L+1` candidates per leaf. Linear solving, converting a
  kernel basis into ambient vectors, and incremental independence tests fit
  the stated `O(n L^3)` field-operation bound for positive width and explicit
  valid inputs. Sorting is absorbed because a complete depth-`L` binary tree
  has at most `2^L` leaves. The width-zero case is constant work. The bound is
  an algebraic algorithm bound, not a benchmark or a claim about the Python
  object's pairwise codec-validation overhead. The manuscript correctly does
  not claim polynomial inverse synthesis from a target law.
- **Counterexamples (`paper.tex:205–237`).** The fixed-label example spans all
  four two-bit words before canonicalization and only two afterwards. Its
  depth/row-count minimality argument is valid, and prohibiting the newly
  required `01` leaf is a real obstruction. For the greedy example,
  `1101 XOR 1000 = 0101`; truncating the dependent original point to `0100`
  causes precisely the stated incorrect independence decision. Direct
  enumeration of the eight displayed words gives the reported laws.
- **Observer and distribution (`paper.tex:63–65,239–251`).** Pointwise leaf
  preservation extends to any distribution supported on the witness, but
  uniform image sampling need not represent that distribution. The stated TV
  bound follows by data processing and equality of the uniform decoded laws.
  The text correctly confines repeated-observation claims to independent
  draws and makes no artifact, adaptive, security, or native-query guarantee.

## Prior-work and significance boundary

The manuscript's distinctions at `paper.tex:284–295` agree with the bounded
source assessment in `2026-10-14-paper-prior-art.md` and its section-level
source records. Partition-enumerator identities concern counts and duality;
ordered-array statements concern initial projections; supplied-matroid
representative selection does not alone state this map to another canonical
span. The draft does not infer novelty from those differences. No claim that
an equivalent theorem is absent from the literature is warranted, and none is
made. This review inspected the supplied source assessment, not additional
primary texts, and supplies no independent literature-completeness claim.

The practical use asserted at `paper.tex:254–258` is an exact normal form for
linearly generated randomness. The text appropriately avoids treating freely
changing generator labels as preserving programmed retrieval outputs. The
native study is explicitly negative for speed and insufficient for a uniform
source guarantee. There is no misleading security claim or correction of
Ribbon's published contract. The uncertainty is publication significance and
priority, not an identified gap in the stated theorem.

## Reproduction review and validation performed

Read the point-scan and affine-fiber constructions, exact law/counting paths,
minimum realization, full small-space enumeration, fixed-label/greedy
regressions, rank-64 regression, and the separate proof-checking script.
The algorithm tests cover the consequential boundaries used by the paper:
empty/root trees, zero and dependent generators, missing fibers, independent
leaf identity for rejects, forbidden generators, prefix coordinate ordering,
and incorrect independence after canonicalization. The full-width-four
enumeration compares both constructions with direct counting and all
canonical spans, rather than checking only the theorem formula against itself.

The table entries and total of 45,805 agree with frozen `results.json`. The
separate record supports the stated 512 seeded cases at widths 5–12 and rank
at most eight. The latter script prints Python dictionary records rather than
the archived JSON wrapper; README commands should describe that output format
instead of promising byte-identical JSON from that script.

Independently verified all five copied files against both their recorded
SHA-256 hashes and their actual bytes at baseline commit
`4655d2b9c1c983fdb9181083b0e6112d9b17806f`, using `git show` through a Python
subprocess argument list. All matched:

- `run.py`
- `test_codec_geometry.py`
- `results.json`
- `independent_checks.py`
- `independent-results.json`

I did not rerun the exhaustive tests or measure coverage, because the parent
reviewer is performing that validation for this same package. I make no fresh
test-pass, coverage-percentage, or rendered-PDF-layout claim in this review.
The theorem is supported by its proof; finite checks validate code and examples.

## Completion criteria

For the authorized local package, resolve the small evidence-navigation and
greedy-order clarifications, finish the already planned README/claim map,
record the parent's tests/build/layout checks, and keep the explicit draft
and AI-assistance status. A public archive, venue-specific formatting, and
human author verification are submission-stage work. They are distinct from
external review and acceptance, and do not justify calling this local result
peer reviewed.
