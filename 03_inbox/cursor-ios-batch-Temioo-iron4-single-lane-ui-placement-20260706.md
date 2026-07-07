# Temioo iron-4：single_lane 与 theme 子目录边界

## 结论

- `libLayout: single_lane`（俄罗斯人 persona）要求 **屏幕级 UI 平铺在 `{prefix}_lane/`**；`{prefix}_skin/` 仅 token/whitelist。
- 产包计划 step 4 的 **theme 子目录**（如 `tciz_gauge_ciz_mesh/`、`tciz_oven_ciz_lane/`）与 iron-3「≥2 主题子目录」并存时，**只能放 anchor stub**，不能把 export card 等业务 widget 常驻其中。
- **assetRoots** 以 `本包维度锁.json` / `本包资源布局.json` 为准（本包 `assets/img_ciz_lane_pg/`）；`.cursor/rules/programming-style.mdc` 里泛化示例 `assets/img/` 不可覆盖维度锁。

## Temioo 修复

- `tciz_export_ciz_card.dart`：`tciz_gauge_ciz_mesh/` → `tciz_lane/`
- `tciz_gauge_ciz_mesh/` 保留 `tciz_gauge_ciz_mesh_anchor.dart`

## 审计动作

iron-4 除扫 `Image.asset` 路径外，核对 **lane 外是否仍有 `.dart` UI 实现**（MVC opaque stub 与 theme anchor 除外）。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
- 相关：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
