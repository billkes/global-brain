# Yeario — 协议点击跳转系统浏览器

> 2026-07-20 · 包：Yeario · `h5_swift_shell` · 工作区 `Yeario-Swift`

## 结论

Privacy / User Agreement 点击后**不再走 LegalOverlay 内置正文**，改为 Bridge `openExternalUrl` → `UIApplication.shared.open` 打开应用外浏览器（Google Docs）。Welcome 与 Settings 同步。

## 链接

| 文档 | URL |
|------|-----|
| Privacy | https://docs.google.com/document/d/1QzsST2HbIGY9bmtpy3BBQT-Xm_LQMSagI32J2Kqrsrg/view |
| User Agreement | https://docs.google.com/document/d/1cqxM78gQRgO1CA4hiTzB0a1H3HcIaDAVUo_NrKaKyD0/view |

## 改动

| 层 | 文件 | 要点 |
|----|------|------|
| Swift | `ios/.../mn_web_bridge_handler_aj.swift` | 新增 `openExternalUrl` → `UIApplication.shared.open` |
| H5 Welcome | `WelcomeView.logic.ts` | `openLegal` → `bridgeCall('openExternalUrl')`；失败 `window.open` |
| H5 Settings | `SettingsView.vue` | 同上 |

## 与默认规范冲突

- 包内 `H5-Bridge协议.md` / 编组 D 默认：**Legal 内置弹窗**，禁止外链作主路径。
- 本包按产品要求覆盖为外链；对齐 Letioo / Meowio 的「在线协议」方向，但 **Yeario 更激进：无中间 LegalOverlay**，点链即外开。

## 会话附带检索（hukess-start，未改图）

为后续配图准备的路径锚点：

- Welcome：`h5/src/views/WelcomeView.vue` + `.logic.ts`；规范 `design-system/yeario/pages/welcome.md`
- Tab1 Hub（Tonight）：`HubView.vue`；`TabBar` `/hub`
- 壳图：`assets/media_ae_raster_fu/`（retry）、`LaunchPlaceholder`、`image_prompts.json`、`本包资源布局.json`
- 禁：`global_background` / `splash_background` 字面名

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]]
- 共性：[[2_领域/cursor-ios-batch-流水线/h5-shell-协议外链系统浏览器-pitfalls-20260720]]
