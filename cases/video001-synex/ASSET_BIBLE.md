# ASSET_BIBLE — video_001 Synex Remake

> Canonical asset inventory for the final archived remake.
> All paths are relative to `archive/video001-remake-final/`.

---

## Logo / Mark

- **Files:**
  - `assets/synex-logo-outro.png` — screenshot of the final outro logo composition (~23.6s, 1280×720)
  - `assets/synex-logo-reveal.png` — screenshot of the Scene 3 logo reveal (~3.8s, 1280×720)
- **In-code builder:** `synexMarkSVG(size)` in `index.html` constructs the mark from CSS shapes.
- **Shape:** two overlapping tilted rounded rectangles that read as a stylised "S" / lightning / paperclip silhouette.
- **Colours:**
  - Primary cyan: `#1ac6dd`
  - Secondary green: `#2de0a0`
  - Gradient used in code: `linear-gradient(180deg, #1ac6dd, #2de0a0)`
  - Reference sampled colour: `#00C8E0`-ish with a soft cyan glow.
- **Usage times:** 3.5s–5.0s (Scene 3 reveal) and 22.9s–24.6s+ (Scene 12 outro).
- **Render size:** 150×150px (matches `.logo-mark` CSS and `markSize` constant).

---

## Product Photos

Extracted from the original reference frames and used as cascade / constellation / explosion cards.

| File | Approximate usage | Notes |
|------|-------------------|-------|
| `assets/extracted/card_01.png` | Scene 4 cascade, Scene 9 explosion | smallest cascade card |
| `assets/extracted/card_02.png` | Scene 4 cascade, Scene 9 explosion | cascade stack card |
| `assets/extracted/card_03.png` | Scene 4 cascade, Scene 5 constellation, Scene 9 explosion | also used in constellation |
| `assets/extracted/card_04.png` | Scene 4 cascade, Scene 9 explosion | cascade stack card |
| `assets/extracted/card_05.png` | Scene 4 cascade, Scene 5 constellation, Scene 9 explosion | also used in constellation |
| `assets/extracted/card_06.png` | Scene 4 cascade, Scene 9 explosion | cascade stack card |
| `assets/extracted/card_07.png` | Scene 4 cascade, Scene 5 constellation, Scene 9 explosion | also used in constellation |
| `assets/extracted/card_08.png` | Scene 4 cascade, Scene 5 constellation, Scene 9 explosion | also used in constellation |
| `assets/extracted/card_09.png` | Scene 4 hero still, Scene 5 hero, Scene 9 explosion | largest / final still |

- **Scene 4 cascade:** ~5.0s–7.25s — cards fan in from bottom-left and collapse to the centre still.
- **Scene 5 constellation:** ~7.25s–8.9s — cards orbit around "Just ask Synex" with connecting arcs.
- **Scene 9 explosion:** ~13.6s–16.2s — 150 cards burst outward from the centre.

---

## Typography

- **Font family:** system sans stack (`-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif`).
- **Hero words / taglines:**
  - `.word-line`: 64px, weight 600, letter-spacing -0.03em, line-height 1.18
  - `.word-line.mega`: 86px, weight 700
  - `.word-line.small`: 48px, weight 600
  - `.final-tagline`: 68px, weight 700
  - `.sub-tag`: 78px, weight 700 ("Motion Mirror")
- **Body / UI copy:**
  - Input bar prompt: 17–20px, weight 400
  - Chat bubbles: 15px, line-height 1.5
- **Accent treatment:** gradient text via `-webkit-background-clip: text` using the cyan→green gradient.

---

## Audio

- **File:** `assets/audio.wav`
- **Source:** extracted from the original reference video.
- **Original project path:** `prototype-motion-verifier/preview/video001-remake/assets/audio.wav`
- **Usage:** mixed into `remake.mp4` by `capture.mjs` and used as the left-channel audio in `side-by-side.mp4` via `combine.mjs`.

---

## Other Visual Assets

- `assets/generated-camera-clean.jpg`
  - Generated-image still: hand with red nails holding a vintage orange leather camera.
  - Used in Scene 7 placeholder/generated card, Scene 8 reveal, and Scene 9 anchor.
- Inline SVG / CSS graphics
  - Dot grid (`#s1-dots`) — radial grid background for Scene 1.
  - Line art (`#s2-line-art`) — faint cyan geometric shapes behind "Introducing".
  - Constellation lines (`#s5-orbits`) — SVG lines connecting Scene 5 photo cards.
  - Sparkle icon (`#s7-sparkle`) — small inline SVG star used in Scene 7.
