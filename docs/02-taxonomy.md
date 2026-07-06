# 02 — 分类法（Taxonomy）

## Fidelity 等级

每个可见的 motion specimen 都要声明 fidelity。判断“复刻是否完成”时，就看这个。

| Level | Name | 算完成？ | 含义 |
|---|---|---|---|
| `F0` | Original Port | ✅ | 直接复用/移植源码、算法、导出运行时，参数行为一致。 |
| `F1` | Faithful Adaptation | ✅（score ≥ 90） | 核心算法/时间线/状态机已移植；布局/资产可压缩。 |
| `F2` | Kernel Recreation | ❌ | 只复现了“想法”，源码、节奏、拓扑、资产行为没保留。 |
| `F3` | Concept Placeholder | ❌ | 概念草图或占位符。 |

每个 `F0`/`F1` 必须包含：

- `level`
- `score`（0–100）
- `kind`：`source-port` / `source-media-render` / `source-timeline-render` / `source-spec-render` / `source-level-port` / `source-runtime-local-copy` / `source-runtime-focused-kernel` / `source-runtime-modified` / `faithful-adaptation` / `kernel-recreation` / `concept`
- `evidence`：源文件、组件名、算法、截图、QA 记录
- `gaps`：已知差异

## 组件层级

| 层级 | 用途 | 典型环境 | 要求 |
|---|---|---|---|
| Gallery effect | 可交互、可调参的参考标本 | React gallery | 接受 `{ values, replayKey }` |
| Production primitive | 确定性、帧驱动的视频片段 | Remotion | 接受 `{ frame, fps, durationFrames, progress, width, height, theme, content, seed }` |
| Prototype component | 一次性重制组件 | `prototype-video-composer` | `create()` + `animate(tl, el, start, opts)` |

## Scene 类型（prototype-video-composer）

- `hero-title` — 大标题入场
- `ui-screen` — 屏幕录制/模拟 UI 片段
- `kinetic-words` — 文字翻转/替换
- `face-carousel` / `face-grid` — 人像轮播/网格
- `doc-cards` — 文档/卡片展示
- `testimonials` / `testimonial-bubbles` — 用户评价
- `cta` / `search-cta` — 行动号召
- `landing-hero` / `prompt-panel` / `tool-grid` / `app-showcase` / `model-graph` / `code-editor` / `prompt-cards` / `import-dialog` / `result-panel` / `app-list` — code-ui 组件

## UI-screen 镜头预设

- `sweepFromRight`
- `sweepFromLeft`
- `zoomOut`
- `centerHold`
- `fadeBlurExit`

每个 preset 都遵循 `IN / HOLD / OUT` 三段式，避免 mid-scene wobble。
