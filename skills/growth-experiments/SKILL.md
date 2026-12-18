---
name: growth-experiments
description: Run verifiable, self-pruning growth and content experiments across projects — enforce a 4-line experiment contract, 60/40 exploit-explore allocation, post-publish compounding (embeds, VideoObject, pinned comments, IndexNow), and anti-rot kill switches.
---

# Growth Experiments (Verifiable Content & Growth Loop)

Applies across all of your products and new initiatives. Each repo owns its own accounts, data, and tracker files (`docs/<channel>/tracker/`); this skill owns the shared experiment discipline so improvements flow across projects without central ledgers or manual upkeep. Pair with `media-studio` and `demand-research`.

## 1. The 4-Line Experiment Contract

Every recurring campaign, content batch, or SEO/growth change must record four fields in its owning repo's tracker:
1. **Hypothesis & Pattern ID:** What single variable is being tested (`PAT-xxx`, hook style, format, page edit)?
2. **Pre-Ship Verification Gate:** Deterministic check that must pass before publishing (build/tests, loudness/safe-zone lint, `>= 8.0/10 SHIP` proof-sheet review, or `seo_change_guard`).
3. **Timed Live Checkpoint:** Concrete future readback date (`72h` social, `7d` short-form/retention, `14d` indexing, `28d` SEO/conversion) read from live ground truth (platform insights, GSC, GA4, orders/leads).
4. **Actionable Verdict:** Pre-committed decision rule — **`PROMOTE`**, **`ITERATE`**, or **`KILL`**.

## 2. 60/40 Exploit–Explore Rule

- **Promote (`~60%` of slots):** Any pattern hitting **`>= 1.5x` rolling baseline** across **`>= 2` matured items** becomes the core exploit lane.
- **Demote / Kill:** Any pattern scoring **`< 0.7x` baseline** with zero meaningful secondary signal (saves, shares, comments, DMs, leads, or clicks) gets retired immediately.
- **Explore (`~40%` of slots):** Always reserve ~40% of output to test new hooks, formats, angles, or winning patterns borrowed from another project.

## 3. Post-Publish Compounding Checklist

Shipping the asset is only half the loop. Whenever a video, Reel/Short, or flagship article goes live:
- **YouTube / Video:** Post and pin a concise founder comment linking to the matching live landing/blog page; add an End Screen when video duration is **`>= 25s`**; verify `.srt` captions.
- **Owned-site loop:** Embed the live video (`youtube-nocookie.com/embed/<id>`) + **`VideoObject` JSON-LD** on the matching owned page, verify live **HTTP 200**, and submit the updated URL to **IndexNow**.
- **Syndication:** Always verify the owned canonical URL returns **HTTP 200** *before* syndicated copies (Medium, Substack, Shorts) point canonical to it.

## 4. Anti-Rot Guardrails

- **Trackers update as a byproduct of work:** Never rely on hand-maintained central status docs (`work.md`, manual Notion/brain logs). Keep state inside the owning repo's machine-updated `posts.csv` / `patterns.csv` / `checkpoints.jsonl`.
- **4-run kill switch on scheduled loops:** Any new recurring job gets 4 runs to produce actionable decisions or measurable lift; if ignored or flat, pause or delete it.
- **Graduate by Rule of 2:** Only promote a lesson into a `<= 60`-line global skill after it proves itself across 2+ threads or projects — and trim an obsolete line whenever you add a new one.
