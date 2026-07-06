# 03 — 复刻管线

```text
参考视频
   │
   ▼
[Decomposition] 提取音频、提取关键帧、写 brief.json
   │
   ▼
[Timing Bible] 逐帧拆解：scene 入出点、文案、元素动画
   │
   ▼
[Asset Bible] 颜色、字体、图标、截图、组件清单
   │
   ▼
[Motion Plan] motion-plan.json：每个 scene 的类型、时长、参数
   │
   ▼
[Components] 实现/复用 HTML/CSS/JS/GSAP 组件
   │
   ▼
[Scene Assembly] engine.js：把 components 按 motion-plan 拼成 timeline
   │
   ▼
[Render] Playwright 逐帧 seek + 截图 → ffmpeg → remake.mp4
   │
   ▼
[Verify] combine.mjs → side-by-side.mp4；audit_motion.py → 量化报告
   │
   ▼
[Iterate] 修复空白/弱动画/时间偏差 → 重新渲染
```

## 各阶段详解

### 1. Decomposition

- 用 ffmpeg 提取 `audio.wav`。
- 用 ffprobe 确认 fps、分辨率、时长。
- 在关键时间点截取参考帧，放到 `ref-frames/`。
- 填写 `brief.json`：标题、源视频路径、画布尺寸、fps、总帧数。

### 2. Timing Bible

把参考视频按帧看，写出：

- 总时长、fps、画布尺寸。
- Scene 表格：编号、类型、开始帧、结束帧、背景、文案、转场。
- 每个 scene 的元素时间轴：出现帧、动画属性、持续帧、缓动。

### 3. Asset Bible

- 颜色表：主色、辅色、背景、文字、强调色。
- 字体：family、size、weight、line-height、letter-spacing。
- Logo/图标：提取 PNG / SVG，或代码生成。
- 截图/参考图：路径、用途、是否需要 retime。
- 复用组件：哪些已有组件可以直接用。

### 4. Motion Plan

把圣经翻译成 `motion-plan.json`。每个 scene 至少包含：

```json
{
  "type": "landing-hero",
  "startFrame": 0,
  "durationFrames": 60,
  "background": "linear-gradient(...)",
  "title": "...",
  "subtitle": "..."
}
```

### 5. Components

- 优先复用已有 code-ui / gallery / primitive 组件。
- 新组件遵循对应 contract（见 `05-component-contracts.md`）。
- 首帧可见，动画用 `immediateRender: false`。

### 6. Scene Assembly

`src/engine.js` 里的 `SceneFactories` 负责：

- 创建 DOM wrapper。
- 应用背景。
- 调用 component 的 `create()` 和 `animate()`。
- 通过 `_crossfadeScene()` 控制 scene 可见性。

### 7. Render

`scripts/render.mjs`：

1. 启动 Express 静态服务器。
2. 用 Playwright 打开生成的 `out/index.html`。
3. 对每一帧调用 `director.seekToFrame(f)`。
4. `requestAnimationFrame` 稳定后截图。
5. ffmpeg 编码成 `remake.mp4`，叠加 `audio.wav`。

### 8. Verify

- `combine.mjs`：左参考、右 remake，生成 `side-by-side.mp4`。
- `audit_motion.py`：逐 scene 计算像素变化，标记静态 scene。
- 人工抽查首帧和关键中间帧。

### 9. Iterate

修复 → 重新渲染 → 重新验证，直到 audit 数据和视觉都通过。
