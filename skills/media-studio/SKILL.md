---
name: media-studio
description: Cross-project visual, reference-image, and video production standard (Reels, Shorts, YouTube, UGC carousels, Nano Banana 3 image gen/edits, compositing, golden audio hygiene, and >= 8.0/10 proof-sheet review gates). Use for any image, carousel, thumbnail, or video creation/editing across products.
---

# Media Studio (Universal Visual & Video Standard)

Applies across all products (across your products). Project-specific brand skills own logos, palettes, handles, and calendars; this skill owns universal craft, reference-image generation, and quality gates.

## Reference Playbooks (Load Only What This Run Needs)

- **Reference-anchored image gen/editing (NB3 layers, quota routing, clutter strips, mask swaps, Pass-1 anti-slop):** read [references/image-gen.md](references/image-gen.md).
- **Video, hooks, flicker-free cuts, golden audio pool & loudness targets:** read [references/video-and-hooks.md](references/video-and-hooks.md).
- **Sibling skills:** `demand-research` (`$0` trend/hook/audio discovery), `founder-voice` (captions/scripts/prose), `voice-memos` (founder VO), `growth-experiments` (60/40 scoring & compounding).

## 1. Visual & Typographic Restraint

- **One primary font style per frame.** Place copy prominently on the visual; never stack eyebrows, secondary subtitle lines, pill boxes, black text strokes, or unreadable micro-labels.
- **Zero decorative blur on focal subjects.** Keep hero UI, product screens, standees, and architecture tack-sharp.
- **Zero em dashes on video/slide copy.** Plain human phrasing only.
- **Safe zones:** Keep critical text and branding clear of IG/TikTok/YT top bars, right icon rails, and bottom caption zones, with cover hooks centered in the 1:1 / 4:5 profile grid safe zone.

## 2. Real Truth + Compositing

- **Official logos & real UI only:** Composite real SVG/trimmed PNG brand marks and perspective-warped pixel-sharp UI screenshots (with mipmapped anti-aliasing); never ship AI-drawn logos or garbled UI text.
- **3D & reference visuals:** Go **3D-first (`Blender -> NB3`)** when geometry/measurements matter; use **NB3 layer decomposition** (transparent foreground/midground/background layers) for zero-After-Effects HTML/CSS/FFmpeg motion Reels, architectural/product breakdowns, and web parallax stages. See [references/image-gen.md](references/image-gen.md) for quota, locking, clutter strip, and mask rules.
- **UGC framing:** Enforce strict first-person POV ("who took this photo?") and bury soft product mentions naturally (e.g., item #3 of 5).

## 3. Mandatory Independent Fresh-Context Gate (`>= 8.0/10 SHIP`)

Never present or schedule unreviewed final renders.
1. Generate a **verification proof sheet** showing covers, every scene/slide, **100% zoomed logo lockups**, and **100% zoomed corners** (watermarks, clipping, overlaps, safe zones).
2. Delegate a fresh-context visual review before showing the operator:
   - **`claude-fable-5-2` (`medium`/`high`):** Layout alignment, brand restraint, copy tone, multi-tile UI precision.
   - **`claude-opus-5-5` (`high`):** Photorealism, AI-tell hunting, perspective accuracy, UGC believability.
3. Fix every defect and re-check until **`>= 8.0/10 SHIP`** with zero must-fix blockers.

## 4. Packaging & Safety

- **Export once, use everywhere:** Render `9:16` Short/Reel + `16:9` YouTube + `.srt` captions + retina PNG charts from one visual system when applicable, then run the compounding loop in `growth-experiments`.
- **Channel discipline:** Distribute where buyers search and gather (Search/AIO, YouTube, IG/TikTok, directories, operator communities); skip noisy echo-chambers.
- **Safety:** Prefer authenticated APIs over brittle browser UI; require explicit operator approval before any live publish/schedule; read back live state after every write.
