# Paiooi Programmer 批次结论（2026-07-04）

## dual_hub + Redux + MVP 单包落地

- 业务根 `lib/piaii_paiooi/`：`piaii_core/`（skin + nova_unit 模型/Redux）+ `piaii_surface/`（spark_zone 视图 + mesh_gate Presenter）。
- `TokenService` = `PiaiiTokeniiService`（mesh_gate）；硬编码 `PiaiiIapiiCatalog` 20 档 Ppm00–19；lazy init 进 Coin Store。
- 路由：`PiaiiNaviiCoordinator.piaiiPageiiRoute` 包 `PiaiiGlobaliiBackground`；Tab Shell `/home` 自含背景栈。

## 本包特有风险

- **Side rail 导航**：`Row(sideRail 72 + Expanded(IndexedStack))`，勿用 bottom NavigationBar 作主 Tab。
- **资源路径**：仅用 `本包视觉锁` 5 张 PNG（grain/pattern/scrim/export/recap）；Tab/空态 icon-only，勿引用 `assetSlots` 占位 tab_scene。
- **IAP 错误条**：`queryFailed && !storeAvailable && !querying` 才显示；catalog 兜底价始终可渲染。
- **进页误 pop**：Coin Store 仅用 `ModalBarrier` overlay，勿在 init query 时 `Navigator.pop` 关 Store 本身。

## 门禁

- `flutter pub get` + `flutter analyze` → **No issues found**（2026-07-04）。
- iOS：`Info.plist` 四权限英文文案 + Podfile `PERMISSION_CAMERA/PHOTOS/MICROPHONE=1` + `webview_flutter_wkwebview: 3.17.0` override。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
