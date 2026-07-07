# Mockoo audit-11 assets lib-first 对齐

> 日期：2026-07-06 · 包：Mockoo · check：audit-11

## 症状

- `audit_assets.py`：3 张 tab_scene PNG UNUSED（lib 用 Material Icons 分段，非 raster tab）
- `image_prompts.json` live 8 条仍指向旧 `assets/sofrp/*` 路径 → `audit_placeholders` MISSING 4

## 修复

| 操作 | 详情 |
|------|------|
| 删 PNG | `tab_djv_scene_alpha_qg` · `tab_oqu_scene_beta_gi` · `tab_neq_scene_gamma_jc` |
| manifest | `本包资源布局.json` + `本包维度锁.json` `assetSlots` → 6 条 = `SofrpAssetLane` |
| image_prompts | live 6 条改 obfuscated 路径；tab_scene 标 skipped |
| 验收 | `audit_assets.py` exit 0（disk=6 referenced=6）；`audit_placeholders.py` exit 0 |

## 保留 6 张

`export_kqa_timeline_frame_dy` · `empty_xjk_state_mark_lc` · `welcome_wyz_hero_plane_es` · `splash_oqu_band_accent_gi` · `root_kqa_grain_layer_dy` · `stamp_xjk_watermark_mark_lc`

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
