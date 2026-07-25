# Teavoo production assets（GenerateImage 504 → 主题本地 render）

> 日期：2026-07-06 · 包：Teavoo · phase：Assets production

## 结论

- lib-first 6 条 = 磁盘 6 张 = `image_prompts.json` live 6；`audit_assets.py` / `audit_placeholders.py` 均 exit 0
- GenerateImage ×6 全部 504 → 回退 `scripts/render_teavoo_assets.py`（赤陶/橄榄/奶油茶旅主题：grain · export frame · splash band · welcome still life · tea mascot · discover compass）
- 体积 192KB–814KB，MD5 各异；无 UNUSED 可删（audit-11 已清 `assets/fttez/` 与 tab beta/gamma）

## 陷阱

- `image_prompts.md` 仍列 12 live + `assets/fttez/*` 旧路径；**以 `FttezLaneAssets` + `image_prompts.json` 为准**
- 小尺寸 tab_scene（400×400）纯矢量绘制易 <5120B；须叠 `effect_noise` + brushed metal overlay
- `本包视觉锁.json` `assetBrief` 仍写 fttez 路径，与运行时 `surface_raster_bn`/`glyph_raster_js` 脱节（文档债，非运行时断链）

## 导航

- 上级：[[2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls]]
- 前置：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/cursor-ios-batch-Teavoo-assets-align-20260706]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/cursor-ios-batch-Teavoo-placeholders-gen-20260706]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Teavoo]]
