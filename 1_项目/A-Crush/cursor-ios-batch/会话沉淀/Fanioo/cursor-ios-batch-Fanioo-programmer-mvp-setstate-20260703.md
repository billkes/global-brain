# Fanioo Programmer — MVP + SetState 整包实现要点（2026-07-03）

## 跨路由 Presenter 传递

- Tab Shell 与 push 子页 **共用** `RtfamAppPresenter` + `RtfamIapPresenter`；`MaterialPageRoute` 不继承 InheritedWidget，须 `RtfamAppScope.rtfamRewrap(context, child)` 再包一层。
- **勿** batch perl 替换 `RtfamAppScope(` — 易破坏括号与 `rtfamNewDraft(` 调用。

## IAP

- 硬编码 catalog：`rtfam_iap_catalog.dart` 全档 `00Idolry`–`19Idolry`；query 失败仍渲染本地价；错误条仅 `queryFailed && !storeAvailable`。
- Coin Store `didChangeDependencies` lazy init；`_loaderVisible`  guard，**勿** init/query 后无 guard `Navigator.pop`。
- 无 `.timeout()` / `Timer` 支付 watchdog。

## 协议 WebView

- `webview_flutter_wkwebview: 3.17.0` override；`setOnHttpAuthRequest` + `addPostFrameCallback` 后再 `loadRequest`；**勿** `setOnSSlAuthError`。

## 布局 / 壳

- `RtfamGlobalShell`：surface → grain 5% → chrome blob（dark 隐藏）；push 路由同壳 + transparent Scaffold。
- Tab FAB / 浮动 segment 在 **单一 Scaffold**（body + bottomNavigationBar + FAB）。
- 375pt 横排 chip/action 用 `Wrap`；空态 `Center` + `mainAxisSize: min`。

## 资产

- 运行时 5 张 PNG 对齐 `本包视觉锁.json` assetBrief（`bundle_root_bn/`）；Tab 无 raster，空态 icon only。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
