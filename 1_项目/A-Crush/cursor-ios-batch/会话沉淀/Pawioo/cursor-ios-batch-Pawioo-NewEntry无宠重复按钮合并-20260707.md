# Pawioo New Entry 无宠空态重复按钮合并（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 产出路径 | `output/Pawioo-Flutter/Pawioo/assets/paaow_vault/` |
| 触发 | 用户截图：Journal → New Entry 无宠物时同页出现 3 个逻辑重复的 CTA |
| 结论 | 空态只保留 1 个主按钮；无宠时隐藏底部 footer |

## 现象

无宠物档案进入 `#/journal/edit`（New Entry）时同时出现：

| 按钮 | 位置 | 路由 |
|------|------|------|
| + Add pet profile | 空态卡片（主色） | `#/household/pet` |
| Go to Household | 空态卡片（次要） | `#/household` |
| + Add pet to continue | 底部 sticky footer | `#/household/pet` |

三者均指向「先建宠档案才能记 journal」，造成视觉与认知冗余。

## 修复

**文件**：`paaow_panels/paaow_render.js`、`paaow_baseline.css`

| 改动 | 说明 |
|------|------|
| `journalEditPetField()` | 移除「Go to Household」次要按钮；文案略简（去掉 "in Household first"） |
| `renderJournalEdit()` footer | `pets.length === 0` 时不渲染 `.c-paaow-form-footer` |
| CSS | 删除仅用于次要链路的 `.c-paaow-form-pet-empty-link` |

**保留行为**：
- 空态卡片内单一主 CTA：`+ Add pet profile` → `#/household/pet`
- 有宠物时 footer 仍显示 `Save move-day note`

## 设计原则（可复用）

H5 表单页 **空态 + footer 双 CTA** 易重复：若空态已给出明确下一步，footer 应仅在「可提交/可保存」时出现，勿再用 secondary 重复同一路由。

## 关键 diff 锚点

```javascript
// journalEditPetField — 无宠分支仅保留一个 data-route="#/household/pet"
// renderJournalEdit — footer 改为 pets.length ? '<div class="c-paaow-footer-bar...">' : ''
```

## 关联

- 前序空态实现：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-journal-detail与H5-UI修复-20260707]] §4（当时加了双按钮，本会话收敛）

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
