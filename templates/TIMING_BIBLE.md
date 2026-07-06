# TIMING_BIBLE — your-video

## 基础信息

- 参考视频：`/path/to/reference.mp4`
- 总时长：30.0 s
- 帧率：30 fps
- 总帧数：900
- 画布：1280 × 720

## Scene 表

| # | type | startFrame | endFrame | durationFrames | background | 文案/备注 |
|---|---|---|---|---|---|---|
| 0 | hero-title | 0 | 90 | 90 | `#0b1020` | kicker + title + subtitle |
| 1 | kinetic-words | 90 | 150 | 60 | gradient | Build → Deploy → Scale |

## Scene 0 — hero-title

| 元素 | 出现帧 | 持续帧 | 动画 | 缓动 |
|---|---|---|---|---|
| kicker | 9 | 30 | fade + slideY(-18→0) | power3.out |
| title | 18 | 45 | split chars stagger | power4.out |
| subtitle | 45 | 40 | fade + blur | power2.out |

## Scene 1 — kinetic-words

| 词 | 入点（帧） | 出点（帧） | 动画 |
|---|---|---|---|
| Build | 93 | 120 | rotateX flip in |
| Deploy | 108 | 135 | rotateX flip in/out |
| Scale | 123 | 147 | rotateX flip in |

## 转场

- Scene 0 → Scene 1：hard cut（startFrame 90）。
- 默认 crossfade overlap：0.20 s（6 帧），除非特别说明。
