# Stoioo — Archive Detail Case File Dossier 美化（2026-07-08）

> 活跃包 · `h5_shell` · S16 Archive Detail · 延续 Legal `case-file-dossier` 视觉语言

## 现象

Archive Detail 仅 hero + 单张 summary 卡，大片留白；summary 仅显示 `adapted`，信息层级与 Script Detail / Legal Dossier 不一致。

## 方案（零新增文案 · 复用既有 section 标题）

| 区块 | 实现 |
|------|------|
| 档案头 | `c-rvszp-archive-detail__dossier`：`STOIOO ARCHIVE` · `ARCH-XXXX` 文件号 · 印章 `Saved` · 左 rail · 角标 |
| 统计 HUD | 3 列 grid：players / scenes / runtime（timer 图标） |
| Adaptation summary | 纸质档案卡 + timeline 图标；有模板则显示 `TEMPLATES[].name` |
| Stage Templates | 有 `templateId` 时复用 Script Detail tpl 块 |
| Flow Overview | `resolveArchiveContext` 关联 adaptation → 最多 5 个 flow-row |
| Saved run 台账 | 日期 + `formatDateTimeEnglish` · 时间 + players（图标行） |
| 源剧本卡 | `panel-card--script--archive-source` → `data-action="script-detail"` |

## 数据增强（向后兼容）

`saveAdaptation` 归档字段追加：

```text
adaptedId, scriptId, nodeCount, totalSec
```

旧条目经 `resolveArchiveContext(e)` 回查：`adaptedId` → title+playerCount+savedAt 最近匹配 → catalog title 匹配。

## 改动文件

- `assets/rvszp_vault/rvszp_entry.htm` — CSS（`archive-detail__*`）· `resolveArchiveContext` · `formatTimeEnglish` · `renderArchiveDetail` · `saveAdaptation`

## 与他包对照

| 包 | Archive Detail |
|----|----------------|
| 批次默认 | 扁平 hero + summary 一行 |
| Stoioo | Case File Dossier 档案页 + HUD stats + flow 快照 + 源剧本入口 |

## 验收

- [ ] 档案头含文件号与印章，非单调双卡
- [ ] stats / summary / ledger 填满首屏
- [ ] 有 adaptation 时显示 Flow Overview
- [ ] 底部源剧本卡可进 Script Detail
- [ ] 新保存 adaptation 详情含 scenes/runtime；旧条目回查仍可用

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Archive页timeline卡片美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Legal弹窗CaseFileDossier差异化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ScriptDetail丰富化-20260708]]
- 骨架屏：`data/static/component_kit/feedback/skeleton.md` §参考实现 Stoioo（Tab1/2 已验收；Archive 无首帧 skeleton）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
