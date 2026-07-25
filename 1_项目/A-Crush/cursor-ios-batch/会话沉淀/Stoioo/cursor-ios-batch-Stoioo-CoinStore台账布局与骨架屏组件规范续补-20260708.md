# Stoioo — Coin Store 台账布局差异化 + 骨架屏组件规范续补（2026-07-08）

> 活跃包 · `output/Stoioo-H5/Stoioo/` · `h5_shell` · 前缀 `rvszp`

## 1. Coin Store 布局差异化（仅拓扑 · 外观 token 保留）

### 现象

Scene Vault 外观（HUD hero、locker 色形、ticket 票券）已落地，但 **Regular Packs 仍为 2×6 均匀网格**，与批次内其他包拓扑同质；用户要求 **只改布局、不改 IAP 逻辑与文案**。

### 方案

| 区块 | 旧拓扑 | 新拓扑 |
|------|--------|--------|
| Hero | 居中纵排 | 横向 HUD：左 balance + sub，右 Free actions chip |
| 区块顺序 | Regular → Limited | **Limited（01）→ Regular（02）** |
| Limited | 横滑 ticket rail | 同结构 + `scroll-snap-type:x mandatory` |
| Regular | `grid 1fr 1fr` locker tile | **Case Ledger List**：单列 panel，行内 `coins \| COINS \| price pill` + 分隔线 |

### 改动文件

| 文件 | 要点 |
|------|------|
| `assets/rvszp_vault/rvszp_entry.htm` | CSS：`.c-rvszp-store__ledger*`、hero `__hero-body`；JS：`renderStoreModal()` 类名与 DOM 顺序 |
| `本包视觉锁.json` | `storeSpec.regularVariant` → `case-ledger-list` |

### 不变量

- `IAP_REG` / `IAP_PROMO`、`data-action="purchase"`、`bindStoreGuard` 滑动防误触、`handlePurchase` / portal / history
- `.c-rvszp-store__scroll` 内滚；Limited 横滑不误触购买

### 验收

- [ ] Settings → Coin Store：Limited 在上、Regular 台账在下
- [ ] Regular 为单列横排行，非 2 列网格
- [ ] Hero 左余额右 chip；Limited 横滑 snap；长 Regular 列表在 scroll 内滚动

---

## 2. 骨架屏组件规范续补（用户满意 · 回写 canonical）

Tab1/Tab2 页级差异化已在 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]] 实现并验收满意。后续 **Scripts catalog card 美化**（[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Scripts列表item美化-20260708]]）升级了 `skeletonScriptCard()`，本次将 **组件级 DOM/尺寸表** 与 canonical 对齐。

**文件**：`data/static/component_kit/feedback/skeleton.md`

| 章节 | 续补内容 |
|------|----------|
| §参考实现 Stoioo · 变体 A | `skeletonScriptCard()` 完整 DOM：kicker + title + teaser×2 + pill×3 |
| 同上 | `min-height:120px`（镜像 `c-rvszp-panel-card--script`） |
| 同上 | CSS modifier 表：`--teaser` / `--teaser2` / `--script-meta` / `__pill` |
| §验收（page_mirror） | Tab 间形态互异、850ms 无跳屏、同 session 不再 skeleton |

跨包 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §8–§9

---

## 反模式

- Coin Store Regular 仍用 2-col grid（批次同质，即便 HUD 上色）
- 美化 catalog 真卡后 skeleton 仍 72px 双行（850ms 跳屏）
- 改 store 布局时动 `IAP_*` 或去掉 `bindStoreGuard`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Scripts列表item美化-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
