# h5-shell-pipeline · Meowio H5 打磨：Settings 对比度 · Journal 成就 · Bridge Plaza

> 2026-07-17 · batch TEST-0714 · 活跃包 Meowio-Swift · `h5_swift_shell`

## 背景

Meowio H5 在 preview.tabs 游戏风 pivot 与 build.agent 产出后，继续打磨 Tab 内功能页与 Settings 栈页。用户反馈集中在：**Settings 深浅模式对比度不足**、Legal 图标空白、列表 icon 贴边、Version 与 TabBar 重叠；同期完成 Journal 每日任务扩展、成就系统、Photo Wall 弹窗动效、Snap Status 卡片裁切、Bridge Plaza 入口收敛。

## 诉求摘要

| 主题 | 用户意图 |
|------|----------|
| Settings 对比度 | 浅/深模式下分组标题、副标题、Legal 图标、Version 可读 |
| Journal | 扩展每日任务 + 成就系统 + 页面美化 |
| Bridge Plaza | 生产隐藏入口（Version 长按）+ 开发显式入口（Settings → Developer） |
| Photo Wall | 菜单/详情弹窗过渡与样式 |
| Snap Status | Studio 卡片底部内容被裁切 |

## 已完成

### 1. Settings 深浅模式对比度（本次收尾）

**根因**

1. `.c-nwmkh-settings-row` 使用 `color-mix(..., #fffefb)`，深色模式下仍偏亮、与壁纸混叠
2. Settings 页无实色铺底，Ambient 壁纸穿透
3. `router.afterEach` 未包含 `settings`，进入 Settings 时 scene 仍为 `profile`，背景未弱化
4. Legal 行 SVG symbol（`nwmkh-mark-list` 等）在 `index.html` 缺失 → 图标空白

**修复**

| 层 | 改动 |
|----|------|
| Token | `:root` / `@media (prefers-color-scheme: dark)` 增加 `--nwmkh-settings-*`（page-bg、row-bg/border、label/muted/version 文字、shadow/highlight） |
| 布局 | `SettingsView.vue` 根节点 `settings-page`；`.settings-page .page-shell.settings-top` 实色 `#FCF8F2` / `#1A1412` + TabBar 底部留白 |
| 组件 | row / wallet card / icon / version pill 改用 settings token；去掉硬编码浅色 mix |
| 场景 | `router/index.ts` 的 `afterEach` 加入 `settings`；`game.css` 对 `data-nwmkh-scene='settings'` 降低 wallpaper 与 ambient 层 opacity |
| 图标 | `index.html` 补全 `nwmkh-mark-list`、`chevron-right`、`delete`、`warning-circle` |
| TopBar | 仅 chevron 返回；settings 页 TopBar 与 page 同色混底 |

**关键路径**

- `Meowio/h5/src/styles/global.css`
- `Meowio/h5/src/styles/game.css`
- `Meowio/h5/src/views/SettingsView.vue`
- `Meowio/h5/src/router/index.ts`
- `Meowio/h5/index.html`

**验证**：`npm run build` ✅；iOS 壳需重新 build 并同步 `dist/index.html`。

### 2. Bridge Plaza 入口

| 入口 | 路径 | 说明 |
|------|------|------|
| 设置页 | Log Tab 右上角齿轮 → `#/settings` | `GameAppBar` 默认 `showSettings: false`，仅 `ProfileView` 设 `:show-settings="true"` |
| 开发 | Settings → Developer → Bridge Plaza | `H5_PLAZA_DEV_ENTRANCE_*` 标记 |
| 生产隐藏 | Settings 底部 Version 长按 3s | `#/plaza`（`usePlazaEntrance.ts`） |

相关：`GameAppBar.vue`、`TabLayout.vue`、`ProfileView.vue`、`SettingsView.vue`、`SettingsView.logic.ts`、`composables/usePlazaEntrance.ts`

### 3. Journal 每日任务 + 成就

- **每日任务 5 项**：feed / pet / wash或groom / capture / health log
- **成就**：`store/achievementCatalog.ts`、`store/achievements.ts`；`data.ts` hook 统计与解锁
- **UI**：`JournalView.vue` 重写 + `game.css` journal/achievement 样式块

### 4. Photo Wall / Snap Status

- `PolaroidWallOverlays.vue`：`wall-menu-modal` / `wall-detail-modal` 过渡
- `game.css`：`.studio-wall-menu-*` 美化；Snap Status `--snap-care-row-h: 42px`，去掉固定 max-height，改 min-height 自适应

### 5. Settings 其他（同会话前期）

- `TopBar.vue`：去掉 Back 文字
- row padding、icon 橙色底、Legal 行 `--primary` icon class（global.css）

## 未做 / 后续

- 未 git commit（用户未要求）
- `sections/css/settings-menu.css.frag` 流水线 scaffold 未同步（当前以 `global.css` 手改为准，下次 scaffold 同步时注意覆盖）
- Settings 对比度模式可沉淀为 checklist 项（Ambient 栈页必须实色 panel + scene 路由 + 禁硬编码 `#fff*` mix）

## 关联 pitfalls（只读引用，未新建顶层）

- [[2_领域/cursor-ios-batch-流水线/h5-design-anti-saas与ambient-canvas-pitfalls-20260713]] — Ambient 与内容层分离
- [[2_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]] — 栈页 inset / Version 与 TabBar
- [[2_领域/cursor-ios-batch-流水线/h5-icon-sprite与uupm-brief桥接-pitfalls-20260713]] — SVG symbol 缺失

**提纯判定**：Settings 硬编码浅色 mix + scene 遗漏属 H5 壳共性候选，但本次仅在 Meowio 落地验证，**不满足 ≥2 项目同 fix**，留 `_sessions/` 不写 `2_领域/` 顶层。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
