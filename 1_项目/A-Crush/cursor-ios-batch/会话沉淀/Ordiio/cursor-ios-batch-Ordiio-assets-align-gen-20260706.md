# Ordiio Assets 审计 + manifest 对齐 + GenerateImage 全量替换

**日期**: 2026-07-06 · **包**: Ordiio (87-0701-0703) · **产出**: `output/Ordiio-Flutter/Ordiio/`

## 背景（Ask 阶段发现）

| 指标 | 审计时 |
|------|--------|
| 磁盘 PNG | 8（`maora_*_ora`） |
| lib 引用 | 8（`MaoraAssetPaths` + 间接 `maoraThumbAsset`） |
| `audit_assets.py` | **exit 0**（运行时对齐） |
| `image_prompts.json` live | **12**（含 4 条 Phase3 layout slot） |
| `audit_placeholders.py` | **exit 1**（4 MISSING：tab_scene×3 + root_grain） |
| icon 槽位 | 2 条 skipped（Material Icons） |
| `.build-state` | `phase6_image_placeholder: 8` |

**权威路径**：`本包视觉锁.json` → `assetBrief`（8 条）；Phase3 `assetSlots` 仍写 tab_scene / root_grain / icon slot，实现已切 `maora_*` 别名。

## 操作（Agent 阶段）

### 1. Manifest 对齐

- `image_prompts.json` / `image_prompts.md`：删 4 条废弃 slot（`tab_scene_*`、`root_grain_layer_no`）；live 缩至 **8** + skipped **2**
- `本包资源布局.json` · `本包维度锁.json`：`assetSlots` 改指向 `maora_*` 8 路径 + icon skipped 2 条
- `资源说明.md`：重写 live / skipped / removed 清单

### 2. 配图

- GenerateImage ×8 → `install_generated.py --force` → `assets/panel_raster_bn/`
- 输出统一 1024×1024 RGB PNG（脚本默认 resize），MD5 全变、无重复

## 验收

| 检查 | 结果 |
|------|------|
| live manifest | **8** |
| `audit_assets.py` | exit 0（disk=8 referenced=8） |
| `audit_placeholders.py` | exit 0（无 MISSING、无 MD5 重复） |

## 结论

- **运行时对齐 ≠ manifest 对齐**：Ordiio 与 Swaioo 同型——代码已用 `assetBrief` 路径，manifest 仍 live 12 条 → `audit_placeholders` 假红。
- Tab / 空态 / Welcome hero **勿补 raster**（Material Icons + icon-only 空态，见 `资源计划.md`）。
- `root_grain_layer_no` 已由 `maora_paper_grain_ora` 替代，勿恢复旧 slot 文件。

## 关联会话

- 同日另有 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Ordiio/cursor-ios-batch-Ordiio-export-frame-regen-20260706|export-frame 程序化重生成]]（1080×1440 全出血卡）；若后续再改 export frame，以最新会话为准。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 踩坑：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
