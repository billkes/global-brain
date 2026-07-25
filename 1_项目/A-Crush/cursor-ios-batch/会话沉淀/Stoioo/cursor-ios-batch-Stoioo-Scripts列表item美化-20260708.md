# Stoioo：Scripts 列表 item 美化（S04 catalog card）（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · S04 Script Catalog · `renderScripts()` / `renderScriptCatalogCard()`

## 现象

Scripts Tab 列表 item 仅 title + 一行「players · nodes」，卡片偏平、右侧留白大，与已美化的 Detail / Welcome 层级不一致。

## 修复摘要

**新增 `renderScriptCatalogCard(s)` + CSS modifier `c-rvszp-panel-card--script`**

| 元素 | 内容 |
|------|------|
| Kicker | `s.tone`（10px uppercase primary） |
| 标题行 | title + chevron（`rvszp-mark-back` 旋转 180°） |
| Teaser | `synopsis` 两行 `-webkit-line-clamp:2` |
| Meta pills | 人数 / 场景 / `formatDurationMin(scriptRuntimeSec)` / difficulty |
| Adapted | 右上角 badge，不挤标题 |
| 视觉 | 轻渐变 + shadow + outline；去掉 item 间 `divider` |

**数据**：复用 `seedCatalog` 已有 `tone` / `synopsis` / `difficulty` + Detail 页 helper（`recommendedPlayers` · `scriptRuntimeSec`）。

**骨架屏同步**：`skeletonScriptCard()` 升级为 kicker + title + 双行 teaser + pill×3；`min-height` 72→120px，与真卡对齐防跳屏。

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ScriptDetail丰富化-20260708]]（catalog 字段与 helper 同源）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- `data/static/component_kit/feedback/skeleton.md` §参考实现 Stoioo（script-card 行已更新）

## 反模式

- 列表仅 title + 一行 meta（S04 信息密度不足）
- 美化 catalog  card 后 skeleton 仍双行 72px（850ms 跳屏）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
