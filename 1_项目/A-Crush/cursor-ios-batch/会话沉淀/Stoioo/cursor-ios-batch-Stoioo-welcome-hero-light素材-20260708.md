# Stoioo：Welcome 浅色 Hero 真实素材替换（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · 承接 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-h5-shell启动体验与浅色Welcome-20260708]]。

## 现象

Welcome 顶图「不显示」：浅色模式下 hero 区仅见绿圈 + 红线几何图形，用户以为图片加载失败。

## 根因

| 层 | 说明 |
|----|------|
| 预期 | `<picture>` 浅色默认 `rvszp_welcome_hero_light.png` |
| 实际 | 该文件为 `_gen_rvszp_pngs.py` 生成的 **5.8KB PIL 占位图**（绿圈+红线），非加载失败 |
| 误判 | 与 `data-fallback-mark` SVG 占位视觉相近；bundle 内路径正确，AssetManifest 已含 light PNG |
| 对比 | 深色 `rvszp_welcome_hero.png` 115KB 真实 floral still-life |

## 修复（方案 A）

1. 以深色 hero 为参考，生成同构图浅色 floral still-life（奶油日光、浅粉玫瑰、马蹄莲、浅碗、亚麻布）。
2. 缩放至 **750×900**，写入 `assets/rvszp_vault/rvszp_panels/rvszp_welcome_hero_light.png`（约 1.2MB）。
3. H5 `<picture>` 逻辑不变；浅色系统下自动选用新图。
4. **登记**：`image_prompts.json` 新增 `welcome_hero_light` slot；`资源计划.md` 补行。
5. **防护**：`_gen_rvszp_pngs.py` 禁止再生成/覆盖 `welcome_hero_light` 生产素材。

## 验收

- `flutter clean && flutter run` 冷启动（禁 Hot Restart 验新 PNG）
- 系统浅色：Welcome hex hero 为奶油色 floral 图，非几何占位
- 系统深色：仍为原 dark floral hero

## 反模式

- 用 PIL 几何占位充当 light hero 上线（用户会报「图不显示」）
- 未 `flutter clean` 验收新 asset（bundle 仍带旧 5.8KB 文件）
- 误删/覆盖已产 `rvszp_welcome_hero.png`（dark 真实图须 git 保护）

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-h5-shell启动体验与浅色Welcome-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell启动与主题-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]] §12

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
