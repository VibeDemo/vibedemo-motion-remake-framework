# Cases — 已复刻视频数据案例

这里存放我们已经完成（或进行中）的 remake 项目的核心数据文件。每个 case 都是本框架的一个实例，可以直接对照 `docs/` 里的方法论来看。

> 注意：出于体积和版权考虑，repo 里不包含参考视频和最终 `.mp4`。数据文件（`motion-plan.json`、圣经、审计报告）本身就能说明“最好的版本是怎么做出来的”。

## 案例列表

| 案例 | 状态 | 类型 | 说明 |
|---|---|---|---|
| `video001-synex/` | ✅ 已完成 | GSAP 全代码动画 | 早期 Synex Promo 重制，已归档到 `archive/video001-remake-final/` |
| `video004-blink/` | ✅ 当前最佳 | 纯代码驱动 code-ui | 15 个 scene，无原视频像素，当前主力版本 |
| `zeus-video003/` | 🚧 进行中 | 混合管线（code + screen recording） | 还依赖 `ui-screen` 里的视频片段，待继续打磨 |

## 怎么使用这些案例

1. 先看 `README.md` 了解项目背景和结果。
2. 对照 `TIMING_BIBLE.md` 和 `ASSET_BIBLE.md` 学习如何拆视频。
3. 看 `motion-plan.json` 学习 scene 编排和参数。
4. 看 `motion-audit.json`（video004）学习如何量化动画质量。
