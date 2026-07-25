# Pawioo · 内购页点击 / 加载态 / 差异化重构

> 日期：20260707 · 活跃包 · `h5_shell` · 工作区 `output/Pawioo-Flutter/Pawioo/`

## 背景

Coin Store 真机/Simulator 验收反馈：

1. 商品 tile 点击无反应
2. 进入页无加载态 / 加载动画不动
3. 需将测试用 `311400` 改回 catalog 权威 `Settle00`，并完成内购页布局与主题差异化

## 问题根因

| 主题 | 根因 |
|------|------|
| **点击无反应** | `paaow_entry.htm` 的 `blockFastDoubleTap` 在 scroll/跳转后 320ms 内 `preventDefault(touchend)` → iOS 无 synthesized `click`；另 H5 `311400` 与 Flutter `Settle00` 不一致时 Bridge 拒购 |
| **无加载态** | `loadCatalog()` 未展示 catalog loading UI |
| **加载不动** | 进度条动画写在 `::after` 伪元素，WKWebView 动态插入 DOM 时常不触发；`queryProducts` 过快时首帧未绘制 |
| **商品 ID** | 测试包曾用 `311400`，正式 catalog / `task.csv` 首码为 `Settle00`，须 H5 + Flutter 双端对齐 |

## 修复与重构

### A. 交互与 IAP 链路

| 文件 | 变更 |
|------|------|
| `paaow_entry.htm` | `blockFastDoubleTap` 跳过 `button/[data-product]/[data-route]` 等交互节点；`[data-product]` 增加 `touchend` 兜底 |
| `paaow_core.js` | `store.showCatalogLoading/hideCatalogLoading`；双 rAF 后再 `queryProducts`；`refreshView` 用 `[data-role="coins/price"]` |
| `paaow_dock_ao_credit.dart` | 首 SKU `Settle00`（与 `iap-catalog.generated.md` 一致） |

### B. 加载视觉

- 真实 DOM：coin 旋转 + 进度条 `<span class="…-bar-fill">` + 文字三点弹跳
- 每次进入重建 loading innerHTML，避免 WebView 缓存旧结构

### C. 布局差异化（铁律：双专区、不同形态）

| 区块 | 形态 |
|------|------|
| **Wallet Hero** | 六边形 coin 徽章 + 余额 + 45/120 用途胶囊 |
| **Standard** | 3 列 **Hex mosaic**（`c-paaow-store-hex`） |
| **Limited** | 横向 **Promo ticket**（穿孔边 + 折扣角标 + 原价/现价） |

### D. 商品 ID 决策链

1. 会话中曾按测试包改回 `311400`
2. 用户明确要求改回 **`Settle00`** 后再做差异化 → 以 `iap-catalog.generated.md` / Flutter catalog 为准

## 关键文件

- `assets/paaow_vault/paaow_entry.htm`
- `assets/paaow_vault/paaow_panels/paaow_core.js`
- `assets/paaow_vault/paaow_panels/paaow_render.js`
- `assets/paaow_vault/paaow_baseline.css`
- `lib/.../paaow_dock_ao_credit.dart`

## 验证清单

- [ ] 进入 Coin Store 见 loading 动画（coin 转 + 条滑动）
- [ ] catalog 就绪后 hex / ticket 可点，出现 Processing 遮罩
- [ ] 首档 productId 为 `Settle00`，Flutter Bridge 不拒购
- [ ] scroll 后点击仍有效；购买/加载后 `refreshView` 不回顶

## 关联领域笔记

- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §8
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §6–§7
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页自动回顶修复-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
