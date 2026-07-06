# 04 — 文件格式规范

## `brief.json`

项目的最高层配置。

```json
{
  "title": "video004",
  "productName": "Blink",
  "width": 1280,
  "height": 720,
  "fps": 30,
  "sourceVideo": "/path/to/reference.mp4",
  "durationSeconds": 39.0,
  "style": "dark_cyan_tech",
  "pattern": "ai_builder_launch"
}
```

`sourceVideo` 用于 `combine.mjs` 自动生成 side-by-side。

## `motion-plan.json`

单一真相源。所有 scene 的时序、类型、参数都在这里。

```json
{
  "title": "video004-code-driven",
  "width": 1280,
  "height": 720,
  "fps": 30,
  "durationFrames": 1170,
  "tokensCss": "/recipes/video004/assets/tokens.css",
  "audio": "assets/audio.wav",
  "scenes": [
    {
      "type": "landing-hero",
      "startFrame": 0,
      "durationFrames": 60,
      "background": "linear-gradient(...)",
      "title": "Discover the Perfect AI Tool",
      "subtitle": "...",
      "cta": "Start Building",
      "cards": [...]
    }
  ]
}
```

### 引用源视频 UI 片段

如果 scene 需要真实屏幕录制，用 `ui-screen` + `video`：

```json
{
  "type": "ui-screen",
  "startFrame": 123,
  "durationFrames": 54,
  "background": "#eef1f5",
  "video": { "src": "assets/screen.webm", "start": 0.4, "end": 15.8 },
  "preset": "centerHold",
  "overlayTitle": "Company Brain",
  "titleStart": 0.1
}
```

渲染脚本会自动把这段视频 trim、retime、scale、展开成 PNG 序列。

## `TIMING_BIBLE.md`

人工可读的帧级时间轴。必须包含：

- 总帧数、fps、画布尺寸。
- Scene 表格。
- 每个 scene 的元素动画表：元素、起始帧、持续帧、属性变化、缓动。
- 转场说明。

## `ASSET_BIBLE.md`

资产与视觉规范。必须包含：

- 颜色表。
- 字体规范。
- Logo / 图标清单。
- 截图 / 参考图路径。
- 音频来源。
- 复用组件清单。
- Known gaps / TODO。

## 渲染输出

| 文件 | 说明 |
|---|---|
| `out/frames/frame_%05d.png` | 逐帧截图 |
| `out/remake.mp4` | 最终重制视频 |
| `out/side-by-side.mp4` | 参考 vs 重制 左右对比 |
| `out/motion-audit.json` | 动画审计数据 |
