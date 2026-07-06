# 06 — 验证方法

## 1. Side-by-side 视频

`combine.mjs` 把参考视频和 remake 左右拼接：

```bash
node scripts/combine.mjs recipes/<video-name>
```

输出 `out/side-by-side.mp4`。观看时重点检查：

- 左右节奏是否对齐（scene 切换点）。
- 文案是否一致。
- 颜色/布局是否接近。
- 是否有空白帧或闪烁。

## 2. 关键帧抽查

用 ffmpeg 抽取 scene 首帧和中间帧：

```bash
ffmpeg -y -i out/side-by-side.mp4 -vf "select='eq(n,0)+eq(n,60)+...'" -fps_mode vfr inspect/f_%05d.png
```

检查：

- 首帧是否有内容。
- 中间帧是否有可见运动。
- 是否存在明显错位或缺失元素。

## 3. 动画审计脚本

`tools/audit_motion.py` 计算每个 scene 的像素变化：

```bash
python3 tools/audit_motion.py recipes/<video-name>
```

输出指标：

- `meanΔ` / `maxΔ`：相邻帧平均/最大像素差。
- `mot%`：相邻帧中变化像素的平均占比。
- `peak%`：相对首帧的最大变化像素占比（最反映进入动画）。
- `s→e%`：首帧 vs 末帧变化占比。

### 判定标准

| peak% | 状态 | 行动 |
|---|---|---|
| < 5% | STATIC? | 必须人工复核，大概率动画太弱或缺失 |
| 5–15% | weak | 抽查视频，若视觉上确实在动可接受 |
| > 15% | ok | 动画幅度足够 |

注意：纯文字 scene（如 `kinetic-words` 短词）字数少、占屏面积小，pixel 占比天然偏低，不能只看数字，要结合 side-by-side。

## 4. 语法/类型检查

```bash
node --check public/components/code-ui/<component>.js
npm run typecheck        # gallery / motion-primitives
npm run validate:metadata # motion-primitives
```

## 5.  fidelity 审计

对 gallery/primitive 资产：

```bash
npm run audit:all
```

检查每个 specimen 是否有 fidelity 元数据、证据是否充分、分数是否达标。

## 验证通过标准

- [ ] 所有 scene 首帧有内容。
- [ ] side-by-side 节奏对齐，没有未解释的偏差。
- [ ] audit_motion.py 没有 `STATIC?`。
- [ ] 关键中间帧视觉上有明显动画。
- [ ] 音频与画面同步（若使用原音频）。
