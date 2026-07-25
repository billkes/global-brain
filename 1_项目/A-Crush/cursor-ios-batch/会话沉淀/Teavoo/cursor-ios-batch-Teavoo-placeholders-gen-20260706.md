# Teavoo audit-12 placeholders 程序化补图

> 日期：2026-07-06 · 包：Teavoo · check：audit-12

## 症状

- audit-11 后 6 live 槽位中 **4 张仍为 Phase3 209B uniform stub**（同 MD5 `b5b2bf01…`）
- 涉及：`export_reconcile_frame_xr` · `splash_metal_band_xr` · `welcome_hero_plane_sj` · `empty_state_mark_jy`
- `root_grain_layer_no` · `tab_scene_alpha_rr` 已为 ≥38KB 差异化图，勿覆盖

## 修复

GenerateImage ×4 均 504 → 回退 `render_image_prompts_local._render_entry` **仅渲染 4 目标 basename**（非全量 manifest，避免覆盖 grain/tab）→ 459KB–1.2MB，MD5 各异，`audit_placeholders.py` exit 0。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/cursor-ios-batch-Teavoo-assets-align-20260706]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-placeholders-gen-20260706]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
