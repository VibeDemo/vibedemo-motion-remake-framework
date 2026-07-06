> 案例：video001 — Synex Promo

## 状态

✅ 已完成，已归档到 `vibe-motion-design/archive/video001-remake-final/`。

## 项目特点

- 这是最早的 GSAP 全代码动画重制案例。
- 没有使用 `prototype-video-composer` 的 engine，而是直接用 `index.html` + GSAP timeline。
- 渲染管线：`capture.mjs`（Playwright 逐帧截图）+ `combine.mjs`（side-by-side）。

## 本 case 包含的数据

| 文件 | 说明 |
|---|---|
| `TIMING_BIBLE.md` | 逐帧时间轴，包含每个 scene 的入出点、元素动画、转场。 |
| `MOTION_BIBLE.md` | 元素级动效笔记、已发现的 gaps 和经验教训。 |
| `ASSET_BIBLE.md` | 颜色、字体、logo、照片、音频的资产清单。 |

## 关键教训（已沉淀到框架）

1. 不要漏掉背景层。
2. Kinetic title 必须指定 scale/weight/blur/opacity 轨迹。
3. 照片/卡片集群要有 `IN / MOVE / OUT` 三段式。
4. 输入/聊天 UI 的位置必须是 scene-relative。
5. Logo/outro mark 要匹配笔触纹理。

## 完整代码

见 `vibe-motion-design/archive/video001-remake-final/`。
