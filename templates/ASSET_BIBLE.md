# ASSET_BIBLE — your-video

## 颜色

| Token | Hex | 用途 |
|---|---|---|
| `--bg-dark` | `#020617` | 深色背景 |
| `--bg-gradient-start` | `#22d3ee` | 渐变起点 |
| `--bg-gradient-end` | `#0c4a6e` | 渐变终点 |
| `--text-light` | `#f8fafc` | 深色背景上的文字 |
| `--text-dark` | `#0f172a` | 浅色背景上的文字 |
| `--accent` | `#06b6d4` | 强调色、按钮、光晕 |
| `--accent-soft` | `rgba(103, 232, 249, 0.55)` | 边框、弱光 |

## 字体

- Primary：`Inter` 或系统 sans-serif
- Title：104px / weight 900 / letter-spacing -0.045em
- Subtitle：28px / weight 600
- Body：18px / weight 400

## Logo / 图标

- Logo mark：代码生成或 `assets/logo.svg`
- 图标：使用 SVG，颜色继承 currentColor

## 截图 / 参考图

| 文件名 | 来源 | 用途 | 备注 |
|---|---|---|---|
| `ref-frames/frame_00000.png` | 参考视频第 0 帧 | 首帧参考 | |
| `assets/screen1.jpg` | 参考视频截图 | ui-screen | 需 retime |

## 音频

- `assets/audio.wav`
- 来源：参考视频提取
- 长度：30.0 s

## 复用组件

| 组件 | 路径 | 用途 |
|---|---|---|
| TextReveal | `public/components/text-reveal.js` | 标题分字动画 |
| KineticWords | `public/components/kinetic-words.js` | 文字翻转 |

## Known gaps / TODO

- [ ] 确认 logo 是否需要纹理笔触。
- [ ] 确认 kinetic words 是否需要背景扫光。
