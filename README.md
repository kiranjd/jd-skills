# jd-skills

These are the exact agent skills I use every day across Claude Code, Codex, Antigravity, and Gemini.

I run a few very different products at the same time, mostly with agents doing the heavy lifting. [Speakmac](https://www.speakmac.app) is my local dictation and meeting app for Mac, Windows 11, and iPhone, pulling ~4,000 weekly update checks and 143k+ monthly Google Search impressions across English, German, and Japanese. [Orial](https://orial.events) is my AI photo booth and portrait kiosk app for iPad operators and retail venues, live on the App Store and cited in 8 of 10 tracked ChatGPT Search buyer queries. I also run [SK Spaces](https://skspaces.com), a residential interiors business with 500+ homes delivered over 18+ years, using these same skills for 3D visual pipelines, SEO, and Reels.

When you bounce between native Mac apps, iPad booths, interiors, SEO, support, and video in the same afternoon, bloated skill folders rot fast. So I pruned everything down to 11 lean, cross-product skills. Every single `SKILL.md` is capped at 60 lines by a validator script, with heavy detail pushed into `references/`. Repo-specific facts stay inside each product repo.

## What is inside

### Cross-product spines (8 auto-loaded)

| Skill | What it does |
| :--- | :--- |
| `media-studio` | Visuals, reference-anchored image gen, video hooks, loudness checks, and an independent 8.0/10 proof-sheet gate before shipping |
| `demand-research` | Free social research across Reddit, YouTube, TikTok, Instagram, X, and LinkedIn plus low-KD keyword opportunity discovery |
| `growth-experiments` | 4-line experiment contract, 60/40 exploit to explore split, post-publish compounding, and a 4-run kill switch |
| `seo-playbook` | Shared Visibility OS loop for watch, triage, regression defense, AI Overview answers, and safe shipping |
| `support-ops` | Evidence-first support triage and short, direct customer replies |
| `founder-voice` | Plain human writing rules and a 3-step pre-send gate to strip AI slop across emails, docs, and posts |
| `voice-memos` | WAL-safe extraction and transcription straight from macOS Apple Voice Memos |
| `catch-up` | Clean thread wrap-up, stray process cleanup, and open-loop check |

### Manual meta skills (3 on-demand)

Marked `disable-model-invocation: true` so they never burn context unless you call them.

| Skill | What it does |
| :--- | :--- |
| `harden-repo` | Audit repeat agent mistakes and prose bloat, then replace enforceable rules with types, lints, scripts, or tests |
| `interrogate` | Spawn independent adversarial reviews where only findings proven by running real code survive |
| `reflect` | Mine a rough session for durable lessons and route them to concrete edits on existing skills |

## Install and sync

```bash
git clone https://github.com/kiranjd/jd-skills.git
cd jd-skills
./scripts/sync-skills.sh
```

`sync-skills.sh` validates every skill against the 60-line cap, checks all relative links, prunes stale symlinks, and links the folder into `~/.claude/skills`, `~/.codex/skills`, `~/.gemini/config/skills`, and `~/.gemini/skills`.

If you edit a skill, rerun `./scripts/sync-skills.sh` and commit. That's the whole workflow.

## Design rules I actually stick to

- Keep `SKILL.md` at or under 60 lines. Put lookup tables, checklists, and examples in `references/`.
- Put shared workflows here and product facts in each repo. One owner per concern.
- Turn repeat agent mistakes into code, types, or lints instead of piling on more markdown.
- Delete skills you don't use. A small set that triggers reliably beats a library of 40 files nobody reads.

MIT licensed. Fork it, gut it, and swap in your own voice and tools :)
