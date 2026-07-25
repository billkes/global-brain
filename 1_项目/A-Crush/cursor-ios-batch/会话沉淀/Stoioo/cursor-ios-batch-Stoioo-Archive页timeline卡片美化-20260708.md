# Stoioo — Archive（S16）Timeline 卡片美化（2026-07-08）

> 活跃包 · `h5_shell` · Tab3 Archive · `data_display/timeline`

## 现象

Archive 列表仅 `list-row` + 日期 sticky 头 + 红点，仅 title / `N players`，与已美化的 Scripts catalog、Detail 层级不一致；单条时页面显空。

## 方案（零新增文案 · 复用 `e.summary` / `savedAt`）

| 区域 | 实现 |
|------|------|
| 日期组 | `c-rvszp-archive__timeline` · `c-rvszp-archive__group`（gap 10px） |
| 日期头 | `c-rvszp-timeline__header--archive`：圆角胶囊 + 左 primary 竖线 |
| 条目 | `renderArchiveCard()` → `c-rvszp-panel-card--archive` |
| 卡片内容 | kicker `Saved run` · title + chevron · `formatDateTimeEnglish` · pills（players / summary） |
| 空态 | `emptyStateArchive()` + `rvszp_empty_teaser.png` |
| 详情 | 见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Archive详情CaseFileDossier美化-20260708]]（Case File Dossier 档案页） |

## 改动文件

- `assets/rvszp_vault/rvszp_entry.htm` — CSS + `renderArchiveCard` / `emptyStateArchive` / `renderArchive` / `renderArchiveDetail`

## 与他包对照

| 包 | Archive / 时间线列表 |
|----|---------------------|
| 批次默认 | 扁平 `list-row` + dot |
| Stoioo | timeline 分组 + HUD archive card（对齐 catalog card 语言） |

## 验收

- [ ] Archive Tab：日期头 + 卡片条目，非扁平 row
- [ ] 空态显示 teaser 图
- [ ] 点进详情：hero + summary 卡
- [ ] Tab 滚动条仍走 main 内滚（§10）

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Scripts列表item美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Tab根页AppBar-solid底色-20260708]]
- `data/static/component_kit/feedback/skeleton.md` §`timeline-column`（Archive 暂无首帧 skeleton）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
