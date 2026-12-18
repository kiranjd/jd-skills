# jd-skills

9 lean agent skills for Claude Code, Codex, Antigravity, and Gemini.

Every `SKILL.md` is capped at 60 lines by a validator script, with heavy detail tucked into `references/`. Your agents get repeatable workflows for SEO, media, support, research, and writing without burning context on bloated markdown.

Used every day to run three very different businesses:

- [Speakmac](https://www.speakmac.app): local dictation and meeting app for Mac, Windows, and iPhone (~4,000 weekly update checks, 143k+ monthly Search impressions across EN, DE, and JP).
- [Orial](https://orial.events): AI photo booth and kiosk app for iPad operators (live on the App Store, cited in 8/10 tracked ChatGPT Search buyer queries).
- [SK Spaces](https://skspaces.com): residential interiors with 500+ homes delivered over 18+ years (3D visual pipelines, SEO, and Reels).

## Skills

| Skill | What it does |
| :--- | :--- |
| `media-studio` | Visuals, reference-anchored image gen, video hooks, loudness checks, and an independent 8.0/10 proof-sheet gate |
| `demand-research` | Free social research across Reddit, YouTube, TikTok, Instagram, X, and LinkedIn plus low-KD keyword discovery |
| `decision-brief` | Fast, live-verified trade-off calls with two-way vs one-way door checks, visual comparison matrices, and one clear pick |
| `growth-experiments` | 4-line experiment contract, 60/40 exploit to explore split, post-publish compounding, and a 4-run kill switch |
| `seo-playbook` | Shared Visibility OS loop for watch, triage, regression defense, AI Overview answers, and safe shipping |
| `support-ops` | Evidence-first support triage and short, direct customer replies |
| `founder-voice` | Plain human writing rules and a 3-step pre-send gate to strip AI slop across emails, docs, and posts |
| `voice-memos` | WAL-safe extraction and transcription straight from macOS Apple Voice Memos |
| `catch-up` | Clean thread wrap-up, stray process cleanup, and open-loop check |

## Install

```bash
git clone https://github.com/kiranjd/jd-skills.git
cd jd-skills
./scripts/sync-skills.sh
```

`sync-skills.sh` validates the 60-line cap, checks relative links, prunes stale symlinks, and links the folder into `~/.claude/skills`, `~/.codex/skills`, `~/.gemini/config/skills`, and `~/.gemini/skills`. Edit a skill, rerun the script, and commit.

## Rules behind it

- Keep `SKILL.md` at or under 60 lines. Move tables, checklists, and examples into `references/`.
- Keep shared workflows here and product facts inside each repo.
- Turn repeat agent mistakes into code, types, or lints instead of adding more prose.
- Delete skills you don't use.

MIT licensed. Fork it, gut it, and swap in your own voice and tools :)
