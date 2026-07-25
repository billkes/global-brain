# Naiioo H5 shell 生产图（2026-07-08）

## 结论

`h5_modular_svg` 包 Phase Assets：初盘 **0 PNG**（仅 vault JS/CSS/SVG/HTM），4 live slot 全部由 Agent GenerateImage 落地。

| 指标 | 值 |
|------|-----|
| Flutter retry | **1/1** `zsnar_panel_retry_offline.png` 320×240 |
| H5 vault panels | **3/3** splash_mark · welcome_hero · export_frame |
| 删 UNUSED | **0** |
| `audit_assets.py` | exit 1（3 vault + marks.svg 误报 — 脚本不扫 `zsnar_core.js`） |
| AppIcon | 跳过（pipeline） |

## 引用集（h5_shell）

= `lib/` `Image.asset`（1）+ `资源计划.md` H5 Vault slots（3）+ `zsnar_core.js` 内 `src=`；**勿**因 audit_assets UNUSED 删 vault PNG。

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-vault-assets-gen-20260707]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
