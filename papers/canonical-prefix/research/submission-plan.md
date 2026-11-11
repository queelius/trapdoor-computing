# Local submission preparation

Baseline: `3dd4ad3`, 2026-10-14. This continues the completed publication goal;
it does not activate another research goal or authorize external submission.

## Scope and decision

Prepare the existing canonical-prefix paper for The Computer Journal, Section A.
Its current guide specifies OUP's Contemporary Large design. IPL remains a
conditional alternative: its journal guide returned HTTP 403 and a browser
CAPTCHA. No access challenge was bypassed. No fourth venue is being added.

Keep the original six-page draft, proofs, code, fixtures and results unchanged.
Use a separate `papers/canonical-prefix/submission/` directory. The current OUP
template is a pinned upstream dependency. No additional experiment is needed.
No research-source, archive, original-checkout or AGENTS.md edits are allowed.

## Tasks and verification

1. Record the selected venue's accessible primary requirements and remaining
   author facts. Expected: dated source URLs, documented template provenance,
   and explicit unknowns for funding, conflicts, submission history and approval.
2. Adapt layout and declarations; draft a local cover letter and a portable
   package. Expected: scientific body unchanged except layout, valid first-cited
   reference order, no fabricated publication metadata or author attestations.
3. Build and inspect every PDF page; extract the package outside its source
   directory, verify hashes, build it, and run the existing unit/integration
   suite there. Inspect existing coverage; new coverage is unnecessary if
   scientific code is byte-identical. Obtain a fresh package review, address
   consequential findings, verify preservation, and save a local commit.

No new feature or algorithm is being implemented; verification targets document
layout, portable execution and preservation rather than adding redundant tests.

## Review focus

Check for mathematical drift, unsupported venue compliance, invented author
facts, misleading AI disclosure, false novelty or acceptance implications,
incorrect citation order, missing dependencies, and nonportable artifact paths.
The native timing excerpt must remain an explicitly historical negative result;
the canonical bundle must not imply that it reproduces native benchmarks.

## Progress

- Selected the already-shortlisted accessible fallback, The Computer Journal.
- Author disclosures requested asynchronously; unanswered items remain pending.
- Created a separate four-page OUP 1.5 copy, LaTeX tables, an unsent cover letter,
  explicit pending declarations and a portable reproduction bundle.
- A first build exposed mismatched table wrappers during the layout conversion;
  corrected the wrappers and checked the unchanged table contents. A long math
  line was moved to display form after visual inspection found a column overrun.
  Numbered footers and a title-page draft banner replace publication metadata.
- The extracted archive built successfully and all 23 existing tests passed
  in 26.44 seconds. No scientific implementation or tests changed. Prior coverage
  applies to byte-identical code and was inspected; no redundant instrumented run.
- Fresh independent source review found no consequential or minor issues. Its
  scope exclusions and coordinator decisions are preserved in
  `reviews/2026-10-14-submission-package-review.md`.
- Final archive, render and preservation evidence is in `submission-validation.json`.
  No publication, contact, push, payment or human author approval is recorded.
- All three local preparation tasks are complete. The final 21-member archive
  passes integrity checks and rebuilds with text identical to the reviewed PDF.
  All 1,344 inventoried source files and the original checkout state are preserved.
  Keep the existing branch and worktree; the user's local-only instruction supplies
  the finishing decision without a merge/push menu.
