# Low-KD Playbook, Pricing & Pitfalls

Companion reference to `../SKILL.md`. Read before running Monid queries, B2B research, or finalist SERP checks.

## Product & SERP checks (beyond Postma's thread)

- **Intent fits a product.** The searcher wants a tool, gallery, generator, template, or service you can give them immediately, not news or a definition.
- **Free-first is possible.** Deliver the thing free on the page; gate advanced tools behind a one-time payment.
- **Subpage surface exists.** Child keywords become many real subpages (styles, categories, use cases, locations), not one page.
- **SERP is beatable.** Top 10 includes forums, thin pages, or low-DR sites, not only big brands. Check only for finalists (costs extra).

## B2B mode (buyers, not consumers)

When the customer is a business (kiosks, hardware, agencies, enterprise tools), one lead can be worth $1k–$50k:

- **Volume floor:** ≥ 50/mo in target country (not 500) with commercial intent. Keep KD < 20.
- **CPC is the value signal:** CPC ≥ $3 suggests paying buyers; ≥ $10 is strong. Rank by child volume × CPC, not raw volume.
- **Keep commercial intent words:** rental, hire, for sale, price, cost, software, vendor, company, near me, for events/stores/malls, ideas (for planners). **Reject consumer intent:** free, app, online, filter, selfie, "for instagram".
- **Children become:** city pages (`rental <city>`), use-case pages (weddings, trade shows, retail), comparison pages (`vs`, `alternatives`), and pricing/cost guides. The free on-page asset is a calculator, sample gallery, or demo.
- **Conversion model:** monthly visits × 1–3% lead rate × close rate × deal size.

## Data sources (cheapest acceptable first)

Check `monid balance` first and state the estimate before spending. Always `monid inspect` before running; save raw output with `-o` under the owning project's research folder or `/tmp/agent-workspace/<date>-<slug>/`.

1. **OpenSEO MCP** (`research_keywords`, ~54 credits/seed) — use only if `whoami` shows enough credits.
2. **Monid → DataForSEO Labs** `/labs/keyword-suggestions`, `/labs/related-keywords` — **$0.012 flat + $0.00012/row** (~$0.04/seed at 200 rows). Cheapest broad discovery sweep; DataForSEO KD is directional only.
3. **Confirm KD on Ahrefs' scale cheaply** (confirm known finalists only, never discover):
   - Monid Ahrefs `/keywords-explorer/overview`: **$0.027/keyword** (8 finalists ≈ $0.22). Avoid `matching-terms`/`related-terms` ($0.014/returned row, ~10× pricier).
   - Free alternative: Ahrefs free Keyword Difficulty checker web page (one keyword at a time).
4. **Finalist SERP check:** Monid DataForSEO `/serp/google-organic` ($0.002/call) or mrscraper `/serp/google` ($0.001/call). Skip Ahrefs `serp-overview` ($0.13/keyword) unless DR per result is needed.

### Cost estimate template

```
seeds × (flat + rows × per-row) [+ finalists × SERP]
e.g. DataForSEO sweep: 10 seeds × 2 endpoints × ($0.012 + 200 × $0.00012) ≈ $0.72
     Ahrefs confirm:   8 finalists × $0.027 (overview)               ≈ $0.22
     SERP finalists:   5 × $0.002                                    ≈ $0.01
```

## Pitfalls

- Volumes are per country — don't triple a volume that is already worldwide.
- Reject high-volume, low-KD navigational (brand) or purely informational terms; Google AI Overviews absorb informational clicks, so favour tool/generator/template intent.
- Don't sum volumes of close variants returned with grouped synonyms.
- Monid saves large results as `{"data":{"download_link":...}}` — curl the signed link (~1h expiry) before parsing.
- DataForSEO returns close variants with identical volume/CPC; cluster by `(volume, CPC, trend)` before counting children or counts inflate ~3×.
- DataForSEO KD diverges from Ahrefs both ways ("magic mirror photo booth" was DFS 5 vs Ahrefs 35; "photo booth software" was DFS 64 vs Ahrefs 0). Never finalize or drop a strong candidate without Ahrefs confirmation.
- DataForSEO `/serp/google-organic` often reports `google.com` as domain for redirects — read titles; use Ahrefs `serp-overview` if you need DR.
- Ahrefs `serp-overview` can silently omit positions; count rows and cross-check with DataForSEO Labs `ranked-keywords` on likely leaders before calling a SERP weak.
- Check the **domain** too: Ahrefs `site-explorer/domain-rating` ($0.0013/domain). Low-UR pages on DR 60 domains still win.
- For multi-country splits: DataForSEO `/keywords/clickstream-global-search-volume` ($0.18/call, up to 1,000 keywords), then confirm winners on Ahrefs.
- Keyword Planner (DataForSEO `google-ads-search-volume`, $0.09/1,000 kws) reads 2–3× higher than Ahrefs with a 12-month series — use as upper bound and trend.
- Competitor `domain-rank-overview` ($0.012 each) reveals if leaders' traffic is mostly branded (meaning non-brand search is a small channel).
- Before claiming a differentiator, check competitor help docs (e.g., Simple Booth shipped touchless palm gesture in 2020).
- Worked example (US, B2B kiosk, $0.71): `/tmp/agent-workspace/2026-10-30-kiosk-b2b-low-kd/REPORT.md`.
