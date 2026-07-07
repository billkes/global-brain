# Prepoo audit-6 permission_runtime（2026-07-06）

## 结论

相册选图须 `isGranted || isLimited`；导出保存须先 `Permission.photosAddOnly.request()`，失败再 fallback `Permission.photos`；Podfile 建议四宏齐全（含 `PERMISSION_PHOTOS_ADD_ONLY=1`）。

## 案例

- 包：Prepoo（`erbpv` / GETX+MVVM）
- 脚本失败：`isLimited` 缺失、`photosAddOnly` 缺失
- 修复：
  - `erbpv_journal_erp_views_bv.dart` → `_erbpvAttachReceiptbv` 拒绝条件 `!isGranted && !isLimited` + 拒绝对话框
  - `erbpvCaptureAndSaveExportbv` → `photosAddOnly` → `photos` → `Gal.putImageBytes`（替换 `Gal.requestAccess`）
  - `ios/Podfile` → 补 `PERMISSION_PHOTOS_ADD_ONLY=1`
- 脚本 exit 0

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-permission-runtime-pitfalls]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
