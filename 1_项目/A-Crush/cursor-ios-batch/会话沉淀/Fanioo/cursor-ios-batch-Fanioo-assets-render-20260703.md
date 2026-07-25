# Fanioo 87-0701 assets 纯色占位修复（2026-07-03）

## 现象
- Phase10 写入 5 张 `rtfam_*` 为 **unique_colors=1 纯色 stub**（`write_minimal_placeholder_png`）
- 6 张 layout slot（tab_scene / welcome_hero / empty_state / root_grain_no）lib 未引用

## 处理
- `scripts/render_rtfam_assets.py` 程序化重绘 5 张 live 图（grain / scrim / export frame / chrome / splash）
- 删 6 张 UNUSED slot PNG；`assetSlots: []`；`image_prompts.json` 缩至 5 条
- 权威引用集 = `RtfamAssetLane`（5 const）

## 验收
- 5/5 PNG ≥5120B、多色非 uniform
- Tab / 空态仍用 Icon，无 raster

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
