# Wardio — Capsule Export Preview 导出卡美化（同理 Weekly Pulse）

**Date:** 2026-07-03 · **Package:** Wardio (cursor-ios-batch)

## 现象

- Capsule 导出卡 `padding: 28` 全宽叠层，照片区额外 `DecoratedBox` 与 frame 内框错位
- 预览页无 WYSIWYG 阴影/说明，免费档仅一行小字

## 修复

| 文件 | 变更 |
|------|------|
| `wrdui_exportui_card_widget.dart` | `WrduiCapsuleuiCardWidget`：`LayoutBuilder` 12.5% inset；compact taupe 标签；照片 `BoxFit.cover`；Harmony 横排底栏 |
| `wrdui_capsuleui_export_preview.dart` | 双层阴影、`Matches the card saved to Photos`、免费档/金币 flow panel、`precacheImage`、底栏 Save 固定 |
| `main_tool_flow_test.dart` | 断言 `3 free exports remaining` / `2 free exports remaining` |

## 铁则

- 与 Weekly 一致：阴影在 `RepaintBoundary` 外；WYSIWYG 同一 card widget
- Capsule 预览用 `SingleChildScrollView`+`Column`（非 `ListView`），避免测试视口下 flow panel 未挂载

## Commits（2）

1. `feat(导出): 重构 Capsule 导出卡布局对齐 frame 内框`
2. `feat(界面): 精修 Capsule Export Preview 预览页壳`

## 验证

- `flutter test test/flows/main_tool_flow_test.dart` pass

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
