# Ordiio Programmer — MobX MVVM + 5-tab FAB shell (20260703)

## 架構

- **MobX**：`Observable`/`ObservableList` 手寫 store（無 codegen），`flutter_mobx` + `Observer` 綁 UI。
- **MVVM**：`maora_mesh_link` models · `maora_byte_port` stores · `maora_spark_slot/maora_bay` views。
- **5-tab + center FAB**：單一 Shell `Scaffold` 同時持有 `IndexedStack` + `bottomNavigationBar` + `floatingActionButtonLocation: centerDocked`（對齊 Global Brain Tab FAB 坑）。

## IAP

- `MaoraPurchaseService` 硬編碼 20 檔 `00Closet`–`19Closet`；query 失敗仍渲染 catalog；`ModalBarrier` + `maoraLoaderVisible` 防進頁誤 pop。
- **勿**在 `runInAction` 內 `await isAvailable()` — 須先 await 再 `runInAction` 賦值。

## 資產

- lib 引用 8 張 `assets/panel_raster_bn/maora_*_ora.png`（視覺鎖 assetBrief）；`icon_raster_js` 空目錄占位。
- Phase3 `assetSlots` 六張 tab/welcome 占位 **未引用**，勿當 runtime 路徑。

## 協議 WebView

- `webview_flutter_wkwebview: 3.17.0` override；`NavigationDelegate.fromPlatformCreationParams` + `await setOnHttpAuthRequest` + post-frame `loadRequest`（Wardio 同款）。

## pub get

- 部分環境 `flutter pub get` 因 pub advisories null-check 崩潰；可 `--offline` 複用同 SDK 批次 lock 再補 `mobx`/`flutter_mobx`。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
