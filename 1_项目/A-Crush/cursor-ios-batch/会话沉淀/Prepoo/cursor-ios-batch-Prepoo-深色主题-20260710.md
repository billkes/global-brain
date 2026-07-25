# Prepoo · H5 深色主题

> 日期：2026-07-10  
> 工作区：`/Users/ios-dev/Desktop/Prepoo-Swift/Prepoo/h5`  
> 触发：用户反馈 H5 缺少深色主题 → 实现 → 拆分 3 次提交 → `/hukess-end`

## 背景

Prepoo H5 仅有浅色 `:root` CSS 变量，无 `prefers-color-scheme` / 手动切换。同型包 **Mockoo** 已有 `useTheme` + `data-theme` 方案，本次按该先例补齐。

## 交付摘要

| 模块 | 结论 |
|------|------|
| **主题引擎** | `composables/useTheme.ts`：Light / Dark / System；`document.documentElement.dataset.theme` |
| **持久化** | `FamilySettings.theme?: ThemePreference`（IndexedDB settings） |
| **CSS** | `:root[data-theme='light']` + `:root[data-theme='dark']` 全套 token；`color-scheme` |
| **首屏** | `index.html` 内联脚本按系统偏好先设 `data-theme`，避免闪白 |
| **设置页** | Settings → Appearance 三 chip 切换 |
| **组件** | `DeskBg` 深色降透明度 · `TabBar` 用 `--tab-bar-bg` · 日历/列表分隔线改 CSS 变量 |
| **数据层** | `exportSchema.parseSettings` 支持可选 `theme` 枚举校验 |
| **默认** | 新用户 Setup 写入 `theme: 'system'` |

## 关键路径

- `h5/src/composables/useTheme.ts`
- `h5/src/styles/global.css`
- `h5/src/views/me/SettingsView.vue`
- `h5/src/main.ts` · `h5/index.html`
- `h5/src/types/index.ts` · `h5/src/utils/exportSchema.ts`

## Git 提交（Prepoo-Swift · `feature/ios_1.0.0内购`）

| 提交 | 说明 |
|------|------|
| `e698cf5` | feat(h5): 新增深色主题基础设施 |
| `fddc993` | feat(h5): 完善明暗主题样式与组件适配 |
| `c3a0d11` | feat(h5): 设置页支持主题切换并同步数据层 |

## 跨包复用

- 先例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Mockoo]]（Mockoo `useTheme` + Settings Appearance）
- 共性沉淀：[[2_领域/cursor-ios-batch-流水线/h5-dark-theme-pitfalls-20260710]]

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
