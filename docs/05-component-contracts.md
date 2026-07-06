# 05 — 组件契约

## Prototype-Video-Composer 组件

每个组件必须暴露：

```js
window.MyComponent = {
  create(container, opts) {},   // 返回 root element
  animate(tl, el, start, opts) {} // 往 GSAP timeline 里加动画
};
```

### create 规范

- 只负责 DOM 结构和初始样式，不启动动画。
- 把根元素 append 到 `container`。
- 返回根元素，方便 engine 后续查询子元素。

### animate 规范

- `tl` 是共享的 GSAP timeline（paused）。
- `el` 是 `create()` 返回的根元素。
- `start` 是 scene 开始时间（秒）。
- `opts` 来自 `motion-plan.json` 的 scene 数据 + 通用 `duration`。

#### 首帧可见原则

```js
// 先 set 到可见最终状态
gsap.set([title, subtitle], { autoAlpha: 1, y: 0, scale: 1 });

// 再用 from + immediateRender:false 做进入动画
const base = start + 0.06;
tl.from(title, { autoAlpha: 0, y: 34, duration: 0.7, ease: 'power3.out', immediateRender: false }, base);
```

#### 常见动效模式

- **Stagger 进入**：`tl.from(elements, { ..., stagger: 0.1 })`
- **Scale pop**：`back.out(1.7)`
- **Line draw**：`strokeDashoffset` 或 SVG attr tween
- **持续微动**：`sine.inOut` + `yoyo: true` + `repeat`

## Gallery Effect 组件

```ts
{ values: MotionValues; replayKey: number }
```

- `values` 是组件可调参数，驱动动画。
- `replayKey` 变化时强制重播。

## Production Primitive 组件

```ts
{
  frame: number;
  fps: number;
  durationFrames: number;
  progress: number;
  width: number;
  height: number;
  theme: BrandTheme;
  content?: PrimitiveContent;
  seed?: number;
}
```

- 必须帧驱动，不能依赖 `requestAnimationFrame`、网络、鼠标。
- 必须能在 Remotion 环境里逐帧渲染。

## 禁止事项

- 组件内部不要用 `setTimeout` / `setInterval` 启动动画。
- 不要把 CSS `@keyframes` 作为主要动画手段。
- 不要假设组件挂载后立即播放；timeline 由 engine 控制。
