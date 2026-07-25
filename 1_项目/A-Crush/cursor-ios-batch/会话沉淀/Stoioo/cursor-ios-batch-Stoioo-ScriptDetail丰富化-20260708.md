# Stoioo：Script Detail（S05）丰富化与骨架屏组件规范补全（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · S05 Script Detail · `feedback/skeleton`

## 1. Script Detail 丰富化

### 现象

`/scripts/:id` 详情仅 3 张极简 `panel-card`（synopsis + Flow + Role 各一行），中间大面积留白，与 `视觉蓝图.md` S05（160pt Hero + meta chips + 分区）差距大。

### 修复摘要

**`renderScriptDetail()` + CSS（`rvszp_entry.htm`）**

| 区块 | 内容 |
|------|------|
| Hero | `tone` kicker + synopsis + `hook` + meta pills（人数 / 场景 / 总时长 / 难度 / Adapted） |
| Flow Overview | 前 6 scene 预览（`formatSceneSec` + roleSlot）；超出显示 +N more |
| Role Slots | min–max 人数 chip 网格，推荐人数高亮 |
| Stage Templates | `TEMPLATES` 前 3 项 + grid 图标 |
| What You Get | passcode / timer / export 三条特性（SVG mark） |
| Footer | 辅助文案 + Adapt CTA；`c-rvszp-page--script-detail` 底 padding |

**辅助函数**：`formatDurationMin` · `formatSceneSec` · `scriptRuntimeSec` · `recommendedPlayers` · `defaultNodes` 前移

**`seedCatalog()`** 增字段：`tone` · `hook` · `difficulty`（本地已缓存 catalog 可能缺字段，有 fallback）

### 验收

- 进入 Petal & Poison 详情：Hero + 4 卡片区 + footer，无大块空白
- 已适配剧本显示 Adapted badge
- 子页无风味滚动条：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-子页风味滚动条去风味-20260708]]

---

## 2. 骨架屏组件规范补全（用户满意 · 回写 canonical）

Stoioo Tab1/Tab2 骨架差异化已在 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]] 实现；本次将 **组件级 DOM/尺寸/builder 表** 正式写入流水线 canonical：

**文件**：`Stoioo/data/static/component_kit/feedback/skeleton.md`

补全章节：
- §h5_shell 页级变体（catalog / run-row）
- §两阶段 reveal 机制（sessionStorage + 850ms dispatch）
- §包级品牌差异化（禁 generic row 跨 Tab）
- §参考实现 Stoioo（CSS class · builder · 尺寸对照真页）

跨包 pitfalls 已有：[[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §8–§9

---

## 反模式

- S05 仅三行 panel-card 当详情页（违背视觉蓝图 Hero + sections）
- 多 Tab 共用 `skeletonRows(n)` 三灰条（批次同质，见 pitfalls §9）
- skeleton 与真实内容同帧拼接（骨架常驻，见 pitfalls §8）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
