# Mockoo audit-6 permission_runtime（2026-07-06）

## 结论

相册选图须同时接受 `isGranted || isLimited`；仅改 Interactor 不够时，View 层重复的 `Permission.photos.request()` 判据也要同步改。

## 案例

- 包：Mockoo（`sofrp` / VIPER + shell_bay）
- 脚本失败：`photo picker request should accept isLimited`
- 修复：
  - `sofrp_media_interactor.dart` → `sofrpRequestPhotosMo()` 返回 `isGranted || isLimited`
  - `sofrp_version_detail_wave.dart` → 拒绝条件改为 `!isGranted && !isLimited`
- Podfile 已有 `PERMISSION_CAMERA/PHOTOS/MICROPHONE`；导出已用 `photosAddOnly`；脚本 exit 0

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-permission-runtime-pitfalls]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
