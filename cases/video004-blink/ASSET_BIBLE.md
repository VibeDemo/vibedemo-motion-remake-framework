# ASSET_BIBLE — video004 remake

## 源片

- File: `/mnt/c/Users/72988/Desktop/VibeDemo-repos/vibedemo-creative-director/examples/reference-media/xhs-users/downloads/videos/5d14fc1b000000001202b971_创意者动画大师/2026-05-10_13.52.21_创意者动画大师_二维UI交互动画_简约高效传递产品价值.mp4`
- Duration: 38.99 s, 1920×1080

## 音频

- `assets/audio.wav`：从源片提取，48 kHz stereo。

## UI 录屏片段（render 时自动 retime 并展开为 PNG 帧序列）

| Scene | 起始 (s) | 结束 (s) | 用途 |
|-------|----------|----------|------|
| 0 | 0.0 | 2.9 | Prompt card demo 1 |
| 2 | 5.8 | 11.5 | 分类卡片网格 + 截图 |
| 3 | 11.5 | 13.7 | Beautiful by default 网站网格 |
| 4 | 13.7 | 14.7 | Code diff |
| 6 | 16.2 | 17.6 | 模型网络 |
| 7 | 17.6 | 21.0 | Long codebase + Import Project |
| 10 | 29.4 | 35.5 | How it works prompt + checklist |

## 文字内容

- Kinetic words: `Every application`, `Build like a 100x engineer`, `Without writing a single line of code`, `So how does it work?`, `You prompt.`, `1-click Deploy`, `0-click Deploy`
- Testimonials: David / Lisa / Anna / Alex / Sam / Mike（引用自原片）
- CTA: `interview.ai` / `AI builds it for you.`

## 复用组件

- `UIMask`：3D 屏幕容器，播放 UI 录屏帧序列。
- `KineticWords`：全屏大字切换。
- `TestimonialCard`：用户评价网格。
- `CTAText`：结尾双行 CTA。
- `BgCircles`：背景装饰圆。
- `assets/tokens.css`：暗色主题覆盖。
