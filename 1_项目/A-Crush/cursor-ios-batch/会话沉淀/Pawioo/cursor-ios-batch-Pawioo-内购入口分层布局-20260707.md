# Pawioo · 内购入口分层布局

> 日期：2026-07-07 · 活跃包 · `h5_shell` · 前缀 `paaow`

## 背景

除 Home（经 Settings → Coin row）外，Reference / Journal / Household 等 Tab 根页缺少 `#/store` 显式入口。首轮改法：四个 Tab 根页 AppBar 统一加 coin chip + settings → 用户反馈「不是全部页面都加，请合理添加」。

## 设计原则

**内购入口 = 场景化（contextual），非全局 AppBar 挂件。**

| 原则 | 说明 |
|------|------|
| 付费能力聚合 | Store 入口靠近 Export / Auto-save 等消耗 coins 的功能 |
| 免费浏览不加 | Reference、Journal 列表等纯内容/记录页不放 store chip |
| Settings 作账户 hub | 余额展示 + 充值 CTA 集中在 Settings 正文 |
| IAP 闸门页兜底 | 余额不足时页内 CTA 或 `navigate('#/store')` |

## 最终入口矩阵

### 保留 `#/store` 入口

| 页面 | 形式 |
|------|------|
| **Household → Tools** | `settingsRow`「Coin store」列表行 |
| **Settings** | Hero「Open coin store」+ Account「Coin balance」行 |
| **Export preview** | 免费额度用尽且余额 &lt;45 时 footer「Get coins in store」 |
| **Auto-save 锁定页** | 页内「Open coin store」 |
| **publish-export / unlock-autosave** | 余额不足自动跳转 `#/store` |

### AppBar 操作（非内购）

| 页面 | AppBar trailing |
|------|-----------------|
| **Home** | settings（恢复原样） |
| **Reference** | 无（纯内容 Tab） |
| **Journal** | filter + settings（补之前缺的 settings） |
| **Household** | settings |

### 明确不加

- 全 Tab 根页 coin chip（已撤回）
- Settings / Export / Auto-save AppBar coin chip
- Reference Tab settings（非账户页）

## 包内改动

| 文件 | 要点 |
|------|------|
| `paaow_render.js` | `settingsBarAction()` / `journalBarActions()`；Household Tools 增 Coin store 行；Settings/Export/Auto-save 场景化 CTA；Store SKU 卡片重构 |
| `paaow_core.js` | `appBar({ actions[] })` 多按钮；移除未使用的 `coinBarChip()` |
| `paaow_baseline.css` | `.c-paaow-settings-store-cta`、`.c-paaow-export-store-link`、store SKU 样式 |

## 顺带修复（同批 diff）

- **Journal / Household** 原先无 settings 入口 → 现 Journal 有 filter+settings，Household 有 settings
- Flutter `pushaoSafeArea`：WKWebView `env(safe-area-inset-*)` 常为 0，pageFinished 后注入 CSS 变量

## 验收要点

1. Reference Tab AppBar 无 store/settings
2. Journal 可进 Settings，无 store chip
3. Household Tools 可见 Coin store 行
4. Settings 两处 store 入口可用
5. Export 余额不足时出现 footer CTA；足够时无多余 store 按钮

## 后续批次建议（未落 Gate）

- H5 Implementer prompt 可加一条：**IAP 入口按 Screen Inventory 的 coin 触达点实现，禁止全 AppBar 挂 coin chip**
- 可选软审计：检查 `#/store` 是否至少出现在 Settings + 一个 Tools/IAP 页

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Welcome页优化与Gate-Canon落地-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
