# Fanioo — permission_handler 不弹窗（2026-07-03）

## 现象

Compose Look 点 Gallery → 直接弹 `No photos permission`，系统授权窗从未出现。

## 根因

`ios/Podfile` 缺 `PERMISSION_CAMERA/MICROPHONE/PHOTOS/PHOTOS_ADD_ONLY=1` 宏 → `permission_handler` 在 iOS 上 request() 恒为 denied。

Info.plist 已有 `NSCameraUsageDescription`、`NSMicrophoneUsageDescription`、`NSPhotoLibraryUsageDescription`、`NSPhotoLibraryAddUsageDescription`，仅缺 Podfile 宏。

## 修复

`post_install` 内 `flutter_additional_ios_build_settings` 后追加 `GCC_PREPROCESSOR_DEFINITIONS`，然后 `pod install` + **全量 rebuild**（hot restart 不够）。

## Dart 侧

- 相册**选图**：`!isGranted && !isLimited` 才拒绝（compose_layer 已正确）
- 相册**保存**：先 `photosAddOnly`，fallback `photos`，仅 `isGranted`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
