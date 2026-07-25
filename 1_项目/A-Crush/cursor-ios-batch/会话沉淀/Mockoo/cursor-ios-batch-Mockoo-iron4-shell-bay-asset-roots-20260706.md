# Mockoo iron-4：shell_bay 与维度锁 assetRoots 对齐

> 日期：2026-07-06 · 包：Mockoo

## 结论

- **iron-4 权威根路径**：`本包维度锁.json` / `本包资源布局.json` 的 `assetRoots`（本包 `assets/panel_ufo_raster_fg/`、`assets/icon_wpe_raster_kc/`），**优先于** `.cursor/rules/programming-style.mdc` 泛化示例 `assets/sofrp/panels|icons/` 及 PM 文档（功能文档/视觉锁/产包计划）中的 sofrp 路径。
- **shell_bay libLayout**：皮肤桶 `{prefix}_shell/` + 各 VIPER 角色内 `{prefix}_bay/` 放屏幕级 `.dart`；role 根仅 anchor stub；theme 子目录（`sofrp_0_lane_trace` 等）放 token，不放 screen。
- **Mockoo 修复**：`pubspec.yaml`、`SofrpAssetLane` 与磁盘 PNG 从 `assets/sofrp/*` 迁至声明根；grain 复用 slot `root_kqa_grain_layer_dy.png`。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Mockoo]]
- [[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/cursor-ios-batch-Temioo-iron4-single-lane-ui-placement-20260706]]
