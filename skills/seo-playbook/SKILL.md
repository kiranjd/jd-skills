---
name: seo-playbook
description: Shared multi-product SEO & Visibility OS playbook (watch -> triage -> safe ship -> checkpoint, regression defense, AI Overview / ChatGPT fan-out discipline, change rules, and off-site outreach guardrails). Pair with each repo's thin seo-ops skill for product goals, scripts, and authority.
---

# SEO Playbook (Shared Multi-Product Visibility OS)

Universal SEO & Visibility operating spine across multiple web products. Each repo's `seo-ops` skill supplies product-specific north stars, scripts, budgets, and authority boundaries; this skill owns the shared rules and alert triage. Read [references/alerts-and-rules.md](references/alerts-and-rules.md) for the full alert response matrix and change/outreach rules.

## 1. Core Operating Loop

`watch (live ground truth) -> score due checkpoints -> triage alerts -> ship bounded high-ROI changes via repo ship script -> record 14d/28d checkpoints -> post-deploy readback (live HTTP 200, sitemap, IndexNow)`.

- **Revenue/leads first, not vanity clicks:** Judge pages by qualified buyer conversions (downloads, paid sales, B2B leads, qualified enquiries) attributed to the landing path — never tool noise or unattributed impressions.
- **Defend winners before chasing new pages:** Protect ranking/converting URLs (refresh dated competitor/product facts; never break URL or search intent). Prune/301 deadweight zero-click URLs to concentrate crawl equity.
- **Off-site authority compounds on-page work:** On-page edits alone hit a low-DR ceiling. Pair technical/content work with live-vetted directories, creator seeding, and helpful community answers.

## 2. Universal Change Discipline

- **One intent per URL:** Never change what a ranking URL is about; new intent gets a new URL, sub-variants (including repeated ChatGPT `fan_out_queries`) become sections on the existing page.
- **Cooldowns:** Keep top query head terms in titles/meta (`seo_change_guard.py`); max 1 SEO-field edit per page per 21 days (reverts exempt); no second full body rewrite within 90 days.
- **Verified & citable:** Verify competitor prices/specs live on edit day and date them in copy. Open commercial/comparison pages with a concise, self-contained labelled direct answer (fact + date + verdict).
- **Zero AI slop:** Pass the repo's blocking copy lint (`seo_change_guard.py --lint`) and follow `founder-voice` — rewrite flagged clichés into concrete facts.

## 3. Pre-Ship, Ship & Off-Site Gates

- **Before shipping:** Log `changes.jsonl`, add `14d` + `28d` rows in `checkpoints.jsonl`, update `url_inventory.csv`, and run the repo's build/data/slop guards.
- **Safe shipping:** Always ship via the repo's `seo_ship.py` with exact file paths (never hand-roll git steps or touch other sessions' dirty work). Resubmit sitemaps and verify IndexNow on URL adds/retires.
- **Off-site & outreach:** Read every target page, YouTube transcript/comments, or Reddit thread live first (`demand-research`). Never draft generic drive-by self-promo. Show the operator the exact verbatim text (email, comment, PR, listing) and get explicit approval before sending or posting.
- **Escalation rule:** Any alert persisting 3+ runs without a fix, any persistent data gap across 2 runs, or any guard `BLOCK` you believe is wrong becomes a `FLAG` to JD.
