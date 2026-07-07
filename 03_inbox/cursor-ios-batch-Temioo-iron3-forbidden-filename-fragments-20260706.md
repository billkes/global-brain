# Temioo iron-3 — 禁止文件名片段误触

## 结论

Programmer 阶段在 `ciz` 中间插入命名下仍可能产出 `_models` / `_widgets` 路径片段（如 `tciz_bake_ciz_models.dart`、`tciz_whitelist_ciz_widgets.dart`），iron-3 grep 会 FAIL。

## 修复

- `tciz_bake_ciz_models.dart` → `tciz_bake_ciz_records.dart`
- `tciz_whitelist_ciz_widgets.dart` → `tciz_whitelist_ciz_primitives.dart`
- 同步 6 处 import

## 自检

grep `lib/` 路径：`_screen|_models|_service|_pages|_widgets|_utils|_common` 须为零；业务根 `lib/{prefix}_{pubspec}/` 且 ≥2 个 `{prefix}_*` 子目录。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
- [[2_领域/iOS-Flutter-开发/Flutter-architecture-patterns]]
