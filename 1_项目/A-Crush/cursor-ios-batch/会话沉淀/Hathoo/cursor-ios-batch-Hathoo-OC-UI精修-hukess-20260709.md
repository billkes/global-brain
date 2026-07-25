# Hathoo-OC · UI 精修（hukess · 2026-07-09）

> 包：`Hathoo-OC` · `h5_oc_shell` · 产出 `output/Hathoo-OC/Hathoo/h5_site/hahv_entry.htm`

## 触发链

`/hukess-start` OC 包精修 → Tab / Settings / Welcome 美化 → 空状态居中 → 导出入口补齐 → Export 页美化与动效 → `/hukess-end`

## 完成项

| 模块 | 要点 |
|------|------|
| **底部 Tab** | 毛玻璃底栏；选中 pill + 蓝紫顶条；按 Tab 分色（Paths/Practice/Lookup）；图标 glow + 按压反馈 |
| **Settings** | 余额 Hero KPI；Accent 圆形 swatch；Legal 列表行；**Weekly export** 入口 |
| **Welcome** | HUD Hero + 扫描线；trust ✓ 列表卡；Legal 行；勾选卡 + 渐变 CTA（Welcome Gate Canon 保留） |
| **空状态** | `.u-hahv-page--tab` flex 列 + `.c-hahv-empty--tab` `flex:1` 垂直居中（Practice / Lookup） |
| **导出入口** | **根因**：`appBar` 在 `settings:true` 时覆盖 `right`，Practice 顶栏导出图标从未渲染；改为 `c-hahv-bar__actions` 并存；Practice 页内 Export 卡片；Settings 行入口 |
| **Export 页** | WYSIWYG 预览卡（周区间、sessions/avg pill、扫描线内框）；渐变面板；Canvas 与预览对齐 |
| **导出动效** | 点击 → 卡片 pulse + shimmer；遮罩 Rendering；成功 → 白色闪光 + 微弹 + snack |

## 关键实现

- Hub `/home` 为一次性入口（`router` 离开即 `replaceState`），**门闸动作（Export）须在 Tab 根可触达** — 功能文档已写 Practice AppBar，实现前被 `appBar` 逻辑吃掉。
- `canExportSheet()` / `exportTabCta()` / `export_grad_key_v1` 统一免费导出与渐变预设。
- `playExportSuccess()` + `rasterizeExportCard()` 与预览 DOM 结构一致。

## 技能 / 环境（会话内确认）

- 包内 `.cursor/skills/ui-ux-pro-max` symlink 至工作区 `ui-ux-pro-max-skill`，精修可用。
- 仍待人工：`h5_site/` 部署 prod URL；本地 `python3 -m http.server 8080` 预览。

## 文件

- `output/Hathoo-OC/Hathoo/h5_site/hahv_entry.htm`（CSS + `renderWelcome` / `renderSettings` / `renderPractice` / `renderExport` + export 绑定）

## 关联 pitfalls

- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] § appBar `settings` 与 `trailing` 互斥（同类根因）
- [[2_领域/cursor-ios-batch-流水线/h5-index-grid-hub-导航与assets热更-pitfalls-20260707]] § hub 与 Tab 双轨 / 门闸动作勿仅放 hub

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-H5动效与Tabbar-HUD-20260709]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
