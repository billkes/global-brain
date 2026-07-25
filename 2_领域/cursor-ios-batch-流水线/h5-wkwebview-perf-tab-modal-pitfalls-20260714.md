# H5 壳 · WKWebView Tab/子页卡顿与弹层层叠 pitfalls

> 跨项目通用 · 首案 Rolioo `Bright & Roll` 20260714  
> 流水线 canonical：《h5-shell-pipeline/docs/H5壳WKWebView性能与层叠规范.md》

## 1. Tab 切 Compare「进不去」

**现象**：真机点 Tab2 数秒无响应、发烫；模拟器较轻。

**根因叠加**：
- 全局 ambient 8 路 `blur` + 无限动画持续占 GPU
- `TabLayout` `mode="out-in"` 须先拆 Hub 40 格再挂 Compare
- Dock `backdrop-filter` 加重合成

**修复（Rolioo 已验）**：
- Tab 内 `keep-alive :max="3"`，去掉 `out-in`
- 功能页 ambient 静化（`:not(splash):not(welcome)`）
- Dock 改实色 `--pill-bg`

## 2. Board setup 返回 Hub「点不动」

**现象**：进 `/board/setup` 后返回，Hub 按钮全失效。

**根因**：子页路由在 `TabLayout` **外** → 离子页时 **整棵 TabLayout 卸载** → 返回全量重挂 Hub 40 格 SVG。

**修复**：
- `App.vue` 根 `keep-alive :include="['TabLayout']"`
- `TabLayout` `defineOptions({ name: 'TabLayout' })`
- `HubView.onActivated` → `refresh()`

## 3. 挑战里拍照菜单被挡

**现象**：Challenge 弹窗内点 Snap photo，Take Photo / Library 在卡片后面。

**根因**：`MediaSourceSheet` z-index 130 < `event-veil` 140。

**修复**：`:root` 定义 z 阶梯；**media = 200 > event = 140 > sheet = 130**。

## 4. 系统 audio 控件露馅

**现象**：iOS 原生 `<audio controls>` 与游戏 UI 风格割裂。

**修复**：`AudioPlayer.vue` 隐藏原生标签 + 品牌播放条；`h5_deflavor_audit` 禁 `<audio controls>`。

## 5. Teleport 弹层边缘挡点击

**现象**：开着 picker / photo sheet 切 Tab 或子页后偶发点不动。

**修复**：`onDeactivated` 关 `pickerOpen` / `photoSheetOpen` / `dismissLiveOverlays()`。

## 6. 其他

| 项 | 要点 |
|----|------|
| BoardLive 首进 | `hydrate()` → `nextTick` + `rAF` |
| scene | `router.afterEach` 统一 `board/*` → `board` |
| backdrop | TopBar / 遮罩用不透明渐变替代 blur |
| CDN | 另见 [[h5-shell-CDN真机Load-timeout-pitfalls-20260714]] |

## 加工自检（真机）

→ 完整勾选表见 **[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组K-WKWebView真机性能/SKILL]]**（K1–K8）

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- **事故报告**：[[2_领域/App-Store-审核风控/h5-shell-事故报告-Rolioo-WKWebView性能-20260714]]
- [[2_领域/cursor-ios-batch-流水线/h5-perf-aggressive-wkwebview-pitfalls-20260709]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-CDN真机Load-timeout-pitfalls-20260714]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Rolioo/会话-Rolioo-WKWebView性能与风味-20260714]]
