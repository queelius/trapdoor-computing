# Construction-aware Allocation Implementation Plan

> **For agentic workers:** Use `superpowers:subagent-driven-development` or
> `superpowers:executing-plans`; record tests and research decisions as work proceeds.

**Goal:** Establish a reviewed finite construction/risk tradeoff or a bounded
negative/reduction result for the activated allocation goal.

**Architecture:** One standalone native seed-search study with a Python exact
analysis harness. Existing evaluator/hash headers stay unchanged. Independent
mathematical checks and a native reproduction validate consequential results.

**Tech Stack:** C++23, CMake, Python 3.11 standard library, pytest and coverage.

**Spec:** [Frozen specification](construction-aware-allocation-spec.md).

## Global Constraints

- Writes only in this worktree's `research/`; preserve original/AGENTS/archives.
- Exactly the three width-eight binary scenarios, 256-seed bank, 4,096 queries,
  64 pairs and 128-trial cap declared in the specification.
- Exact rational decisions; actual joint laws; explicit failure/conditioning.
- Existing sources copied unchanged with hashes; no shared framework API change.
- No publishing, pushing, contact or spending; local commits are authorized.

## Review Focus

- Failure and stopping: no failed build disappears from work statistics.
- Input semantics: the same query key is used for both tuple entries.
- Matched constraints: disclose baseline infeasibility and projection.
- Oracle costs: all native bank/query preprocessing is charged separately.
- Provenance and observer: a new adapter and restricted tuple observer must not
  become an unchanged-native-builder or confidentiality claim in the conclusion.

## Task 1: sources and theory

Files: `reviews/2026-10-14-allocation-prior-art.md`, source additions;
`derivations/construction-aware-allocation.md`, independent theory checker.

- [ ] Compare primary homophonic/QIF/allocation/seed-search research.
- [ ] Prove the exact successful-seed and tuple formulas, including failure.
- [ ] Test the binary candidate method against independent exhaustive grids.

## Task 2: native construction and finite oracle

Files: new `experiments/construction-aware-allocation/` package, frozen config,
native bridge, pinned evaluator, tests, raw results and reproduction README.
Owner: experiment worker. Public entry point: `run.py --output <directory>`;
native executable location and rebuilding instructions recorded in README.

- [ ] Write tests for member correctness, cap failure, range/reject boundaries,
  native hash agreement, stopping counts, joint-law Bayes inference, optimizer
  agreement and deterministic result generation; observe missing behavior fail.
- [ ] Implement the specified native evaluator adapter and rejection builder.
- [ ] Implement all-allocation exact bank oracle and charged baselines.
- [ ] Run the frozen scenarios and controls; preserve raw results and failures.
- [ ] Run focused tests and coverage; report uncovered branches and limitations.
- [ ] Commit this isolated deliverable after verification and prepare review.

## Task 3: independent audit and program update

Files: new code/math reviews, validation JSON/Markdown, allocation dossier;
updated `program.json`, source catalog, prospectus, ledger and progress.
Owner: root; independent reviewer owns its own review/checker only.

- [ ] Review the task diff, probability model, native snapshots and source matches.
- [ ] Independently reproduce consequential native channels and oracle decisions.
- [ ] Resolve consequential findings with tested changes and scoped re-review.
- [ ] Run the integrated suite and inspect combined coverage once code is stable.
- [ ] Verify corpus and original checkout preservation; update evidence records.
- [ ] Save local commits, deliver the bounded outcome and next goal, then complete
  the goal only when these artifacts are reviewable.
