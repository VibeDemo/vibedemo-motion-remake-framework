# TIMING_BIBLE — video004 remake

- Resolution: 1280×720
- FPS: 30
- Audio: `assets/audio.wav`（从原片提取）
- Total: 39.0 s（1170 frames）

## Scene 列表

| # | Type | In (s) | Out (s) | Frames | 内容 |
|---|------|--------|---------|--------|------|
| 0 | ui-screen | 0.0 | 2.9 | 87 | Prompt card demo 1 → 生成网站 |
| 1 | kinetic-words | 2.9 | 5.8 | 87 | "Every application" |
| 2 | ui-screen | 5.8 | 11.5 | 171 | 分类卡片网格 + 生成截图 |
| 3 | ui-screen | 11.5 | 13.7 | 66 | "Beautiful by default" 网站网格 |
| 4 | ui-screen | 13.7 | 14.7 | 30 | Code diff "smart token-efficient edits" |
| 5 | kinetic-words | 14.7 | 16.2 | 45 | "Build like a 100x engineer" / "Without writing a single line of code" |
| 6 | ui-screen | 16.2 | 17.6 | 42 | 模型网络（Opus4 / GPT-4o / o3 / 2.5 Pro 等） |
| 7 | ui-screen | 17.6 | 21.0 | 102 | Long codebase + Import Project |
| 8 | testimonials | 21.0 | 28.0 | 210 | 用户评价卡片 |
| 9 | kinetic-words | 28.0 | 29.4 | 42 | "So how does it work?" / "You prompt." |
| 10 | ui-screen | 29.4 | 35.5 | 183 | Prompt → checklist → 生成网站 |
| 11 | kinetic-words | 35.5 | 37.5 | 60 | "1-click Deploy" → "0-click Deploy" |
| 12 | cta | 37.5 | 39.0 | 45 | 结尾 CTA "interview.ai" |

## 关键 Timing 规则

- 所有 ui-screen 使用 source video clip 截取，render 脚本会自动 retime 成 PNG 帧序列。
- Kinetic words 按顺序替换，避免同一视觉中心出现两层可读文字。
- Scene 之间用默认 0.20 s crossfade，保持节奏流畅。
