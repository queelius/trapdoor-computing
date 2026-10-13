# Codec Geometry Study Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Test and construct canonical realizations of finite prefix-decoded subspace laws, preserving the distinction between arbitrary and fixed stored labels.
**Architecture:** A standalone exact finite model in `research/experiments/codec-geometry/`, with immutable codec structures, bit-vector subspaces, rational laws and deterministic witness serialization. Reuse existing GF(2) utilities only if their contracts fit.
**Tech Stack:** Python 3.11, standard-library fractions/dataclasses, pytest, coverage.
**Spec:** `docs/superpowers/specs/2026-10-13-prospectus-studies.md`.

## Global Constraints

- Own only `research/experiments/codec-geometry/` and checkbox status in this plan.
- Work in the designated worktree; do not touch manuscripts, archives or original checkout.
- No universal claim from enumeration; every result names its codec and query-law assumptions.
- Parent handles integration and commits. Other researchers are editing different files; preserve their work.

## Review Focus

Coordinate order; empty/root-leaf and zero-subspace cases; completeness versus reject semantics; preserving stored labels; uniform pushforward versus actual backend queries.

---

### Task 1: exact model and constructive claim

Files: `run.py`, `test_codec_geometry.py`.

- [x] Read the mathematical review in `/tmp/prospectus-canonical-realizability.md` and relevant framework GF(2) interfaces.
- [x] Write and run failing tests for valid/invalid prefix codecs, exact counting laws, subspace generation and a known noncanonical subspace.
- [x] Implement minimal typed structures and the flag-adapted canonicalization algorithm; rerun tests.
- [x] Test every generated subspace through depth four against pointwise decode preservation and uniform image-law equality. Include a fixed-label obstruction and the naive all-hit-leaf closure failure if found.

### Task 2: reproducible exhaustive evidence

Files: `run.py`, `results.json`, `README.md`.

- [x] Add failing tests for result schema, deterministic ordering and independently checked probability/rank identities.
- [x] Enumerate all complete prefix trees through depth four and record aggregate counts, canonical witnesses and bounded fixed-label findings. Keep runtime suitable for a research regression suite.
- [x] Write assumptions, derivation link, exact reproduction command and limitations.
- [x] Run the CLI twice, tests and branch coverage; report exact commands, RED/GREEN evidence and remaining uncovered behavior to the parent for review and commit.
