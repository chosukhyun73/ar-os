# Agent Resource OS Implementation Plan

> **For Hermes:** Use subagent-driven-development skill to implement this plan task-by-task.

**Goal:** Publish a small, credible GitHub repository that introduces Agent Resource OS and gives Hermes/OpenClaw users a concrete file protocol to try.

**Architecture:** Start with a runtime-neutral file protocol: `state.json` for the current snapshot and `events.jsonl` for append-only activity. Keep connectors as documentation until real exporters exist.

**Tech Stack:** Markdown documentation, JSON Schema draft 2020-12, Python validation script, GitHub Actions.

---

## Acceptance criteria

- README clearly explains the problem and positioning.
- `schemas/state.schema.json` validates all example `state.json` files.
- `schemas/event.schema.json` validates every line of all example `events.jsonl` files.
- Examples exist for minimal, Hermes, and OpenClaw use cases.
- Repository has MIT license, security notes, and contribution notes.
- Initial commit is ready to push to GitHub.

## Next implementation tasks

### Task 1: Create validation script

**Objective:** Add a Python script that validates all examples.

**Files:**

- Create: `scripts/validate_examples.py`

**Verification:**

Run:

```bash
python3 scripts/validate_examples.py
```

Expected: all examples pass.

### Task 2: Add CI validation

**Objective:** Validate schemas and examples on every push.

**Files:**

- Create: `.github/workflows/validate.yml`

**Verification:**

Run locally first:

```bash
python3 scripts/validate_examples.py
```

Expected: all examples pass.

### Task 3: Push public GitHub repository

**Objective:** Create public GitHub repo and push initial commit.

**Files:**

- Existing repo root

**Verification:**

Run:

```bash
git status
git log --oneline -1
```

Expected: clean working tree after push.
