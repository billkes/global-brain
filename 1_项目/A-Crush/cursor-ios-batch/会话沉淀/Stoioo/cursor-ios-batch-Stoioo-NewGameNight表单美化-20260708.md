# Stoioo：New Game Night 表单页美化（方案 A）（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · 路由 `#/sessions/new` · `patterns/form_builder`

## 现象

New Game Night 页仅两张分散 `panel-card`：Night title 裸 `<label>`；Adapted script 用 `list-row` + `entry-chip--selected` 混用，选中项呈大块绿框；中间大面积留白；`Free actions remaining` 埋在卡片底部，与 Scripts/Adapt 页视觉层级不一致。

## 根因

| 层 | 说明 |
|----|------|
| 结构 | 双卡 `form-section` + 无页级 intro，信息密度低 |
| 组件 | 单选误用 `c-rvszp-list-row` 叠 `c-rvszp-entry-chip--selected`，非 chip 语义 |
| 数据展示 | 仅 `title (5p)`，无 scenes / 时长 / synopsis / template |
| 配额 | 未走 footer hint 模式（Adapt / Script Detail 已有先例） |

## 修复（方案 A）

**文件**：`Stoioo/assets/rvszp_vault/rvszp_entry.htm`

### 布局

1. **Intro** — 复用 `c-rvszp-adapt-intro`：kicker `Plan tonight`、lead、summary（flow 数 + free actions / 40 coins）
2. **单卡表单** — `c-rvszp-panel-card c-rvszp-new-session-form` 合并 Night title + flow 选择 + preview
3. **字段** — Night title 用 `c-rvszp-adapt-field` + `adapt-field__control`
4. **Flow 选择** — 多个 adaptation：`c-rvszp-new-session-chips` + `entry-chip` + `pick-adapt`；单个：仅 label + preview
5. **Preview** — `renderNewSessionAdaptPreview(ad)`：tone kicker、标题、synopsis 两行、meta pills（players / scenes / runtime / templateId）
6. **Footer** — `c-rvszp-script-detail__footer-hint` + Create Session；无 adaptation 时 empty state + Browse Scripts，隐藏 CTA
7. **空态** — `emptyState` + `data-route="/scripts"`

### 新增 helper / CSS

- `adaptRuntimeSec(ad)` — 从 adaptation nodes 累加时长
- `newSessionFooterHint()` — free remaining 或 40 coins 文案
- `.c-rvszp-page--new-session`、`.c-rvszp-new-session-form`（禁 panel-card :active 缩放）、`.c-rvszp-new-session-adapt*`

### 交互不变

- `pick-adapt` → `uiState.newSessionAdapt` + `router.dispatch()`
- `create-session` → 仍校验 `#rvszp-night-title` + adaptation id

## 组件规范落盘

已回写 `data/static/component_kit/patterns/form_builder.md` §h5_shell `new_session` 变体（intro + 单卡 + adapt preview + footer hint）。

## 反模式

- 单选列表用 `list-row` + 其他组件的 `--selected` 修饰符
- 表单 `panel-card` 不设 `:active{transform:none}`（输入聚焦时整卡缩放）
- 配额文案埋在卡片内而非 pinned footer hint

## 验收

- 进入 New Game Night：intro + 单卡（title + preview pills）+ footer hint
- 多 adaptation 时 chip 切换 preview 更新
- 无 adaptation：empty + Browse Scripts，无 Create 按钮

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-AdaptFlow上下文与Scene可读性-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Scripts列表item美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
