# Teavoo audit-6 permission_runtime（2026-07-06）

## 结论

与 Prepoo/Mockoo 同型：`Gal.requestAccess` 不能替代 `Permission.photosAddOnly`；相册选图须 `isGranted || isLimited`。

## 案例

- 包：Teavoo（`fttez` / Provider + simple MV）
- 脚本失败：`isLimited` 缺失、`photosAddOnly` 缺失
- 修复：
  - `fttez_voyage_flows.dart` → `_fttezGallery` 拒绝条件 `!isGranted && !isLimited`
  - `_fttezSaveToPhotos` → `photosAddOnly` → `photos` → `Gal.putImageBytes`（替换 `Gal.hasAccess`/`Gal.requestAccess`）
  - `ios/Podfile` → 补 `PERMISSION_PHOTOS_ADD_ONLY=1`
- 脚本 exit 0

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-permission-runtime-pitfalls]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
