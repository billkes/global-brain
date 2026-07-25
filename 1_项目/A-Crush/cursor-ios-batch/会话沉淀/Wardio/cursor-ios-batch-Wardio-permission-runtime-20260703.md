# Wardio — permission_handler 不弹窗（2026-07-03）

## 现象

Compose Look 点 Gallery → 直接弹 `No photos permission`，系统授权窗从未出现（与 Fanioo 同型）。

## 根因

`ios/Podfile` 缺 `PERMISSION_CAMERA/MICROPHONE/PHOTOS/PHOTOS_ADD_ONLY=1` 宏 → `permission_handler` 在 iOS 上 `request()` 恒为 denied。

Info.plist 四键齐全；Dart 选图已正确判 `isGranted || isLimited`。

## 修复

1. `ios/Podfile` `post_install` 补 `GCC_PREPROCESSOR_DEFINITIONS` 四宏 → `pod install`
2. 导出（Capsule / Weekly）保存相册：`photosAddOnly` → fallback `photos`（仅 `isGranted`）

## 改动文件

- `ios/Podfile`
- `lib/.../wrdui_capsuleui_export_preview.dart`
- `lib/.../wrdui_weeklyui_export_preview.dart`

## 验证

- `flutter test test/flows/main_tool_flow_test.dart` pass
- 模拟器全量 rebuild（hot restart 不够）后 Gallery 应弹系统授权窗

## 关联

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-permission-runtime-20260703.md`
- `2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
