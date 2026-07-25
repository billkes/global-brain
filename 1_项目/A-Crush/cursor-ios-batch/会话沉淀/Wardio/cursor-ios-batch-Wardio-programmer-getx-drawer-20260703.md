# Wardio Programmer — GetX + drawer shell MVP (2026-07-03)

**Package:** Wardio · `wrdui` prefix · consonant_core `ui` insert · 日本人 `shell_bay`

## 落地要点

- **PM 底栏 vs 视觉锁 drawer：** 功能文档写 Main Tab Shell + bottom nav；`本包视觉锁.json` 的 `navigationPattern` 为 drawer + IndexedStack（BlendDesk / PulseGrid / Capsule Cove）。Programmer 以视觉锁为准；Material 图标映射到 drawer 分区（Workspace / Metrics / Account / Legal）。
- **GetX 内购：** `WrduiTokenuiService`（CSV TokenService）+ `Obx` 绑 `purchaseInProgress` / `loaderVisible`；`ModalBarrier` 遮罩；catalog 硬编码 20× `00Capsul`–`19Capsul`；query 失败仍渲染本地价，错误条仅 `queryFailed && !storeAvailable && !querying`。
- **GlobalBackground 一次铺底：** `WrduiGlobaluiBackground` = surface + grain 6% + paper hero；push 子页用 `wrduiPageuiRoute()` 包装，避免透明 Scaffold 黑屏。
- **Shell FAB：** 单一 `Scaffold` 在 drawer shell 层挂 `floatingActionButton`（BlendDesk only），勿在 Tab 子页嵌套 FAB。
- **资产：** lib-first 7 张 `assets/panel_raster_tj/*`（视觉锁 assetBrief）；`assetSlots` 占位 tab_scene 等未引用，Analyze 不读磁盘 audit。
- **Free tier：** `free_remaining_v1` 默认 3；胶囊导出 12 coins；周卡 10 coins；工具栏解锁 20 coins 一次性。

## 自检

- `flutter pub get` + `flutter analyze` → 0 error（仅 info：deprecated surfaceVariant 等）
- 无 StoreKit scheme / `.timeout()` / `Timer` 内购 watchdog
- Legal WebView：`webview_flutter_wkwebview: 3.17.0` override + `setOnHttpAuthRequest` + post-frame `loadRequest`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
