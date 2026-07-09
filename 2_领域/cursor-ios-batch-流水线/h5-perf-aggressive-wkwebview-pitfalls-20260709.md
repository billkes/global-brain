# H5 壳 · WKWebView 激进性能 pitfalls

> 跨项目通用 · 首案 Quiloo `pyquy_entry.htm` 20260709

## 1. 常驻 ambient 动画 + blur

**现象**：全 App 滚动/切页发黏、发热；Instruments 里 GPU 持续占用。

**根因**：`#pyquy-ambient` 内 mesh 旋转 + 多 orb `filter:blur(48px)` + `will-change:transform` 无限动画；WKWebView 合成层成本高。

**修复（激进）**：
- 只保留静态 `linear-gradient` / `radial-gradient` 背景
- 删除或 `display:none` mesh、orb、SVG grain
- 装饰动画改为「交互触发一次」或 `prefers-reduced-motion` 路径

## 2. 列表大面积 backdrop-filter

**现象**：章页、Archive、Store 列表滚动掉帧。

**根因**：每个 `.silkItem` / `.Panel` / `.Tag` 独立毛玻璃，滚动时反复重采样。

**修复**：
- 列表项改 `#FFFBF5` / `#F0FAF8` 实色 + 轻 shadow
- 毛玻璃仅保留 Topbar / Modal / Legal 等少量层
- **必须**为 `.is-selected`、`.is-stamped` 写 `!important` 例外，避免白字消失

## 3. 自定义 scrollBrush 挂 body 不清理

**现象**：左侧出现**第二条**竖线；离开章页/进入子页仍存在。

**根因**：`document.body.appendChild(brush)` + 路由 `innerHTML` 只替换 `#pyquy-root`。

**修复**：
- 删除 scrollBrush，或 `dispatch` 前 `querySelectorAll('.scrollBrush').forEach(remove)`
- 勿与章轨 `chapterRail`、装饰 `ladderGuide` 三轨并存

## 4. 切章 / 入场 animation 带 filter:blur

**现象**：切 Tab 瞬间卡顿。

**修复**：keyframes 仅用 `opacity + translate`，去掉 `filter:blur` 与 `scale(.985)`。

## 5. Welcome Canvas 随 scroll 全量重绘

**现象**：Welcome 页滚动 CPU 尖峰。

**修复**：
- aggressive：`paintInkStain` 短路，保留墨滴 `top` 跟随
- scroll handler 用 `requestAnimationFrame` 合并

## 6. inkFxReduced 与列表入场

**现象**：开 perf 后列表项全透明。

**根因**：`bindInkListReveal` 在 reduced 时 `return`，但 CSS 仍 `animation-play-state:paused`。

**修复**：perf/reduced 分支内对 `.c-pyquy-inkList-enter` 设 `animation:none; opacity:1`。

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/Quiloo/cursor-ios-batch-Quiloo-H5交互收尾与激进性能-20260709]]
