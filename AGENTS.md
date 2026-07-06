# AGENTS.md — Motion Remake Framework

本文件是给 AI coding agent 的规范。当你要复刻一个新视频时，先读这里，再写代码。

## 黄金法则

1. **先写圣经，再写代码。** 没有 `TIMING_BIBLE.md` 和 `ASSET_BIBLE.md` 不准写组件。
2. **首帧必须可见。** 任何 scene/component 在 `startFrame` 都不能是空白。
3. **动画必须可验证。** 每个改动都要经过渲染 + side-by-side + 审计。
4. **不要问用户“你确认吗”。** 用 side-by-side 和审计数据说话。

## 复刻流程

### Phase 0 — 准备

- 确认 recipe 目录存在：`recipes/<video-name>/`。
- 复制 `templates/brief.json`、`templates/TIMING_BIBLE.md`、`templates/ASSET_BIBLE.md` 到 recipe 目录。
- 把参考视频放到可访问路径，并在 `brief.json` 里填写 `sourceVideo`。
- 用 ffmpeg 提取音频：`assets/audio.wav`。

### Phase 1 — 写圣经

`TIMING_BIBLE.md` 必须包含：

- 总时长、fps、画布尺寸。
- Scene 表格：编号、类型、开始帧、结束帧、背景、文案、备注。
- 每个 scene 内部的元素时间轴：谁在第几帧出现、怎么动、持续多久。
- 转场方式：hard-cut / crossfade / overlap 时长。

`ASSET_BIBLE.md` 必须包含：

- 颜色表（hex + 用途）。
- 字体/字号/字重。
- Logo、图标、截图的提取路径或代码生成方式。
- 音频来源和长度。
- 复用组件清单。

### Phase 2 — 写 motion-plan

把 `TIMING_BIBLE.md` 翻译成 `motion-plan.json`。

每个 scene 必须包含：

- `type`：必须是已注册的 scene type。
- `startFrame`、`durationFrames`。
- `background`。
- 组件需要的 props（文案、卡片数据等）。

如果 scene 需要引用源视频 UI 片段，使用 `ui-screen` + `video.src/start/end`，**禁止**直接塞 `<video>`。

### Phase 3 — 实现组件

组件必须遵循对应 contract：

- `prototype-video-composer` 组件：`create(container, opts)` + `animate(tl, el, start, opts)`。
- Gallery effect 组件：接受 `{ values, replayKey }`。
- Production primitive：接受 `{ frame, fps, durationFrames, progress, width, height, theme, content, seed }`。

动画原则：

- 首帧可见：`gsap.set(...)` 到最终状态。
- 进入动画使用 `tl.from(..., { immediateRender: false })`。
- 避免 mount-time-only 动画、避免依赖网络、避免需要鼠标交互。
- 为短 scene 增加持续微动（float、pulse），让画面保持生命力。

### Phase 4 — 渲染与验证

```bash
npm run render recipes/<video-name>
node scripts/combine.mjs recipes/<video-name>
python3 tools/audit_motion.py recipes/<video-name>
```

检查：

- 首帧没有空白。
- side-by-side 左右节奏对齐。
- `audit_motion.py` 没有 `STATIC?` scene；`peak%` 低于 5% 的要人工复核。

### Phase 5 — 修复与归档

- 把最终 `remake.mp4`、`side-by-side.mp4`、`motion-audit.json` 放到 `out/`。
- 更新 `ASSET_BIBLE.md` 的“known gaps”。
- 把项目经验写进本仓库 `docs/07-lessons-learned.md`。

## 禁止事项

- 不要在 `motion-plan.json` 里直接引用 `<video>` 元素做帧级渲染。
- 不要使用未经验证的远程字体/图片。
- 不要把 CSS 动画当成 GSAP 的替代品（无法帧级 seek）。
- 不要在 scene 之间留空白帧，除非是故意的黑屏/节拍停顿。

## 输出质量标准

- 所有 scene 首帧有内容。
- 所有 scene 都有可见的进入动画或持续动画。
- side-by-side 左右时间轴偏差不超过 ±2 帧。
- 没有未解释的 `F2`/`F3` fidelity。
