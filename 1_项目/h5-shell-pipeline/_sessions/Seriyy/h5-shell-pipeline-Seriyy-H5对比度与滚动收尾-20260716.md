# h5-shell-pipeline — Seriyy H5 对比度与滚动收尾（20260716）

> 工作区：`h5-shell-pipeline/output/Seriyy-Swift/Seriyy/h5/`  
> 包名：Seriyy · 前缀 `turcd` · `h5_swift_shell` · batch TEST-0714  
> 主题：收藏匣 · Glow & Keep

## 摘要

四 Tab 大改版后续：深色/浅色壁纸上对比度补强、Settings 语义图标、Export Story 自定义日期与过滤、Plaza 入口、Tab1/2/4 与栈页（Export / Plaza / Settings）滚动修复。

---

## 1. 深色模式对比度（壁纸浅色中心区）

**现象**：Welcome、Vault、Album Usage、Stats 等页文字/图表直接压在 Agent 壁纸浅色「纸面」区，灰字几乎不可读。

**做法**（`app-pages.css` / `gallery-hub.css`，**不改** `global.css` THEME 块）：

| 页面 | 要点 |
|------|------|
| Welcome | 整页内容加不透明深色面板 |
| Vault / Stats header | 标题区 + 筛选条 scrim |
| Album Usage | 整页内容区深色卡片 |
| Stats 深色 | 图表卡片底、KPI、Leaderboard 分数 `#93C5FD`（提高优先级覆盖 `--chart` 深蓝） |
| TabBar 未激活项 | 提亮 `#F1F5F9` |

**浅色 Stats 单独处理**：`@media (prefers-color-scheme: light)` 独立块；`chartTheme.ts` 浅色轴标签改 `#334155` / `#475569`，`useChartTheme()` 响应系统主题切换。

---

## 2. Settings 语义图标

| 位置 | 旧 | 新 |
|------|----|----|
| Story cards | export 上传箭头 | `cards` 卡片堆 |
| Coin store | 易误读为垃圾桶的 bag | `store` 店面 |
| Privacy / User | 重复 list | `shield` / `file` |
| Clear data | close X | `trash` |
| Tab Gallery / Vault / Stats | home / list / flag | `image` / `vault` / `chart` |

新增 sprite：`calendar`、`check`、`cards`、`shield`、`file`、`trash`、`vault`、`chart`；图标容器加色调底。

---

## 3. Export Story 控件

| 项 | 变更 |
|----|------|
| 日期 | 原生 `type="date"` → `ExportDateField.vue`（英文格式 + 底部日历 sheet） |
| Checkbox | `ExportFilterToggle.vue`；`filterStoryExportItems()` 驱动预览 |
| 预览 | 按过滤后 keeps 重算行数据；显示 `X keeps match this slice` |
| 种子 | `Latte #1` 带 note、`Cat #1` 带 audioPath，便于验证过滤 |
| 滚动 | `export-page` flex 列 + `export-page__body` 内滚 |

---

## 4. Bridge Plaza 入口

- 生产：`Settings` 长按 Version 3s → `#/plaza`
- 开发：`H5_PLAZA_DEV_ENTRANCE_*` 包裹的 `Bridge Plaza (dev)` 按钮
- Plaza 页：`c-turcd-plaza` flex + `c-turcd-plaza__body` 内滚

---

## 5. Tab / 栈页滚动（本次重点）

### 现象

- Tab1 Gallery、Tab2 Vault、Tab4 Settings 无法纵向滑动
- Export、Plaza、Settings 底部内容被裁切

### 根因

1. `#app` / `.h5-app-shell` `overflow: hidden`，页面须自带滚动容器
2. 全局 `touch-action: manipulation` 干扰纵向 pan
3. **`.tab-layout > .settings-page` 选择器失效**：`router-view` + `keep-alive` 使 Tab 子页非 `tab-layout` 直接子节点
4. Gallery Hub 须 `.gallery-stage` 用 `height:0 + flex:1` 才能在 flex 列内滚动

### 修复

| 文件 | 变更 |
|------|------|
| `layouts/TabLayout.vue` | 新增 `tab-layout__main` 包裹 `router-view` |
| `app-pages.css` | `tab-layout__main` flex 出口；Vault/Settings/Scores `overflow-y:auto`；Gallery `.gallery-stage` 内滚 |
| `global.css` | 滚动根 `touch-action: pan-y` |
| `PlazaView.vue` / Export | 根 flex + body 内滚 |

---

## 6. 数据清理语义（前期已对齐）

- **init 不可清**：图集类型结构、Tab1 Album types 介绍
- **可清**：演示 keeps、用户 Quick collect、pins、钱包进度
- `resetCatalogShellAfterClear()` 清 keeps 不恢复演示数据

---

## 关键文件

- `h5/src/styles/app-pages.css`、`gallery-hub.css`
- `h5/src/layouts/TabLayout.vue`
- `h5/src/views/SettingsView.vue`、`ExportView.vue`、`PlazaView.vue`
- `h5/src/components/ExportDateField.vue`、`ExportFilterToggle.vue`、`TabBar.vue`
- `h5/src/lib/chartTheme.ts`、`exportStoryCard.ts`
- `h5/index.html`（sprite）

## 构建

`Seriyy/h5/` 内多次 `npm run build` 通过。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Seriyy]]
- 对照：[[1_领域/cursor-ios-batch-流水线/h5-fixed-topbar-page-shell-layout-pitfalls-20260713]] §Tab 滚动 · [[1_项目/h5-shell-pipeline/_sessions/Dawnii/h5-shell-pipeline-Dawnii-H5美化与Tab滚动修复-20260715]]
