# Video, Hooks & Deterministic Audio Hygiene

## 1. Opening Hook & Thumbnail Pass

Never default to a passive intro. Research category winners (`demand-research` + `yt-dlp`) and build **2–3 distinct hook variations** before full rendering:
- **Short-form (`0.0–1.60 s`):** Full-bleed peak hero on Frame 0 + dead-center mute-friendly open-loop choice/payoff hook → crisp straight cut (or kinetic drop / snap-wipe) into the body. Every piece in a batch needs a **unique grid cover**.
- **Classy Reel pacing:** Carry attention with golden-rule rhythm, smooth settles, and clean cuts — **zero camera shake or jitter** on premium/editorial brands.
- **YouTube:** Build **3 distinct Thumbnail Test & Compare variants** (`thumb-a/b/c`) paired with data-backed titles.

## 2. Deterministic Video & Audio Hygiene

- **Flicker-free video:** Detect source scene cuts (`ffmpeg select='gt(scene,0.22)'`), clamp clips strictly inside cut-free single-shot windows, crop stray watermarks, and finish with a **single-pass `libx264` encode** (never `-c:v copy` concat across GOPs).
- **Rotating golden audio pool:** Maintain **3–5+ license-verified tracks per mood** across batches and brands — never loop one stock track across consecutive days/posts. Source via `demand-research`, verify commercial/attribution terms with `yt-dlp --dump-json`, align beat/groove drops via RMS energy scan, add required credit, and keep tracks that hold retention.
- **Programmatic loudness check:** Verify via `ffprobe` + `ebur128` (`-14 LUFS` YouTube, `-16 LUFS` Reels/Shorts/TikTok, True Peak `< -1.0 dBFS`).
- **Voice-first editing & Mac VO hygiene:** Turn on macOS **Voice Isolation**, record close-mic (`20–25 cm`, raw speech `-20` to `-14 dBFS`, SNR `>= 30 dB`), sidechain-duck music cleanly underneath, and **cut visuals strictly to match every spoken room/detail**.
