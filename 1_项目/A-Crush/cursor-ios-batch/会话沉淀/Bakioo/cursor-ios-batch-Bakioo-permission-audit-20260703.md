# Bakioo 权限运行时审计（2026-07-03）

| 权限 | Info.plist | 触发场景 | Dart 请求 |
|------|------------|----------|-----------|
| 相册读 | NSPhotoLibraryUsageDescription | Compose 选图/视频 | `Permission.photos` + `isLimited` |
| 相机 | NSCameraUsageDescription | Session Log 成品照 | `Permission.camera` + `ImageSource.camera` |
| 麦克风 | NSMicrophoneUsageDescription | Session Log 语音 | `Permission.microphone`（录音前） |
| 相册写 | NSPhotoLibraryAddUsageDescription | 周末计划导出 | `photosAddOnly` → fallback `photos` |

**已修**：Podfile 补 `PERMISSION_*` 宏；导出前显式请求；Session 改相机+mic 显式 request。

**验收**：`audit_permission_runtime.py` exit 0 · `main_tool_flow_test` pass

**上架前**：改 Podfile 后 `cd ios && pod install` 再真机验四条弹窗。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
