# Paiooi audit-11 assets lib-first 对齐

**日期**: 2026-07-04 · **包**: Paiooi (87-0703-0705)

## 症状

- `audit_assets.py` exit 1：4 UNUSED（`tab_ii_scene_*`×3 + `root_ii_grain_layer_kj`）
- lib 仅引用 `PiaiiAssetiiPaths` 5 条 `piaii_*` 路径
- `image_prompts.json` 仍含 Phase3 slot 条目；export/recap 标 `skipped:true` 但 lib 有 `Image.asset`

## 操作

1. 删 4 张 layout slot PNG（Tab 用 Material Icon，grain 别名 `piaii_ii_grain_layer_surfaces`）
2. `本包资源布局.json` + `本包维度锁.json` → `assetSlots: []`
3. `image_prompts.json` 缩至 5 条 live（与 `本包视觉锁.assetBrief` 一致），export/recap `skipped: false`

## 结果

| 指标 | 对齐前 | 对齐后 |
|------|--------|--------|
| 磁盘 PNG | 9 | **5** |
| lib 引用 | 5 | 5 |
| `audit_assets.py` | exit 1（4 UNUSED） | **exit 0** |

占位图替换属 audit-12，不在本步范围。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
