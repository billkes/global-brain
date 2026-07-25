# Fanioo — bottom sheet TextField dispose 红屏（2026-07-03）

## 现象

Vault Filter sheet（`rtfam_modals_sheets.dart:172`）关闭时：
`TextEditingController was used after being disposed` → 连带 `_dependents.isEmpty` 框架断言。

## 根因

`rtfamShowVaultFilterSheet` 在 `await showModalBottomSheet` **外层**创建 controller，sheet 关闭后立即 `rtfamGroupCtrl.dispose()`；退场动画期间 `StatefulBuilder` 内 `TextField` 仍会 rebuild 并访问已 dispose 的 controller。

## 修复

1. `rtfam_shared_widgets.dart` 新增 `rtfamPopSheet`（先 unfocus 再 pop）与 `rtfamDeferSheetControllerDisposal`（等 route animation `dismissed` 再 dispose）。
2. Vault Filter / Countdown Setup 改为独立 `StatefulWidget`，controller 在 `initState` 创建、`dispose` 延迟释放。
3. SnackBar 等回调移到 `await showModalBottomSheet` 外层，勿在 pop 同一帧用 sheet context。

## 勿

- `await showModalBottomSheet` 后外层 `ctrl.dispose()`
- sheet 内 `Navigator.pop` 前不 unfocus 键盘
- **`dispose()` 内 `ModalRoute.of(context)`** — widget 已 deactivate，须在 `didChangeDependencies()` 缓存 `ModalRoute.of(context)?.animation`，再传给 defer helper

## API 签名（最终）

```dart
void rtfamDeferSheetControllerDisposal(
  Animation<double>? rtfamAnimation,
  List<TextEditingController> rtfamControllers,
);
```

**禁止**传 `BuildContext` 进 defer helper。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
