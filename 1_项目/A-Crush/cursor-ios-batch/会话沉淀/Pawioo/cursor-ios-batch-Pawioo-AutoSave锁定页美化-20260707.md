# Pawioo · Auto-save 锁定页美化

> 日期：2026-07-07 · 活跃包 · `h5_shell` · 前缀 `paaow` · 路由 `#/household/auto-save`

## 背景

用户反馈 **Auto-save rules** 锁定态页面「过空荡」：标题 + 两行文案 + 两个按钮堆在顶部，下方约 60–70% 为空白 cream 背景，缺乏层次与价值说明。

## 现象

| 项 | 锁定态（改前） |
|----|----------------|
| 布局 | `.c-paaow-empty` 顶对齐，无 scroll / parallax |
| 内容 | 标题、一句 unlock 说明、Primary + Secondary 按钮 |
| 空白 | 大面积无装饰、无功能清单、无余额上下文 |

## 方案

对齐 Settings / Coin Store 的 **hero + section card** 语言，锁定态改为可滚动全页：

1. **Parallax 底纹** — `.c-paaow-parallax-bg`（与 Settings / Store 一致）
2. **Hero 渐变卡片** — 设置图标 + 🔒 角标、Premium badge、标题、副文案、`120 coins · lifetime access` 价格 pill
3. **What's included** — 四条功能行（per-pet / move-day nudges / custom intervals / one-time unlock）
4. **余额条** — 当前 coin；不足 120 时 `.c-paaow-autosave-balance-value--low` 红色
5. **底部操作区** — Unlock + Open coin store + 脚注说明
6. **解锁态顺带统一** — 顶部状态卡片 + feature 行列表 + Add rule 按钮样式

## 包内改动

| 文件 | 要点 |
|------|------|
| `paaow_panels/paaow_render.js` | 新增 `autoSaveFeatureRow()`、`renderAutoSaveLocked()`；`renderAutoSave()` 锁定/解锁分支重构 |
| `paaow_baseline.css` | 新增 `.c-paaow-autosave-*` 组件族（hero / features / balance / actions / unlocked / empty） |

## 复用模式（单包 UI，未提纯）

- **IAP 闸门页** 不宜再用裸 `.c-paaow-empty` 顶对齐；应参考 Store hero + Settings KPI + Welcome trust list 的组合
- **功能清单** 用 icon + title + sub 三行 cell，与 `.c-paaow-settings-row` / chart empty callout 同级视觉

## 验收要点

1. `#/household/auto-save` 锁定态：hero + 四条 included + 余额 + 双按钮，页面纵向有内容填充
2. 余额 &lt; 120 时余额数字为 danger 色
3. Unlock / Open coin store 行为与改前一致（`unlock-autosave` / `#/store`）
4. 解锁后：Active rules 卡片列表 + Add rule 可用

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购入口分层布局-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
