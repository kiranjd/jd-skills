---
name: demand-research
description: Cross-project buyer, trend, and search-demand discovery — zero-cost ($0) public social research (Reddit, YouTube, TikTok, Instagram, X, LinkedIn transcripts/comments/B2B shortlists) plus Danny Postma low-KD (< 20) SEO keyword/product opportunity research. Use for upstream market/niche/hook/competitor research across any product.
---

# Demand Research (Social Signals & Low-KD Opportunities)

Upstream discovery across all products (across your products and new ideas). Research & shortlisting only — building pages or operating a live site's search loop belongs in `seo-playbook` / repo `seo-ops`.

## Pick Your Lane

1. **`$0` Social Intelligence** (trends, buyer pain, competitor comments, YouTube/TikTok transcripts, CC-BY audio, B2B shortlists) → read [references/social-research.md](references/social-research.md).
2. **Low-KD Keyword & Product Opportunities** (Danny Postma "0 followers" method: main keyword `KD < 20`, `volume > 500/mo` or `>= 50/mo` B2B, many subpage child keywords, beatable SERP) → read [references/keyword-opportunities.md](references/keyword-opportunities.md) and [references/playbook-and-pitfalls.md](references/playbook-and-pitfalls.md).

## Shared Guardrails

- **Cheapest-first always:** Exhaust `$0` `monid sft` social endpoints and cheap sweeps before touching paid APIs; confirm any paid spend and `monid balance` up front.
- **Directional vs authoritative:** Treat last-month Reddit/social hits as directional angle and buyer-language input (never standalone publishing authority). Verify every final keyword candidate on Ahrefs KD scale (never DataForSEO KD alone) and live SERP.
- **Workspace quota etiquette (`monid sft`):** `50/hr`, `200/day` social (`300/day` total `sft`), `5/day` LinkedIn (`00:00 UTC` reset); `15–35s` p50 latency (async research only, never interactive UX). Stagger non-primary scheduled pulls to **Friday afternoon IST**; fail soft on `429`.
- **Zero automated outreach:** LinkedIn/creator/thread pulls produce approval-gated research shortlists only.

## Output Bar

- Separate **measured** vs **inferred** numbers, name every KD scale/source, and report actual Monid spend (`cost.value`, `$0.00` when free).
- End with one decisive recommendation + short rejection reasons for dropped ideas.
