# Bakioo Agent GenerateImage 全量替换（2026-07-03）

| 项 | 结论 |
|----|------|
| **需求** | 不用 `render_image_prompts_local.py` / Unsplash·Pexels；Cursor Agent **GenerateImage** 直出 |
| **范围** | `assets/panel_raster_it/` **10 张**；**未动** `ios/Runner/Assets.xcassets/` |
| **安装** | Agent 输出 → cover crop 至 `image_prompts.json` `recommendedSize` → 写回 manifest 路径 |
| **验收** | 10 张均 ≥5120B；`main_tool_flow_test` pass |
| **注意** | `install_generated.py` 默认 1024² 勿用；竖版须按 manifest 尺寸 cover fit |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
