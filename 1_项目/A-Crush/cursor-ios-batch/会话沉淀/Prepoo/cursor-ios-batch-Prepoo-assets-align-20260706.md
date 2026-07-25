# Prepoo audit-11 assets lib-first 对齐

> 日期：2026-07-06 · 包：Prepoo · check：audit-11

## 症状

- iron-4 已将 pubspec + `ErbpvLaneerpAssetsbv` 根改 `assets/bundled_vault_it/`，但常量仍指向 `erbpv_*` 文件名 → **6 MISSING**
- 磁盘 15 张：6 张 Phase3 slot（`tab_scene_*`/`root_grain`/`welcome_hero`/`empty_state`）+ 9 张 `assets/erbpv/bundled/` 70B 占位
- Tab 用 Material Icons，3 张 tab_scene + 3 张 erbpv_tab 均未引用

## 修复

| 操作 | 详情 |
|------|------|
| Dart | `ErbpvLaneerpAssetsbv` 6 常量 → 4 条 obfuscated 路径（splash/welcome 共用 hero，journal/prepare 共用 empty） |
| 删 PNG | `tab_scene_beta_zq` · `tab_scene_gamma_vv` · 整目录 `assets/erbpv/` |
| manifest | `本包资源布局.json` + `本包维度锁.json` `assetSlots` → 4 live；`image_prompts.json` 4 live + 11 skipped |
| 验收 | `audit_assets.py` exit 0（disk=4 referenced=4） |

## 保留 4 张

`root_grain_layer_jh` · `welcome_hero_plane_ss` · `empty_state_mark_nk` · `tab_scene_alpha_ug`（export frame）

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-iron4-asset-roots-20260706]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
