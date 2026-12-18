---
name: catch-up
description: Trigger this if the user says 'catch up', 'catch me up', 'open loops', 'anything left', or asks whether this thread can be settled.
---

# Catch Up

Get the user back into flow on an old thread with minimal cognitive load, or clear it out if the work is no longer needed.

A "catch up" request authorizes cleaning up task-started resources and settling on Drop. Keep `git push`, rebasing, merging, deploys, and deleting user files gated behind explicit approval.

## 1. Check if the work is still needed

Verify against live state (sibling T3 threads in this project, the current default branch and worktree if code, and any running background or scheduled tasks):

- Was this work already shipped, landed on the default branch, or superseded by a newer thread?
- Does the problem still exist (not fixed, removed, or obsoleted by newer architecture/work)?
- Are there any live open loops (uncommitted edits, running tasks, scheduled check-ins, or pending external actions)?
- Is it still significant enough to deserve the user's attention?

Choose **DROP** only when the evidence is clear. Choose **CONTINUE** when the work is still needed or when dropping is a borderline call.

## 2A. DROP — clean up, settle

1. **Clean up:** Stop task-started processes and resources (dev servers, watchers, tunnels, preview processes, temp databases/branches) strictly by recorded handle (task ID, PID after checking its command line, DB/branch name) — never by port, process name, or pattern. Leave shared data, unhandled items, scheduled automations, and user-owned dirty worktree files untouched and note them.
2. **Settle:** If cleanup succeeded with no stranded work, call `t3_thread_organize` with `settle` as your last tool call when in T3 Code, then post a brief receipt. On any failure or unresolved loose end, report the blocker and leave the thread unsettled.

## 2B. CONTINUE — check fit and ELI5

1. **Check fit (for code threads):**
   - Check base-branch changes since divergence for conceptual conflicts (changed APIs, invariants, or deleted/moved paths) — a clean rebase does not prove the implementation still fits.
   - If the goal still holds but the implementation no longer fits, note the smallest credible rewrite in the ELI5.
   - Run focused read-only checks if helpful; leave dirty edits untouched and do not rebase, commit, or push without approval.
2. **ELI5:** Leave the thread unsettled and summarize in plain English so the user can scan it in 15 seconds (no commit logs or diff play-by-play):
   - **What this is:** one sentence on the problem and why it still matters.
   - **Where it's at:** what's built or done, related/superseding thread link if any, branch/worktree state, and any running or scheduled tasks.
   - **What's left:** 1–3 bullets on actual blockers or remaining work.
   - **Next step:** one concrete action or single decision, recommendation first.
