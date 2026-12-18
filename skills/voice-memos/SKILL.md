---
name: voice-memos
description: List, wait for, pull, and transcribe recordings directly from macOS Apple Voice Memos (`CloudRecordings.db` + `.m4a` files) for voiceovers, YouTube tutorials, and audio workflows. Use whenever the user says they recorded audio in Voice Memos or asks to pull/grab/import a Voice Memo.
---

# Apple Voice Memos Skill

Pulls recordings directly from macOS Apple Voice Memos without manual drag-and-drop or exporting.

## Storage & Mechanics (macOS)

- **Recordings folder:** `~/Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings/`
- **SQLite database:** `CloudRecordings.db` (WAL mode — always read via a temporary snapshot copy of `.db`, `-wal`, and `-shm` so we see freshly saved recordings immediately without locking Voice Memos).
- **Table:** `ZCLOUDRECORDING`
  - `Z_PK`: stable integer ID
  - `ZCUSTOMLABEL` / `ZCUSTOMLABELFORSORTING`: user-renamed title (falls back to location label like `"3rd Cross Road 3"`)
  - `ZPATH`: relative `.m4a` filename (e.g. `20261124 160030.m4a`). `NULL` while a memo is still recording!
  - `ZDURATION`: duration in seconds (`0.0` while still recording)
  - `ZDATE`: Core Data timestamp (seconds since `2001-01-01 00:00:00 UTC`; add `978307200` for Unix epoch)
  - `ZEVICTIONDATE`: non-`NULL` when deleted/trashed or evicted to iCloud

## CLI (`scripts/voice_memos.py`)

```bash
SCRIPT="skills/voice-memos/scripts/voice_memos.py"

# 1. List recent ready recordings (skips trashed/evicted and flags active in-progress memos)
python3 "$SCRIPT" list --limit 10

# 2. Pull the latest completed recording to a destination path (copies cleanly, never moves/mutates Voice Memos)
python3 "$SCRIPT" pull --latest --to /path/to/raw/voiceover.m4a

# 3. Pull by ID or title substring
python3 "$SCRIPT" pull --id 4 --to /path/to/raw/voiceover.m4a
python3 "$SCRIPT" pull --match "ChatGPT" --to /path/to/raw/voiceover.m4a

# 4. Wait if JD is still recording right now (polls cleanly until the new .m4a flushes & stabilizes)
python3 "$SCRIPT" pull --latest --wait --to /path/to/raw/voiceover.m4a

# 5. Transcribe with word-level timestamps using local Whisper
python3 "$SCRIPT" transcribe /path/to/raw/voiceover.m4a --out /path/to/work/transcript.json
```

## Safety & Best Practices

1. **Read-only on Voice Memos:** Never modify, rename, or delete files inside `group.com.apple.VoiceMemos.shared/Recordings/`. Always copy (`shutil.copy2`) out to the target project folder.
2. **Wait for flush stability:** Right after hitting Stop in Voice Memos, macOS writes the `.m4a` and updates `CloudRecordings.db-wal` over ~1–2 seconds. `pull` automatically verifies the file exists, has non-zero size, and is stable across 2 consecutive checks before copying.
3. **One-take mistake-proof voiceover workflow (Speakmac YouTube pipeline):**
   - Open the interactive teleprompter for a video (`python3 marketing/video/tools/teleprompter.py <spec.json> --open`) side-by-side with Apple Voice Memos.
   - JD hits Record **once** in Voice Memos and reads through the numbered cards (`Space` advances). If he stumbles on a line, he pauses 1 second and re-says the line—never stopping the recording.
   - Pull the memo with `voice_memos.py pull --latest --to <video>/raw/voiceover.m4a`.
   - Use local Whisper (`$HOME/.local/bin/whisper`) + `sox tempo -s 1.08` + room-tone/click-free cuts (`swap_voice.py` or custom word-level cut list) to pick the cleanest take of each line, remove dead air and mouth clicks, and re-render the final master.
4. **Verify before overwriting:** When pulling into a video folder that already has `raw/voiceover.m4a`, confirm by date/duration/title (or Whisper first sentence) that the pulled memo matches the intended video.
