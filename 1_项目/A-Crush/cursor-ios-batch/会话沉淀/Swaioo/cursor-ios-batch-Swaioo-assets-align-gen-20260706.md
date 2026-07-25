# Swaioo Assets 审计 + manifest 对齐 + GenerateImage 全量替换

**日期**: 2026-07-06 · **包**: Swaioo (87-0701-0703) · **产出**: `output/Swaioo-Flutter/Swaioo/`

## 背景（Ask 阶段发现）

| 指标 | 审计时 |
|------|--------|
| 磁盘 PNG | 14（`swuva_*`） |
| lib 引用 | 14（`SwuvaAssetuvPaths` + `swuva_offline_uv_catalog`） |
| `audit_assets.py` | **exit 0**（运行时对齐） |
| `image_prompts.json` live | **20**（含 6 条 Phase3 layout slot） |
| `audit_placeholders.py` | **exit 1**（6 MISSING） |
| 单张体积 | ~16–82 KB（本地 render 占位） |
| AppIcon | dark/tinted/default **同 MD5** |

**权威路径**：`本包视觉锁.json` → `assetBrief`（14 条）；Designer 已废弃 tab_scene×3 / root_grain / welcome_hero / empty_state（Material Icons + icon-only 空态）。

## 操作（Agent 阶段）

1. **Manifest 对齐**
   - `image_prompts.json`：6 条 Phase3 slot → `skipped: true` + skipReason
   - `本包资源布局.json` · `本包维度锁.json` → `assetSlots: []`
   - 重写 `image_prompts.md` · `资源说明.md`（14 live）
2. **配图**：GenerateImage ×14 → PIL 按 `recommendedSize` 写入 `assets/raster_uv_vault_tt/`（439 KB–1.9 MB，MD5 各异）
3. **AppIcon**：GenerateImage ×3（default / dark / tinted），1024×1024，MD5 已分化

## 验收

| 检查 | 结果 |
|------|------|
| live manifest | **14** |
| `audit_assets.py` | exit 0 |
| `audit_placeholders.py` | exit 0 |
| `phase9_asset_gate` | **True** |

## 结论

- **运行时对齐 ≠ manifest 对齐**：Swaioo 代码早已切到 `assetBrief`，但 Phase3 slot 仍占 manifest live 位，导致 `audit_placeholders` 假红。
- 清 slot + GenerateImage 后体积从 ~20 KB 升至 600 KB–2 MB 级，与 Paiooi audit-12 / Nailoo 20260706 同标准。
- Tab / 空状态勿补 raster；grain 别名 `swuva_linen_uv_grain_tt`，非 `root_uv_grain_layer_zs`。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 踩坑：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
