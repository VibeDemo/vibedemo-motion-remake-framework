> 案例：zeus-video003 — Zeus AI style demo

## 状态

🚧 进行中 / 待继续打磨。

## 项目特点

- 使用 `prototype-video-composer` 管线。
- 当前是**混合管线**：部分 scene 为代码驱动（`doc-cards`、`kinetic-words`），部分 `ui-screen` scene 仍依赖屏幕录制视频片段。
- 总时长约 20.5 s（614 帧）。

## 本 case 包含的数据

| 文件 | 说明 |
|---|---|
| `motion-plan.json` | 当前 scene 编排，包含 `ui-screen` 的 `video.src/start/end` 引用。 |

## 为什么还在进行中

1. `ui-screen` scene 引用的是 `.webm` 屏幕录制，尚未被纯代码 UI 替代。
2. 整体节奏和视觉风格还需要和参考视频做更细致的 side-by-side 对齐。
3. 缺少完整的 `TIMING_BIBLE.md` / `ASSET_BIBLE.md`。

## 下一步

- 提取 `ui-screen` 里的核心 UI 状态，转成 code-ui 组件。
- 补充 `TIMING_BIBLE.md` 和 `ASSET_BIBLE.md`。
- 跑 `audit_motion.py`，修复 weak/STATIC scene。
