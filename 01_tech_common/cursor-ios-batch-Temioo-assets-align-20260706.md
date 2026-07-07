# Temioo audit-11 assets lib-first 对齐

> 日期：2026-07-06 · 包：Temioo · check：audit-11

## 症状

- `audit_assets.py`：`disk=10 referenced=0`，10 条全报 UNUSED
- `image_prompts.json` / `assetSlots` 仍 live 10 条 Phase3 slot，但 lib 仅引用 4 条（`本包视觉锁.assetBrief`）
- Tab 用 Material Icons，Welcome 无 hero raster，空态用 `empty_tciz_gauge_guide` 非 `empty_ciz_state_mark_kv`

## 根因

1. **`${tcizRootcizLane}` 字符串拼接**：`TcizAssetcizPaths` 用插值 const，`audit_assets.py` 静态 rg 抓不到 → `referenced=0` 假红（Slidoo 类，见 03-Flutter图片资源对齐 SKILL）
2. **manifest slot ≠ lib 路径**：Phase3 写入 tab_scene×3 + grain/hero/empty_mark，实现改 Icon/别名后 lib 未引用

## 修复

| 操作 | 详情 |
|------|------|
| Dart | `tciz_asset_ciz_paths.dart` 改全字面量 `assets/img_ciz_lane_pg/*.png` |
| 删 PNG | 6 张 UNUSED slot 占位 |
| manifest | `image_prompts.json` + `本包资源布局.json` + `本包维度锁.json` assetSlots → 4 live |
| 验收 | `audit_assets.py` exit 0（disk=4 referenced=4） |

## 保留 4 张

`mesh_tciz_aqua_graphite` · `export_tciz_calibration_frame` · `empty_tciz_gauge_guide` · `scrim_tciz_welcome_fade`

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
