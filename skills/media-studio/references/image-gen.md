# Reference-Anchored Image Generation & Editing

Use whenever generating or editing photorealistic or stylized visuals anchored to reference images (real photos, 3D renders, product screenshots, or brand style sheets).

## 1. Current Backend & Quota Routing (Swappable)

- **Default (`$0` bundled):** Antigravity's built-in `image-generator` subagent (currently backed by **Nano Banana 3** / `gemini-nano-banana-3`), passing reference files via `ImagePaths` and standard aspect ratios (`1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `9:16`, `16:9`).
- **Concurrency & rolling quota:** Run **`<= 4` concurrent** subagents. Current bundled tier hits rolling `QUOTA_EXHAUSTED` after **~25–30 images** (~1–2h reset). Preflight total batch size (`views × passes`) before starting so you never ship mixed half-finished sets.
- **Paid API fallback:** Switch to paid `GEMINI_API_KEY` (`v1beta`, lossless `image/png`, `~$0.034–$0.05`/img) or Fal (`fal-ai/nano-banana/...`, `~$0.039`/img) when a batch exceeds ~25 images or needs raw API outputs not exposed by the bundled subagent (editable layered SVG bundles, raw RGBA transparent PNG cutouts, 8K upscales).

## 2. Nano Banana 3 Native Capabilities

Design workflows around what Nano Banana 3 does natively rather than flat full-frame regeneration:

- **Layer decomposition (editable SVG & RGBA alpha cutouts):** Split a generated or flat image into separate movable **background, midground, foreground object, and text layers** with transparent backgrounds. Unlocks:
  - **3D scroll / parallax web stages:** Export separated depth layers and drive scroll-linked `translate3d` / opacity in lightweight HTML/CSS/JS.
  - **Zero-After-Effects motion Reels & explainers:** Animate separated transparent PNG/SVG layers (slide-in, depth reveal, beat-synced object swap) directly in HTML/Playwright or `ffmpeg`.
  - **Construction / architectural & exploded product breakdowns:** Hold the structural room shell or hardware chassis fixed while peeling or building layers.
- **Object-level multi-turn precision editing:** Select, remove, replace, or refine a single object inside an existing image while preserving the surrounding scene across multi-turn iterations. *(For pixel-exact client finish swaps where zero outside-mask drift is mandatory, still enforce a hard binary mask composite.)*
- **Exact hex color & named font control:** Pass explicit `#RRGGBB` brand palettes and typography direction for crisp infographics, comparison teardowns, thumbnails, and UI callout cards. *(Still composite official brand vector logos and dense micro-UI screens in post for 100% fidelity.)*
- **Multi-reference blending & subject consistency:** Blend multiple reference plates (room + material sample + lighting mood, or creator/product identity across frames) while maintaining consistent lighting, identity, and framing across decks and storyboards.
- **Adaptive scene effects & up to 8K upscaling:** Match ambient lighting, reflections, and shadows automatically when inserting/swapping objects, and upscale approved hero plates up to 8K for retina web heroes, YouTube thumbnails, and lossless 4K crop-pans.

## 3. Reference-Image Workflows

- **Lock geometry first:** Pass exact 3D renders or locked-camera photos as reference plates and forbid moving walls, openings, proportions, or camera framing. Inspect every output via `read_file` and check for invented seams/edges before approving.
- **Clutter strip before restyling:** On occupied or cluttered real photos, run an **Amodal Clutter Strip** pass first (removing people, bags, wires, and loose objects while locking structural anchors 1:1) before restyling, flooring swaps, or 3D shell fitting.
- **Hard binary mask for zero-drift finish swaps:** Raw AI material edits can still drift outside pixels. For single-surface client revisions (cabinets, walls, product variants), composite the edit through a hard binary mask so outside-mask drift stays `0.00/255`.
- **Zero-shot segmentation (`98%+` IoU):** When you need a custom mask beyond native layer decomposition, prompt for a flat solid `#FF0000` target mask on pure `#000000` background with zero borders, gradients, or labels.
- **Depth/measurement boundary:** Relative scene geometry is reliable (`~99.6%`), but raw indoor metric depth stretches (`~0.5 m` MAE) — never quote, build BOQs, or cut CNC from AI depth without physical/laser anchors.

## 4. Pass-1 Anti-Slop & Continuity

- **Kill glossy AI-catalog look on Pass 1:** Anchor real tactile imperfections — creased textiles, matte honed stone, used mugs/books, realistic window light falloff, and lived-in details.
- **Physical continuity across multi-slide decks:** Carry the prior slide as a reference image (or edit only the changed layer via NB3 multi-turn precision editing) and specify monotonic physical continuity (coffee draining, light shifting, clock advancing, consistent props).
- **Composite real logos and micro-UI afterward:** Never let an image model draw official brand marks or small UI text; overlay real SVG/trimmed PNG logos and pixel-sharp perspective-warped screenshots in post.
