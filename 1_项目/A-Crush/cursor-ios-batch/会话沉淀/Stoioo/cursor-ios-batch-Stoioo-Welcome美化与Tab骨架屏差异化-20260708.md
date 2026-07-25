# Stoioo — Welcome 美化与 Tab 骨架屏布局/外观差异化（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `rvszp` · Tab1 Scripts / Tab2 Sessions

## 背景

Welcome 首屏偏素、hero 占位感强；Tab1/Tab2 骨架屏与 Naiioo 同为 kit 默认「3×72px 灰 shimmer 横条」，批次内视觉同质。

## 1. Welcome 美化（零新增文案）

| 区域 | 要点 |
|------|------|
| Hero | 渐变底 + hex 内描边；`saturate(0.82)`；与 card 间距 12px |
| Card | 落地 `glass-hud-card`：blur、左 bid-green rail、加大 padding |
| Trust | 原两条 bullet → HUD 条目卡片 + 圆点 |
| Legal 区 | 包进 `legal-zone` 面板；链接下划线；checkbox 24px |
| CTA | fixed pinned 保留；渐变加深 + 顶部分隔线；启用态 shadow |
| 页面 | `100dvh` 锁高、card 内滚 |

**文件**：`rvszp_entry.htm` Welcome CSS + `renderWelcome()` 结构（`legal-zone` 包裹）

## 2. Tab 骨架屏差异化

### 问题

| Tab | 旧实现 | 与 Naiioo 同质点 |
|-----|--------|------------------|
| Scripts | `skeletonRows(3)` | 同款 row × N、850ms、硬编码 `#252d3a` |
| Sessions | `skeletonRows(2)` | 同上 |

### 方案（机制不变 · 表达层差异化）

**不变量**（§8 两阶段）
- `shouldRevealSkeleton` + `markSkeletonShown` + `sessionStorage rvszp_sk_*`
- 首帧**仅** skeleton；`afterMount` → `scheduleSkeletonReveal` 850ms → `dispatch()`
- Scripts 搜索 debounce + focus restore 不动

**Tab1 — `hud-panel-catalog`（`skeletonScriptsPage`）**
- search 44px + chip ×4 + panel-card ×2（左 3px primary rail + 双行 shimmer）

**Tab2 — `scene-run-row`（`skeletonSessionsPage`）**
- list-row ×2（12px dot pulse + 双行文本条，min-height 72）

**外观**
- 删除 `#252d3a`；`rvszp-sk-scan` bid-green 斜向 shimmer
- 深浅主题走 `--rvszp-*` token

### 改动文件

| 文件 | 要点 |
|------|------|
| `rvszp_entry.htm` | skeleton CSS modifier；`skeletonScriptsPage` / `skeletonSessionsPage` |
| `本包视觉锁.json` | `skeletonSpec`：`hud-panel-catalog` / `scene-run-row` / `bid-green-scan` |

### 与他包对照

| 包 | Tab 骨架范式 | 动画 |
|----|--------------|------|
| Naiioo | 两 Tab 共用 `c-*-skeleton--row` ×3 | 水平 gray shimmer |
| Stoioo | Tab1 catalog / Tab2 run-row **分 builder** | bid-green scan |

## 3. 组件规范落盘

已回写 canonical：`data/static/component_kit/feedback/skeleton.md`（§h5_shell 页级变体 · §两阶段 · §包级品牌差异化 · **§参考实现 Stoioo** 组件级 DOM/尺寸表）。

Filter 弹窗：`data/static/component_kit/patterns/filter_panel.md` §`gavel_dialog`（本会话后续 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Filter弹窗Gavel美化-20260708]]）。

跨包 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §9。

Welcome 空间续改：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome空间分配与hero展现续改-20260708]]。

## 验收

- [x] `verify_h5_welcome_canon` PASS
- [ ] 冷启动：Tab1 catalog 骨架 → Tab2 run-row 骨架，形态互异且 ≠ Naiioo 三横条
- [ ] 850ms 切换无明显高度跳变
- [ ] 同会话再进 Tab 无 skeleton

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Legal弹窗CaseFileDossier差异化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Skeleton骨架屏与搜索框修复-20260708]]
- [[2_领域/cursor-ios-batch-流水线/component-kit-流水线规范]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
