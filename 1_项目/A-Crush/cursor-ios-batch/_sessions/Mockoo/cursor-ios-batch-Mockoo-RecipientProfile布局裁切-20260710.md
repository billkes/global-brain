# Mockoo Recipient Profile 布局裁切修复

> 2026-07-10 · h5_swift_shell · People · PersonProfileView · 活跃批次 task.csv

## 背景

用户截图反馈 **Recipient Profile**（Camille）中央白卡片右侧文字被裁切：relation / style tags / birthday / notes 只露出片段（如 `family`、`cozy`、`Birthda`、`1994-0`、`Hoste`…）。

## 根因

| # | 问题 |
|---|------|
| 1 | `.person-profile__hero` 横向 `display:flex`，左侧 `PersonAvatarPicker`（头像 + Choose/Take/Remove 按钮）占宽，右侧详情列无 `min-width:0`，flex 子项默认 `min-width:auto` 导致文字不换行、溢出卡片 |
| 2 | scoped 样式 `:deep(.avatar-picker*)` 指向**已废弃类名**；实际组件为 `MediaImagePicker`，类前缀 `media-image-picker*`，深度样式未生效 |

## 修复

**文件**：`Mockoo-Swift/Mockoo/h5/src/views/people/PersonProfileView.vue`

1. 卡片改 **纵向布局**（`flex-direction: column`）：头像区在上、详情全宽在下，避免窄屏横向挤压
2. `:deep()` 选择器对齐 `media-image-picker--avatar` / `__thumb` / `__actions`
3. 详情区 `.person-profile__details` 加 `min-width: 0`；meta / notes 加 `overflow-wrap: anywhere`
4. 执行 `npm run build:ios` → `ios/Mockoo/Mockoo.html`

## 复用要点

| 勿 | 宜 |
|----|-----|
| flex 行内并排「宽控件 + 长文本」且无 `min-width:0` | 移动页优先纵向堆叠，或文本列 `flex:1; min-width:0; overflow-wrap:anywhere` |
| `:deep()` 沿用旧 BEM 前缀 | 改组件后同步 grep 类名（本包 `avatar-picker` → `media-image-picker`） |

## 关联组件

- `PersonAvatarPicker.vue` → `MediaImagePicker.vue`（`variant="avatar"`）
- Demo 数据：`demo.ts` → `starter-camille`

## 导航

- [[索引-Mockoo]]
- [[MOC-cursor-ios-batch]]
