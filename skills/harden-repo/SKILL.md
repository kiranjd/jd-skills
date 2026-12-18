---
name: harden-repo
description: Audit a repo or its agent-facing markdown (AGENTS.md, CLAUDE.md, SKILL.md, docs) for repeated agent mistakes and bloated prose, replace enforceable rules with architecture, types, lints naming the fix, or tests (proved against a real violation), and delete replaced prose. Use on /harden-repo, /correct, or /no-prose.
disable-model-invocation: true
---

# Harden Repo (Encode Mistakes & Cut Prose)

Make repeated agent mistakes impossible and shrink unstructured agent-facing text so every surviving line earns its context cost. Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles.

Scope defaults to the current repository, or the directories/files the operator names.

## 1. Hunt Mistake Classes & Bloated Prose

- **Mistake classes:** Read recent commits, reverts, review comments, and workaround comments. Group repeat failures into classes (a class counts once it has happened twice).
- **Prose audit:** Inventory agent-facing markdown (`AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `references/*.md`, ops docs) with line/byte counts and classify each **claim** as:
  - *Restates code/checks* → delete immediately.
  - *Mechanically enforceable* → convert to code/check, then delete the prose.
  - *Irreducible judgment/policy* → keep tight (safety, taste, authority red lines).

## 2. Fix at the Highest Level That Works

1. **Architecture:** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails; delete dead code and old patterns an agent would copy.
2. **Types & Lints:** Make bad state unrepresentable in types. If bad code still compiles, add a lint, validator script, or CI check whose error names the replacement to use. (If legacy violations exist, fail only on newly added ones.)
3. **Behavior Tests:** Fix or delete any test that would still pass if the code under test returned nothing.
4. **Thin Routers Last:** Keep root `AGENTS.md` minimal; keep personal `SKILL.md` routers `<= 60` lines (detail in `references/`, repeatable logic in `scripts/`); link sibling skills instead of restating them; mark manual/meta skills `disable-model-invocation: true`.

## 3. Prove & Clean Up

- Prove every new check fails on a real past mistake or violation before deleting the replaced prose. Run the same command locally and in CI.
- Maintain a compact rule → enforcer table in the repo's agent doc when helpful; drop any rule once its mistake can't happen. Exceptions need an inline reason, expiry date, and human approval.
- After editing personal skills under `skills/`, run `scripts/sync-skills.sh`. Never commit or push without authority.

**Reply:** mistake classes/claims found, checks added (with failure proof), before/after line & byte counts, and surviving judgment calls.
