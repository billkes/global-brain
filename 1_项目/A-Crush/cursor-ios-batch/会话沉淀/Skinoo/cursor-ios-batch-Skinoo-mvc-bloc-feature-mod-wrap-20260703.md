# Skinoo Programmer — MVC + Bloc + feature_mod_wrap

**Date:** 2026-07-03  
**Package:** Skinoo (tool_flutter, prefix `ikbsy`, reverse_initials)

## MVC + Bloc 共存

- CSV 架構（MVC）與狀態（Bloc）是**兩個獨立維度：Bloc 類放在 `architectureFolders.controllers` 不透明目錄**（本包 `ikbsy_prism_flow/`），不要另建 `bloc/`、`cubit/` 語義目錄。
- Repository / 本地持久化同屬 controller 層，由 `main.dart` 的 `MultiBlocProvider` 注入；View 僅 `context.read` / `BlocBuilder`，不直接碰 SharedPreferences。
- Model 純資料 + catalog 常數放 `architectureFolders.models`（`ikbsy_open_link/`）；View 全在 `ikbsy_spark_flow/`。

## feature_mod_wrap 目錄

- 業務根：`lib/{prefix}_{pubspec}/`（如 `ikbsy_skinoo/`）。
- 每個架構角色外包一層 `{prefix}_mod_{role}/`（如 `ikbsy_mod_prism_flow/`），其下才是 MVC 不透明子目錄。
- `ikbsy_skin/` 放 theme、GlobalBackground、共用 widget、legal stub、dialog gate——不承載 feature screen。

## Pipeline analyze gate

- 批次腳本使用 `flutter analyze --no-fatal-warnings --no-fatal-infos`；僅 **error** 阻斷。
- `ColorScheme` 若在已標 `const` 的 factory 內再寫 `const Color(...)` 會觸發 `unnecessary_const` 與 `prefer_const_declarations` 矛盾；改為頂層 `const` 變數或去掉內層 `const` 關鍵字。

## IAP / Free tier（複述 brain 既有，本包驗證）

- Catalog 硬編碼 20 SKU（`iap-catalog.generated.md`），不以 StoreKit 本地配置。
- 購買中 `ModalBarrier` 全屏遮罩；禁 App 側 purchase timeout。
- Free tier key `free_remaining_v1`；primary export 走 freeRemaining，拋光走 coin gate + AlertDialog。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
