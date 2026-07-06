# 01 — 概述

## 这个框架解决什么问题

把一条 30–60 秒的参考视频（reference video）复刻成可重复渲染、可修改、可 scale 的代码驱动动画，而不是：

- 直接截取原视频片段拼接；
- 用 After Effects 手动导出后无法再编辑；
- 每次改文案都要重新走一遍剪辑。

## 适用场景

- SaaS 产品 launch video
- 功能演示 / feature explainer
- 社交媒体广告 / App promo
- 任何以 UI 动效、文字动效、图表动效为主的短视频

## 不适用场景

- 真人实拍（动作捕捉、复杂摄影机运动）
- 需要复杂物理/粒子模拟的电影级特效
- 强依赖真实 3D 资产的视频

## 核心信念

1. **Reference 只是参考，不是素材。** 原视频只用来对齐节奏、提取文案/音频、生成 side-by-side。画面内容全部代码生成。
2. **Timeline 是真相。** `motion-plan.json` 和 `TIMING_BIBLE.md` 一旦确定，就是后续所有组件和渲染的单一真相源。
3. **帧级可重复。** 通过 Playwright + GSAP paused timeline 把每一帧都变成确定性的 PNG，再用 ffmpeg 编码。
4. **动效必须可审计。** 没有审计数据就不能说“完成”。
