# Fanioo Prep Card 预览底色（2026-07-03）

**Package:** Fanioo-Flutter · **File:** `rtfam_prep_card_preview.dart`

## 问题

`rtfam_export_prep_card_frame.png` 视觉锁定义为 **透明中心 + 仅边框**（`本包视觉锁.json` role: export_frame）。Stack 若只叠 frame PNG，会透出 GlobalBackground 浅色纹理，导致白字难读、导出 WYSIWYG 不一致。

## 修复

1. **画布底色**：Stack 首层 `DecoratedBox`，渐变 `#1A3354 → #0B1F3A`（对齐 paletteAnchors）
2. **Frame 层**：保留 PNG 叠在上；errorBuilder 改 `SizedBox.shrink()`（底色已由 canvas 承担）
3. **照片槽**：Idol / Closet 分色渐变底 + 金色细边框；空态图标 + 标签
4. **泳道标签**：Chip 改 gold border pill（半透明 navy 底）
5. **屏幕预览**：RepaintBoundary 外包圆角阴影，与详情页卡片层次一致

## 复用 checklist

| 场景 | 做法 |
|------|------|
| 透明 frame 导出卡 | 固定尺寸 Stack：gradient canvas → frame PNG → content |
| 导出栅格化 | RepaintBoundary 须包含 canvas 层，勿依赖 Scaffold 背景 |
| 文字色 | 用 `#F5F0E6`（onPrimary），禁裸 `Colors.white` 大面积 |

## 验证

```bash
dart analyze lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_prep_card_preview.dart
```

## 关联

- 同批 UI 美化：`cursor-ios-batch-Fanioo-iap-compose-ui-polish-20260703.md`（Coin Store · Compose Look）
- 导出 WYSIWYG 通用模式：`Flutter-widget-rasterize-export.md`（Inkloo 900×1200 固定 canvas 先例）
- 会话沉淀：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-hukess-session-20260703.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
