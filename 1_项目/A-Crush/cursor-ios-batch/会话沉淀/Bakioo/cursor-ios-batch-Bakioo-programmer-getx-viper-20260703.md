# Bakioo Programmer — GetX+VIPER tool app one-pass

**Date:** 2026-07-03 · **Package:** Bakioo (cursor-ios-batch)

## 落地要点

- **GetX + VIPER**：Presenter=`GetxController`（`KaibuAppKabPresenteriu` / `KaibuIapKabPresenteriu`），Interactor 纯 Dart，View 在 `kaibu_mesh_flow/kaibu_bay/`，Router=`KaibuAppKabRouteriu.kabPageRoute` 统一包 `KaibuGlobalKabShelliu`。
- **Pager Tab Shell**：视觉锁要求 PageView+dot，FAB 必须在 **同一 Scaffold**（`body`+`bottomNavigationBar`+`floatingActionButton`），勿在 PageView 子页内 Stack FAB。
- **IAP**：20× `00Ovenry`–`19Ovenry` 硬编码 catalog；lazy init；`ModalBarrier`+`Obx`；query 失败仍渲染列表；无 `.timeout()`/`Timer`；wkwebview **3.17.0** override。
- **Free tier**：`free_remaining_v1` + `batch_tag_free_v1` 各 3；export 30 coins / batch tag 25 coins。
- **Assets**：lib 引用 6 张 `kaibu_*_kabiu.png` + layout slot 占位；`errorBuilder` 兜底；勿用 forbidden basenames。

## 自检

- `flutter pub get` + `flutter analyze` → 0 error（info 级 lint 可留）
- `flutter test test/widget_test.dart` pass

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
