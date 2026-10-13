# Observer-Aware Acceptance Study Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Determine how Bayes-optimal membership inference changes finite acceptance-region allocation, and preserve explicit distribution-recovery nonidentifiability witnesses.
**Architecture:** Standalone exact channel/optimizer study in `research/experiments/observer-design/`; a closed-form metric is checked against a separately constructed observation likelihood table. Exact positive integer allocations and rational build constraints drive optimization.
**Tech Stack:** Python 3.11, fractions/dataclasses, pytest, coverage; existing finite framework where useful.
**Spec:** `docs/superpowers/specs/2026-10-13-prospectus-studies.md`.

## Global Constraints

- Own only `research/experiments/observer-design/` and checkbox status in this plan.
- Preserve original checkout, archives, manuscripts and other workers' changes.
- Treat public-codec membership and private-decoder identifiability as distinct experiments.
- Parent handles integration and commits. Do not claim a novel optimization theorem from a finite grid.

## Review Focus

Likelihood/prior weighting; reject and zero-mass behavior; independence across nonmember instances; stored frequencies versus query frequencies; exact feasibility and positive support.

---

### Task 1: membership channel and witnesses

Files: `run.py`, `test_observer_design.py`.

- [x] Read `/tmp/prospectus-distribution-review.md` and independent witness script.
- [x] Add failing tests for channel normalization, the rule-versus-Bayes counterexample, asymmetric membership priors, reject outcomes and invalid parameters; record RED.
- [x] Implement typed channel parameters, full joint observation likelihoods, exact rule/Bayes accuracy and separate decoder-identifiability witnesses; obtain GREEN.
- [x] Exhaustively compare formula to likelihood-based inference for small rational parameter grids. Test identical public observations alongside differing latent distributions.

### Task 2: constrained allocation experiment

Files: `run.py`, `test_observer_design.py`, `results.json`, `README.md`.

- [x] Add failing tests for positive integer compositions, exact build-success constraints, known binary optimum and deterministic Pareto results.
- [x] Implement exhaustive modest binary/ternary allocation grids, unconstrained and constrained baselines, and Pareto summaries. Report search space size and ties; distinguish surrogate build work from a measured implementation.
- [x] Generate deterministic results documenting all assumptions and independent-oracle checks; write reproduction instructions and limitations.
- [x] Run the CLI twice, pytest and branch coverage. Send commands/results and uncovered behavior to the parent for independent review and commit.
