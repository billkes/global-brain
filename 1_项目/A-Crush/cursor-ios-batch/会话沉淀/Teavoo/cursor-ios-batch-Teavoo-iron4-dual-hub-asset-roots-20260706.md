# Teavoo iron-4：dual_hub 与维度锁 assetRoots 对齐

> 日期：2026-07-06 · 包：Teavoo

## 结论

- **iron-4 权威根路径**：`本包维度锁.json` / `本包资源布局.json` 的 `assetRoots`（本包 `assets/surface_raster_bn/`、`assets/glyph_raster_js/`），**优先于** `.cursor/rules/programming-style.mdc` 泛化示例 `assets/fttez/surfaces|glyphs/` 及 PM 文档（功能文档/视觉锁/产包计划/Programmer 会话）中的 fttez 路径。
- **dual_hub libLayout**：`fttez_core/fttez_mint_vault`（模型/存储/IAP）+ `fttez_surface/fttez_flux_gate`（路由）；主题子目录 `fttez_steep_trace`/`fttez_voyage_leaf` + 皮肤桶 `fttez_skin` 与 hub 并存（iron-2 已验）。
- **Teavoo 修复**：`pubspec.yaml` 与 `FttezLaneAssets` 八条常量从 `assets/fttez/*` 迁至声明根；六槽位对齐维度锁命名，export/splash 额外 PNG 落入 `surface_raster_bn/`；`glyph_raster_js/` 补齐 `welcome_hero_plane_sj.png`、`empty_state_mark_jy.png`。`image_prompts.json` / 视觉锁仍混有两套路径，audit-11 需 lib-first 收敛。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-iron4-asset-roots-20260706]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-iron4-shell-bay-asset-roots-20260706]]
