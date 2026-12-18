---
name: support-ops
description: Cross-project customer, founder, and user support triage and reply workflow. Use for reading support queues, investigating reported bugs/billing/setup issues, and drafting or sending customer/founder responses across any product (across your products).
---

# Support Ops (Cross-Product Triage & Reply)

Universal support triage and reply standard across all products. Pair with the owning repo's thin support skill for mailbox/sender addresses, license/billing scripts, and product-specific policies, and always pair with `founder-voice` for tone and punctuation.

## 1. Evidence-First Triage

- **Read live state first:** Refresh generated queue snapshots via the repo's sync script before triaging; never hand-edit generated snapshot files.
- **Inspect exact evidence:** Read the actual customer/founder thread, order/license record, and screenshots before diagnosing a bug or billing state.
- **Zero invented facts:** Never invent troubleshooting steps, tests run, unconfirmed fixes, or delivery timelines. Verify every billing/license/account mutation live before claiming it succeeded.
- **Privacy & Git hygiene:** Keep raw mailbox exports, customer files, and PII out of Git.

## 2. Reply Craft & Shape

- **One voice everywhere:** Load `founder-voice` for tone, anti-slop, pronoun rules (`I`/`my` for solo products; `we`/`our` only when a team/partner owns it), and punctuation.
- **Default shape (15–60 words unless multi-question):**
  1. Direct acknowledgement or concrete result in sentence 1.
  2. Root cause (one short clause, if helpful) + fix, workaround, or exact missing dependency needed to unblock.
  3. One concrete next step (if needed).
- **Multi-question replies:** Skip intros and answer with direct bullets.

## 3. Send & Mutation Gate

- **Reply in-thread** from the repo's authorized support sender address (never personal Gmail unless the operator explicitly asks).
- **Explicit send authority:** Always draft and ask the operator before sending any external message, refund, or license/account mutation unless the operator explicitly instructed to send.
- **Report back tightly:** Action taken or draft ready, observed provider/state result, and any open blocker.
