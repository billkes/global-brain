# Ordiio · UI 精修（Before-After / 导出预览 / Room Photo）

> 日期：2026-07-06  
> 工作区：`output/Ordiio-Flutter/Ordiio/`

## 1. Before & After Log 间距与美化

| 项 | 做法 |
|----|------|
| 间距 | Before / After 输入框间 `SizedBox(height: 16)` |
| 分区 | `MaoraLiftedCard`：Before / After / Photos / Voice |
| 按钮 | `MaoraPillButton.maoraFullWidth`；Save Log 底栏全宽 |
| 文件 | `maora_before_after_layer.dart` · `maora_shared_widgets.dart`（`maoraFullWidth`） |

## 2. Checklist Preview 白底画板 → frame 重生成

### 根因

- `maora_export_frame_ora.png` 原 **1024×1024** AI 图，外围/内层方形白底 + 波浪遮罩
- `BoxFit.fill` 铺满 3:4 导出区 → 预览出现「白底画板」

### 修复

| 项 | 做法 |
|----|------|
| 资源 | `scripts/render_ordiio_export_frame.py` → **1080×1440** 全出血圆角卡；玫瑰粉顶栏 + cream 正文 + 底栏；**无内外白底画板** |
| 导出卡 | `MaoraExportCardWidget` 1080×1440；frame `BoxFit.fill`；固定墨色；chips + checklist bullets |
| 预览 | 阴影在 `RepaintBoundary` 外；Save 固定底栏；280ms ready；`toImage(pixelRatio:1)` |
| 文件 | `maora_export_card_widget.dart` · `maora_export_preview_layer.dart` |

### 复跑资源

```bash
python3 Ordiio/scripts/render_ordiio_export_frame.py
```

## 3. Remix · Add Room Photo 相册通道

| 项 | 做法 |
|----|------|
| 问题 | 仅相机，无相册选图 |
| 修复 | `_maoraPickRoomPhoto(ImageSource)` 统一相机/相册权限；Room Photo 卡片 + **Choose from Gallery** |
| 文件 | `maora_remix_layer.dart` |

## 验证

- `flutter test test/flows/main_tool_flow_test.dart` ✅（Add Room Photo / Export Preview 文案未改）

## 涉及文件

- `lib/.../maora_before_after_layer.dart`
- `lib/.../maora_export_card_widget.dart`
- `lib/.../maora_export_preview_layer.dart`
- `lib/.../maora_remix_layer.dart`
- `lib/.../maora_shared_widgets.dart`
- `assets/panel_raster_bn/maora_export_frame_ora.png`
- `scripts/render_ordiio_export_frame.py`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
- [[2_领域/iOS-Flutter-开发/Flutter-export-frame-aspect-ratio-pitfall]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
