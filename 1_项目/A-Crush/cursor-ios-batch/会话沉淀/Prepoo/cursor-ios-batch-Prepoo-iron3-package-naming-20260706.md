# Prepoo iron-3 — nested_role_leaf 误用 `_models` 片段

## 结论

Programmer 在 `nested_role_leaf` 下为 models 角色建 leaf 目录时，可能直接命名 `erbpv_models_erp_leaf`，触发 iron-3 forbidden 片段 `_models` grep FAIL；与 Temioo `tciz_bake_ciz_models` 同类误触。

## 修复

- `erbpv_ember_pulse/erbpv_models_erp_leaf/` → `erbpv_ember_pulse/erbpv_records_erp_leaf/`
- 同步 5 处相对 import（views / streak / prefs / grade seed）

## 自检

grep `lib/` 路径：`_screen|_models|_service|_pages|_widgets|_utils|_common` 须为零；业务根 `lib/{prefix}_{pubspec}/` 且 ≥2 个 `{prefix}_*` 子目录；`lib/` 根仅 `main.dart`。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- 相关：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/cursor-ios-batch-Temioo-iron3-forbidden-filename-fragments-20260706]]
