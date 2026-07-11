在 Flutter iOS 包里，若 `Info.plist` 已声明 `NSCameraUsageDescription`、`NSMicrophoneUsageDescription`、`NSPhotoLibraryUsageDescription`，`ios/Podfile` 必须同步加 `PERMISSION_CAMERA=1`、`PERMISSION_MICROPHONE=1`、`PERMISSION_PHOTOS=1`，否则 `permission_handler` 运行时请求可能不弹系统授权。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 关联：[[2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL]]
