# Prepoo Programmer 实现沉淀

> 日期：2026-07-06 · 包：`Prepoo-Flutter/Prepoo`

## 结论

1. **资产根路径冲突**：`本包资源布局.json` 曾写 `assets/bundled_vault_it/`，但 `本包视觉锁.json` / `资源计划.md` / 德国人 `assets_prefix_bundled` 权威为 `assets/erbpv/bundled/` + `erbpv_*_erp_*_bv.png`；实现与 pubspec 以视觉锁为准。
2. **GetX + MVVM + nested_role_leaf**：业务根 `lib/erbpv_prepoo/`，角色 leaf 为 `erbpv_models_erp_leaf` / `erbpv_ring_erp_leaf` / `erbpv_mesh_erp_leaf`；主题子目录 `erbpv_grade_erp_atlas`、`erbpv_streak_erp_pulse`。
3. **IAP**：Supply00–18 硬编码 catalog；query 失败 banner 仅 `queryFailed && !storeAvailable`；`ModalBarrier` 遮罩；无 `.timeout`；`font_awesome_flutter: 10.4.0` + `withOpacity`。
4. **导出 WYSIWYG**：`ErbpvTermSummaryerpCardbv` 固定 1080×1350，预览 `FittedBox` + `RepaintBoundary(pixelRatio:3)` + `Gal.putImageBytes`；免费档/20 coins 仅保存成功后扣。
5. **import 深度**：`erbpv_mesh_erp_leaf` 内引用 skin/quill 须 `../../erbpv_skin/` 而非 `../erbpv_skin/`（少一层导致 analyze uri_does_not_exist）。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Prepoo]]
- [[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]]
- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
