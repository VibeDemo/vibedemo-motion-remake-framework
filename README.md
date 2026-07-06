# VibeDemo Motion Remake Framework

一套把参考视频（reference video）复刻成代码驱动动画的框架、方法论与模板。

A framework, methodology, and templates for remaking reference videos into code-driven animations.

---

## 为什么需要这个框架

在 `vibe-motion-design` 工作区里，我们已经完成了：

- **video001** — Synex Promo 的 GSAP 重制（已归档）
- **video004** — Blink 二维 UI 交互动画的纯代码重制（当前主力版本）
- **zeus-video003** — Zeus AI 风格 demo（进行中）

这些项目沉淀了大量反复踩坑的经验：首帧空白、视频 seek 漂移、stagger 节奏不对、聊天布局错位、背景层缺失……本仓库把这些经验整理成可复用的流程、检查清单和文件模板，避免下一个 remake 从零开始。

## 核心思想

1. **先写圣经，再写代码。** 任何 remake 都必须先有 `TIMING_BIBLE.md`（逐帧时间轴）和 `ASSET_BIBLE.md`（资产清单）。
2. **代码驱动，而不是视频拼贴。** 最终输出由 HTML/CSS/JS/GSAP 生成，源视频仅作为参考和 side-by-side 对比。
3. **帧级确定性。** 每一帧都由 `SceneDirector` 显式 seek 并截图，不依赖 `requestAnimationFrame` 或视频播放。
4. **Taxonomy 驱动。** 每个 scene、component、primitive 都有明确的类型和 fidelity 等级。
5. **验证即流水线。** side-by-side、帧差审计、自动脚本都是标准步骤，不是可选项。

## 目录结构

```
.
├── README.md                 # 本文件
├── AGENTS.md                 # 给 AI coding agent 的规范
├── SKILL.md                  # 给 Kimi/Claude Skill 调用的快速入口
├── docs/                     # 完整方法论
│   ├── 01-overview.md
│   ├── 02-taxonomy.md
│   ├── 03-pipeline.md
│   ├── 04-file-formats.md
│   ├── 05-component-contracts.md
│   ├── 06-verification.md
│   ├── 07-lessons-learned.md
│   └── 08-checklists.md
├── templates/                # 可直接复制的模板
│   ├── brief.json
│   ├── motion-plan.json
│   ├── TIMING_BIBLE.md
│   └── ASSET_BIBLE.md
└── tools/                    # 可复用的辅助脚本
    └── audit_motion.py
```

## 快速开始

1. 复制 `templates/` 到你的新 recipe 目录。
2. 填写 `brief.json`（源视频、音频、主题）。
3. 边看参考视频边写 `TIMING_BIBLE.md`，把每个 scene 的入点、出点、文案、动画特征记下来。
4. 根据圣经写 `motion-plan.json`。
5. 在 `public/components/` 下实现/复用组件，遵循 `docs/05-component-contracts.md`。
6. 渲染：
   ```bash
   npm run render recipes/your-video
   ```
7. 对比：
   ```bash
   node scripts/combine.mjs recipes/your-video
   ```
8. 审计：
   ```bash
   python3 tools/audit_motion.py recipes/your-video
   ```

## 相关仓库

- [`vibe-motion-design`](https://github.com/VibeDemo/vibe-motion-design) — 主工作区，包含 gallery、motion-primitives、prototype-video-composer 等。
- [`video-motion-labeling-package-20260630`](https://github.com/VibeDemo/video-motion-labeling-package-20260630) — 参考视频分解与标注工具。

## 贡献

这是内部框架，更新请通过 PR 或直接在 `vibe-motion-design` 里迭代后回同步到这里。
