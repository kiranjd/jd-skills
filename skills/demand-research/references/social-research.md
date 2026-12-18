# Social Intelligence ($0 Public Research)

Research proven hooks, pull transcripts, mine buyer pain points/objections, and build targeted B2B research shortlists at `$0.00`. Pair with `media-studio` for hook production and `growth-experiments` for tracking what wins.

## 1. Outcome Playbooks & Quality Bars

- **Fresh buyer & SEO trend signal (Reddit):** Use last-month Reddit search and subreddit threads to catch live buyer pain points, emerging questions, competitor complaints, and real-world conditions. Treat as **directional input** for angles (never standalone publishing authority).
- **Hook & script forensics (YouTube & TikTok):** Pull full transcripts and top comments on **already-proven winners** to dissect opening hooks, pacing, and objections. Do **not** use video-only search endpoints without `saves`/`authorFollowers` to hunt TikTok photo-mode carousels (use a save-aware paid endpoint only for photo-mode radar).
- **Competitor & account monitoring (Instagram):** Run **free-first + paid fallback** — query `$0` profile/reels/comments first; for post batches where `reshares` and slide counts aren't required, **circuit-break on the first failure in a batch** to the paid backup so outages stay fast.
- **Targeted B2B shortlists (LinkedIn):** Spend tightly limited daily calls only on high-intent plain-word filters (`title` + `location` + `keywords`, no boolean operators/quotes), strictly as an approval-gated research shortlist (zero automated outreach).

## 2. Current `$0` Backend (`monid sft`, Swappable)

Invoke via `monid run -p sft -e <endpoint> -i '<json>' -w 60 -j` (run `monid inspect -p sft -e <endpoint> -j` if a schema drifts):

| Platform | Endpoints | Limits & Notes |
| :--- | :--- | :--- |
| **Reddit** | `/free/reddit/search`, `/free/reddit/subreddit-posts`, `/free/reddit/post`, `/free/reddit/comments`, `/free/reddit/user` | `search`: `limit` 1–10 (**last month only**). `subreddit-posts`: `hot\|new\|top`, 1–25. `comments`: 1–50. |
| **YouTube** | `/free/youtube/search`, `/free/youtube/video`, `/free/youtube/transcript`, `/free/youtube/comments`, `/free/youtube/channel`, `/free/youtube/channel-videos` | `transcript`: full text + timed segments (`startMs`, `durationMs`). Prefer over `yt-dlp --write-comments`. |
| **TikTok** | `/free/tiktok/search`, `/free/tiktok/profile`, `/free/tiktok/videos`, `/free/tiktok/video`, `/free/tiktok/comments`, `/free/tiktok/transcript` | `search` is videos-only (`limit` 1–20; omits `saves` & `authorFollowers`). Use `transcript` + `comments` on winners. |
| **Instagram** | `/free/instagram/profile`, `/free/instagram/posts`, `/free/instagram/reels`, `/free/instagram/comments` | `profile`, `reels`, `comments` (up to 50) healthy. `posts` (max 12) omits `reshares` & `carouselCount` and can flap. |
| **X** | `/free/x/search`, `/free/x/profile`, `/free/x/replies`, `/free/x/followers` | `search`: `limit` 1–20. `replies`: up to 50. Prefer over brittle cookie scrapers. |
| **LinkedIn** | `/free/linkedin/search` (**5/day cap**) | Plain-word `title`, `company`, `location`, `keywords`, `limit` 1–10 (no email/phone). |
