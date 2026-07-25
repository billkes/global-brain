# Bakioo Tab 竖屏背景图接入（2026-07-03）

| 项 | 结论 |
|----|------|
| **问题** | `tab_scene_*` / `root_grain_layer_jh` 在磁盘为 1024 方图、抽象占位，**lib 未引用** |
| **资源** | 重渲染为 **1242×2688** 竖屏；Heatshelf=面包台面 / Crumbvault=储藏架 / Batchroom=搅拌工具 |
| **manifest** | `image_prompts.json` 更新 role+description+photograph prompt；`render_image_prompts_local.py` 增 `BAKIOO_TAB_VARIANTS` + `_draw_bakery_portrait` |
| **代码** | `KaibuAssetKabLaneiu.kabTabSceneForIndex` · `KaibuTabSceneKabBackdropiu` · Tab Shell Stack 铺底 + 渐变 scrim + grain overlay |
| **Shell** | Tab 页 `KaibuGlobalKabShelliu(kabShowHeroMotif:false, kabShowPaperGrain:false)` 避免与实景背景叠水印 |
| **验收** | manifest live 10 条均 ≥5120B；`main_tool_flow_test` pass |
| **上架前** | 有 Pexels/Unsplash key 可对 tab_scene 跑 `fetch_prompt_assets.py` 换真摄影图，路径不变 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
