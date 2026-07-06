# 07 — 经验教训

## video001 — Synex Promo

### 踩过的坑

1. **背景层缺失** — Scene 1 的点阵网格背景没做，导致画面空荡。  
   **对策**：每个 scene 必须在 motion-plan 里显式声明背景层，并在 TIMING_BIBLE 里检查。

2. **文字节奏太快** — 用平均 0.22s stagger，但原片是 0.5–0.6s 的短语替换。  
   **对策**：kinetic 文字必须按原片“短语出现表”排时间，不能用默认 stagger。

3. **字体动态不足** — “Introducing” 需要 scale 2.5×→1×、font-weight 100→700、blur 8px→0。  
   **对策**：每个 kinetic title 都要写明 transform/weight/blur/opacity 轨迹。

4. **照片 cascade 缺少 gather/explode 节拍** — 原片有 7.0s 的“照片向中心塌陷”节拍。  
   **对策**：照片/卡片集群必须定义 `IN / MOVE / OUT` 三段式。

5. **输入栏位置错误** — 原片输入栏从画面中央出现、打字、再沉到底部； remake 直接固定在底部。  
   **对策**：UI 元素的位置状态必须是 scene-relative，不能写死。

6. **聊天布局错误** — 原片是左右分屏（用户右上、机器人左下、输入底栏），remake 用了居中气泡流。  
   **对策**：对话类 scene 必须有布局契约（split-screen / overlay / centered）。

7. **Logo 笔触质感不足** — 简单 SVG stroke 缺少原片的毛笔/纹理感。  
   **对策**：logo/outro mark 要明确渲染方式（SVG builder / PNG / 程序化生成）并做质量门。

### video001 检查清单

- [ ] 背景层存在且时间正确。
- [ ] 文字使用源短语替换节奏。
- [ ] Kinetic words 指定 scale/weight/blur/opacity。
- [ ] 照片/卡片集群有 collapse/gather/explode 节拍。
- [ ] 输入/聊天 UI 位置是 scene-relative。
- [ ] 聊天 scene 使用 split-screen 布局契约。
- [ ] Logo/outro mark 匹配采样颜色和笔触纹理。

---

## video004 — Blink / interview.ai

### 做对的地方

1. **混合管线清晰** — `ui-screen` scene 复用源视频 UI 片段，其它 scene 纯代码驱动。  
   **对策**：在 motion-plan 里显式标注每个 scene 是 `ui-screen`、`kinetic-words`、`testimonials` 还是 `cta`。

2. **自动 clip retime** — `render.mjs` 自动 trim、speed、scale、展开 UI 片段为 PNG 序列。  
   **对策**：所有 `ui-screen` scene 只声明 `video.src/start/end`，绝不在 DOM 里直接用 `<video>`。

3. **组件复用** — `UIMask`、`KineticWords`、`TestimonialCard`、`CTAText`、`BgCircles`、`tokens.css` 都被复用。  
   **对策**：每个项目维护一份共享组件注册表和 theme tokens。

4. **默认 0.20s crossfade** — scene 之间过渡平滑。  
   **对策**：把 0.20s 作为 `_crossfadeScene` 的默认 overlap。

5. **Kinetic words 顺序替换** — 避免多个可读文字叠在一起。  
   **对策**：`KineticWords.animate` 必须在上一个词可读结束前清掉它。

### video004 检查清单

- [ ] 每个 scene 都有已注册 `type`。
- [ ] `ui-screen` scene 声明 `video.src/start/end`；渲染管线生成 PNG 帧。
- [ ] `kinetic-words` 使用顺序替换，不堆叠。
- [ ] Theme tokens 放在 `tokens.css` 并由 `motion-plan.json` 引用。
- [ ] Crossfade 默认 0.20s，除非显式覆盖。
- [ ] 可复用组件在 `ASSET_BIBLE.md` 里登记。

---

## 跨项目通用原则

1. **Always write Bibles first.** 没有 TIMING + ASSET 圣经不要写组件。
2. **Expand UI clips to PNG sequences.** 不要用 `<video>` 做帧级渲染。
3. **Always side-by-side.** 没有 side-by-side 不算验证完成。
4. **Keep fidelity metadata.** 任何复用进 gallery 的 specimen 都要有 F0/F1 证据。
5. **Never leave blank frames.** 转场必须是显式 crossfade 或 hard cut。
6. **Audit everything.** 数字 + 视频 + 人工抽查三位一体。
