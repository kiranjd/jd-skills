---
name: interrogate
description: Adversarial multi-model review of a diff, branch, or design where only findings proven by running real code survive. Use on /interrogate, "adversarial review", "stress test this diff", or "try to break this".
disable-model-invocation: true
---

# Interrogate

Adversaries try to break a change or design. A finding survives only when a real run proves it. Report findings only; do not apply fixes unless asked.

## 1. Frame

- Scope is what JD names; otherwise the branch diff from its merge base with the base branch through the working tree.
- Restate the intent in 2–4 lines from the prompt, commits, and diff. Ask only if the intent is genuinely ambiguous.

## 2. Fan out

Call `orchestrator_capabilities` once per thread, then spawn 2–3 independent adversaries in parallel via T3 `delegate_task` (`isolation: "worktree"`) using distinct models when available (default panel: `claude-opus-5-5` high, `claude-fable-5-2` high, plus a `gemini-4-neon` or `codex` pass). Include any uncommitted diff cleanly in the brief or patch; never mutate the operator's working tree.

Give every adversary the scope, intent, and this brief:

> Break this change. Prove each finding with a run against the real code: a failing test, a repro script, or command output showing wrong behavior (for a design, run a small probe or prototype). Keep repros in your own worktree. For each finding report: title, exact command, observed output, and required output per intent. Omit anything you did not run — no style nits, naming opinions, or speculative future risks. "No findings" is a valid result.

## 3. Verify

Rerun every reported command yourself against the code under test. Keep a finding only if the command reproduces the failure and the failure breaks the intent. Drop unproven or irrelevant findings and merge duplicates sharing one root cause.

## Output

- **Intent** — your 2–4 line restatement.
- **Verified findings** — for each: title, command, observed vs. required output, root cause, and which adversaries found it (or "No verified findings").
- **Dropped** — per adversary, count of dropped findings and why.
