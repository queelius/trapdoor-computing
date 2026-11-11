# Confidentiality repair Implementation Plan

> **For agentic workers:** Use subagent-driven-development for isolated manuscript work and independent review. The user authorized execution with “proceed”; continue without a new approval round.

**Goal:** Correct the shared claims identified in the publication assessment, carry explicit amendments into dependent drafts, and make the next publication steps durable.

**Architecture:** Keep historical/submitted artifacts unchanged. Repair the canonical definitions, add a self-contained mathematical correction dossier with reproducible finite witnesses, and distinguish corrected arguments from claims still awaiting proof. Manuscript changes must make these limitations visible to a standalone reader.

**Tech Stack:** Markdown, LaTeX/Biber, Python standard library, YAML publication records.

**Spec:** `reports/Trapdoor publication assessment.md` and its three evidence notes.

## Global Constraints

- Preserve AGENTS.md, archives, submitted packages, prior research evidence and unrelated working changes.
- Work in the permanent checkout on its existing research branch; do not relocate the project into a disposable worktree.
- No push, submission, contact, payment, or DOI publication in this correctness pass. A release with unresolved claims is not publication-ready.
- Retain the trusted/untrusted quantitative-information model; do not replace it with ORAM or another security definition.
- Keep probabilistic assumptions, observer information and fixed-versus-random artifacts explicit.
- Use dated amendments for unresolved claims, not silent stronger assumptions.

## Review Focus

- Populated support versus ambient bit space, including singleton support.
- A whole labeled transcript versus one value from a fixed alphabet.
- Fixed secret/artifact versus probability averaged over secret keys.
- Exact finite computation versus a general theorem or novelty claim.
- Draft corrections versus immutable submissions and public versions.

### Task 1: Canonical correction dossier and witnesses

**Files:** `formalism/cipher-map-formalism.md`, `formalism/cross-paper-consistency.md`, root `CLAUDE.md`; new `research_notes/Confidentiality correctness repair/`.

- [ ] State the valid support-relative entropy bound, conditional transcript-support bound, and observation model; withdraw unsupported scalar implications.
- [ ] Record proofs and finite witnesses for support mismatch, uniformity without secrecy, labeled-orbit leakage, correlated-key rekeying and repeated-payload XOR cancellation.
- [ ] Add meaningful standard-library tests; run unit/integration reproduction and inspect coverage.

### Task 2: Monograph correction pass

**Files:** `monograph/book/` source and guidance, `monograph/README.md` if present.

- [ ] Update the affected passages and add a dated standalone correction/release-status note.
- [ ] Preserve labels where useful; mark unresolved consequences explicitly. Correct the false CSF publication statement.
- [ ] Build in a temporary copy, inspect warnings and rendered affected pages, and record remaining release blockers.

### Task 3: Dependent manuscript amendments

**Files:** affected paper source and new per-paper correction notices; no archived or submitted package edits.

- [ ] Fix the core support-normalization statement where justified; place specific visible notices on affected draft claims elsewhere, linking the shared dossier.
- [ ] Record the local codec draft as historical and link the corrected successor. Preserve the successor source/upload with hashes locally where safe.
- [ ] Build changed manuscript sources; independently review mathematical amendments.

### Task 4: Publication records and handoff

**Files:** new monograph lifecycle record in `~/github/pubs`, regenerated views, local progress and release-readiness records.

- [ ] Record the monograph as in preparation, with permanent resume paths, start-date evidence and the bounded no-DOI audit; do not invent a venue event or DOI.
- [ ] Validate records and run the publication tracker's required checks.
- [ ] Save focused local commits; summarize repaired claims, unresolved proofs and the next bounded release goal.
