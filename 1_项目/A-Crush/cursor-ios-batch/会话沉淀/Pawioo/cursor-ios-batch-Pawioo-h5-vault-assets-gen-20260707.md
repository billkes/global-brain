# Pawioo H5 vault 生产图（2026-07-07）

## 结论

`h5_shell` 包 Phase Assets 权威引用集 = **`资源计划.md` H5 Vault slots** + `paaow_entry.htm` / `paaow_baseline.css` / `paaow_panels/*.js` 内 PNG 路径；**不能**仅以 `lib/` `Image.asset` 为准。

| 指标 | 值 |
|------|-----|
| H5 vault PNG | **8/8** GenerateImage（≥5120B，MD5 各异） |
| Flutter retry | **跳过** — `PaaowPathaoRetryaoVeil` 用 `Icons.wifi_off`，无 `Image.asset` |
| 删 UNUSED | **0**（初盘无 PNG） |
| `audit_assets.py` | exit 1（8 UNUSED 误报 — 脚本不扫 vault JS/CSS） |
| AppIcon | 跳过（pipeline） |

## 槽位

`splash_hero` · `welcome_hero` · `empty_journal` · `export_frame` · `home_tile_ref/journal/house` · `tessellation_bg`

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-pawioo-h5-shell-offline-20260707]]
