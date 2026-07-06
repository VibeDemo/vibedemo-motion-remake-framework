> 案例：video004 — Blink / interview.ai

## 状态

✅ 当前最佳完成版（code-driven，v17）。

## 项目特点

- 使用 `prototype-video-composer` 完整管线。
- **纯代码驱动**：15 个 scene，全部用 code-ui 组件 + GSAP 实现；**不使用原视频像素**，只借用原音频做 side-by-side。
- 画布：1280×720，30 fps，总时长 39 s（1170 帧）。
- 解决了首帧空白、scene 提前露出、交叉淡入黑帧等问题。

## 本 case 包含的数据

| 文件 | 说明 |
|---|---|
| `brief.json` | 源视频路径、产品名、画布、fps、风格标签。 |
| `motion-plan.json` | 15 个 scene 的完整编排，code-only，无 `video`/`frames` 引用。 |
| `TIMING_BIBLE.md` | 与参考视频对齐的逐帧时间轴。 |
| `ASSET_BIBLE.md` | 颜色、字体、组件、音频清单。 |
| `motion-audit.json` | v17 渲染后的动画审计报告。 |

## Scene 列表

1. `landing-hero` — 产品标题 + stat cards
2. `prompt-panel` — AI 输入框
3. `landing-hero` — 第二个 landing 文案
4. `prompt-cards` — 提示词卡片
5. `app-showcase` — 应用预览卡片
6. `kinetic-words` — Beautiful by default
7. `kinetic-words` — Build like a 100x engineer
8. `model-graph` — AI 模型关系图
9. `code-editor` — 代码编辑器
10. `testimonial-bubbles` — 用户评价气泡
11. `kinetic-words` — You prompt.
12. `kinetic-words` — Blink builds.
13. `result-panel` — 生成结果面板
14. `kinetic-words` — 0-click Deploy
15. `search-cta` — 结尾搜索条

## 动画审计摘要（v17）

```
  # scene type              frames   meanΔ    maxΔ   mot%  peak%   s→e% status
  4 app-showcase               120    1.14   20.55   4.2%  42.6%  10.1% ok
  8 code-editor                 60    0.61   15.36   4.0%  51.1%   0.0% ok
  9 testimonial-bubbles        180    0.24    1.98   1.7%  36.0%  35.4% ok
 12 result-panel                60    2.80   72.32  10.3%  61.7%   7.0% ok
 14 search-cta                 150    0.11    1.36   0.5%  15.7%  15.6% ok
```

全部 scene 均达到 `ok` 或 `weak`（无 `STATIC?`）。

## 关键经验（已沉淀到框架）

1. 首帧可见 + `immediateRender: false` 进入动画，可彻底消除空白帧。
2. `_crossfadeScene` 改为硬切，后续 scene 靠 DOM 层级覆盖前者。
3. `KineticWords` 顺序替换，避免文字堆叠。
4. 所有 code-ui 组件统一使用 `gsap.set` 可见 + `tl.from` 动画模式。
5. 用 `audit_motion.py` 量化每个 scene 的动画幅度，快速定位“看起来没动”的问题。
