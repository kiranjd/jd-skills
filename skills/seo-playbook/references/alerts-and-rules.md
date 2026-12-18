# Shared SEO Alert Matrix & Outreach Rules

## Standard Alert Triage

| Alert | Standard Response |
| :--- | :--- |
| `source_blocked`, `source_stale` | Retry once; fix auth/env per `docs/seo/sources.md`. Skip decisions needing that source; FLAG if it persists across 2 runs. |
| `page_not_200`, `noindex`, `sitemap_unavailable` | Fix and ship immediately (respect intentional noindex pages documented in repo `seo-ops`). |
| `robots_txt_html`, `ai_search_bot_blocked` | Fix `/robots.txt` so `OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, and `PerplexityBot` can crawl `/`. |
| `llms_txt_missing`, `llms_txt_broken_link`, `llms_txt_stale` | Fix broken links or refresh `llms.txt` (`Last updated` > 45d) and ship; every link must be in sitemap. |
| `canonical_mismatch`, `google_canonical_differs`, `http_urls_in_gsc`, `http_not_redirected` | Verify live HTTPS/apex 301, canonical tag, and internal links; fix cause and resubmit sitemap. |
| `not_indexed`, `new_page_no_impressions` | Confirm 200, indexable, in sitemap, internally linked. Do not spam re-indexing; improve differentiation, prune deadweight, and add off-site mentions. |
| `page_regression` with `suspect_changes` | Diff suspect commit; if it changed title/meta/intent of a ranking page, revert those fields (exempt from cooldown) and checkpoint 14d + 28d. |
| `page_regression` without own change | Check `context.google_update` first (never panic-rewrite during rollout). Then check live page, query-level GSC, live competitor changes, and latest SERP. |
| `lost_ai_citation` | Focus on commercial watchlist queries (ignore 1-week noise on 0-volume phrases). On 2 consecutive losses: check live competitor facts and ship a dated citable passage, or log cited third-party URLs in `offsite-targets.md`. |
| `title_churn` | Freeze the page's title for 28 days. |
| `slow_decline` (30d trend check) | With `suspect_changes`: restore. Without: `ranking_decay` → refresh dated facts/info gain or consolidate cannibalizing URLs; `zero_click` → make answer citable & judge on conversions; `demand_or_serp` → verify live SERP before editing. |
| `gsc_email_warning` | Read the warning, fix schema/indexing if within authority (and add a build guard), or FLAG if it needs the operator. |
| `unapproved_outreach` | Draft > 3d old without execution log → re-surface in `FLAG` so JD can approve, send, or drop. |

## 30-Day Trend Check & Tuesday Rhythm

- **30-day trend check:** Runs automatically when no `watch_history.jsonl` row with `trend_check: true` is under 30 days old; triage every `slow_decline` and note in run log.
- **Tuesday cadence:** Weekly SERP snapshot (respect repo Monid cap; FLAG if balance < $2) → bi-weekly `ai-answers` → 1st-Tuesday `link-targets` → free `targets --out docs/seo/tracker/offsite-targets.md` → rerun `seo_watch.py` → review trends and ship highest-ROI open experiment.
- **Friday off-site prep:** Pick 3–5 uncontacted targets (AI-cited roundups/listicles, software directories, `>=2`-rival link gaps, operator YouTube/Reddit threads). Vet live via `$0` `demand-research` first, lint drafts with `seo_change_guard.py --lint`, and FLAG verbatim copy to JD.

## Outreach, PR & Community Guardrails

- **Live-read before pitching:** Skip direct competitors' blogs/repos and lists where the product doesn't fit; verify web contact forms submit live; match recent merged PR/list formatting verbatim.
- **YouTube & Reddit:** Inspect actual transcripts, comments, and thread rules first. Never post generic drive-by self-promo; only reply to real unanswered questions with genuine utility first, and skip archived threads or vendor-banned subs.
- **Voice & approval:** Inherit tone and anti-slop rules from `founder-voice`; keep PR/directory text plain (zero meta-commentary). Always show the operator the exact text the recipient will see and wait for explicit approval before sending, posting, minting offers, or opening PRs.
- **Notifications:** Send a push notification only when there is a `FLAG` or critical alert.
