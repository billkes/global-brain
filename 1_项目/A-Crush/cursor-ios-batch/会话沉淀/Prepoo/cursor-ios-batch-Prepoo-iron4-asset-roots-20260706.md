# Prepoo iron-4：nested_role_leaf 与维度锁 assetRoots 对齐

> 日期：2026-07-06 · 包：Prepoo

## 结论

- **iron-4 权威根路径**：`本包维度锁.json` / `本包资源布局.json` 的 `assetRoots`（本包 `assets/bundled_vault_it/`），**优先于** `.cursor/rules/programming-style.mdc` 泛化示例 `assets/erbpv/bundled/` 及 PM 文档（功能文档/视觉锁/产包计划）中的 erbpv 路径。
- **nested_role_leaf**：`erbpv_ember_pulse/erbpv_records_erp_leaf`、`erbpv_pulse_mesh/erbpv_mesh_erp_leaf`、`erbpv_quill_dock/erbpv_ring_erp_leaf` 承载业务 `.dart`；role 根仅 anchor stub；主题子目录 `erbpv_skin`/`erbpv_grade_erp_atlas`/`erbpv_streak_erp_pulse` 与 leaf 规则并存。
- **Prepoo 修复**：`pubspec.yaml` 与 `ErbpvLaneerpAssetsbv` 六条常量从 `assets/erbpv/bundled/` 迁至 `assets/bundled_vault_it/`；`image_prompts.json` 仍混有两套路径，audit-11 需 lib-first 收敛。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-iron4-shell-bay-asset-roots-20260706]]
- [[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
