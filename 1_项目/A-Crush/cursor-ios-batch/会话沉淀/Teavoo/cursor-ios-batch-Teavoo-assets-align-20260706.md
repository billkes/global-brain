# Teavoo audit-11 assets lib-first 对齐

> 日期：2026-07-06 · 包：Teavoo · check：audit-11

## 症状

- `audit_assets.py`：`disk=16 referenced=5`，11 条 UNUSED
- iron-4 已将 pubspec + `FttezLaneAssets` 迁至 `assets/surface_raster_bn/`、`assets/glyph_raster_js/`，但磁盘仍留 `assets/fttez/*` 8 张旧路径孤儿
- `fttezSplashBand`/`fttezTabLedger`/`fttezTabMilestones` 常量未在 UI 引用；Tab 用 FontAwesome Icons

## 修复

| 操作 | 详情 |
|------|------|
| Dart | Splash Variant C 接入 `fttezSplashBand` + precache；删 `fttezTabLedger`/`fttezTabMilestones` 常量 |
| 删 PNG | 整目录 `assets/fttez/`（8 张）+ `tab_scene_beta_tt` · `tab_scene_gamma_yz` |
| manifest | `本包资源布局.json` + `本包维度锁.json` `assetSlots` → 6 live；`image_prompts.json` 6 live + 2 skipped tab |
| 验收 | `audit_assets.py` exit 0（disk=6 referenced=6） |

## 保留 6 张

`root_grain_layer_no` · `export_reconcile_frame_xr` · `splash_metal_band_xr` · `welcome_hero_plane_sj` · `empty_state_mark_jy` · `tab_scene_alpha_rr`

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/cursor-ios-batch-Teavoo-iron4-dual-hub-asset-roots-20260706]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
