# 08 — 检查清单

## 新建 Recipe

- [ ] 创建 `recipes/<video-name>/`。
- [ ] 复制 `templates/brief.json`、`TIMING_BIBLE.md`、`ASSET_BIBLE.md`。
- [ ] 放置参考视频并填写 `sourceVideo`。
- [ ] 提取 `assets/audio.wav`。
- [ ] 确认 `width`、`height`、`fps` 与参考视频一致。

## 写圣经阶段

- [ ] `TIMING_BIBLE.md` 包含总帧数、fps、画布尺寸。
- [ ] Scene 表格完整：编号、类型、开始帧、结束帧、背景、文案。
- [ ] 每个 scene 内部元素动画表完整。
- [ ] 转场方式明确（hard-cut / crossfade / overlap）。
- [ ] `ASSET_BIBLE.md` 包含颜色、字体、图标、截图、音频、组件清单。

## Motion Plan 阶段

- [ ] 每个 scene 的 `type` 已注册。
- [ ] `startFrame` / `durationFrames` 与 TIMING_BIBLE 一致。
- [ ] `background` 已填。
- [ ] 组件 props 与 ASSET_BIBLE 一致。
- [ ] `ui-screen` scene 使用 `video.src/start/end`，不引用 `<video>`。

## 组件实现阶段

- [ ] 新组件遵循 `create()` + `animate()` 契约。
- [ ] 首帧可见（`gsap.set` 到最终状态）。
- [ ] 进入动画使用 `immediateRender: false`。
- [ ] 没有 `setTimeout` / CSS @keyframes 主导动画。
- [ ] 短 scene 加了持续微动（float/pulse）。
- [ ] `node --check` 通过。

## 渲染阶段

- [ ] `npm run render recipes/<video-name>` 成功。
- [ ] `out/remake.mp4` 存在且时长正确。
- [ ] `node scripts/combine.mjs recipes/<video-name>` 成功。
- [ ] `out/side-by-side.mp4` 存在。

## 验证阶段

- [ ] 人工观看 side-by-side，节奏对齐。
- [ ] 抽取 scene 首帧，无空白。
- [ ] 抽取 scene 中间帧，有可见动画。
- [ ] `python3 tools/audit_motion.py recipes/<video-name>` 无 `STATIC?`。
- [ ] `peak% < 5%` 的 scene 已人工复核并解释。
- [ ] 音频与画面对齐。

## 归档阶段

- [ ] `out/` 包含 `remake.mp4`、`side-by-side.mp4`、`motion-audit.json`。
- [ ] `ASSET_BIBLE.md` 更新 known gaps。
- [ ] 把项目经验补充到 `docs/07-lessons-learned.md`。
- [ ] 更新本 README 的“已完成视频”列表。
