# Paiooi — audit-6 permission_runtime（2026-07-04）

## 发现

1. **麦克风**：`Record Nook Memo` 直接打开录音 sheet，`AudioRecorder.start()` 前未 `Permission.microphone.request()` → 违反「使用前请求」。
2. **相册选图**：`Attach Reference Chart` 只判 `isGranted`，未接受 iOS `isLimited`。
3. **相册保存**：Countdown/Recap 导出仅 `photosAddOnly`，缺 `photos` fallback（旧 iOS / 部分设备）。

Podfile 三宏与 Info.plist 四键已对齐；Welcome 无权限弹窗 — 无问题。

## 修复

- `piaii_modal_sheets.dart`：`piaiiShowiiVoiceRecorder` 先 request 麦克风，拒绝弹 `No microphone permission`。
- `piaii_reading_detail_layer.dart`：gallery 分支 `!isGranted && !isLimited` 才拒绝。
- `piaii_export_countdown_layer.dart` / `piaii_recap_layer.dart`：`photosAddOnly` → fallback `photos`（保存不接受 `isLimited`）。

## 审计提示

`audit_permission_runtime.py` 的正则只匹配 `Permission.photos.request()` 字面调用，变量赋值后 `.request()` 会漏检 — Agent 须人工核对 gallery `isLimited` 与 mic 请求。

## 关联

- `2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-permission-runtime-20260703.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
