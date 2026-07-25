# Ordiio · 导出 frame 重生成 + 预览重设计

> 日期：2026-07-06  
> 包：`output/Ordiio-Flutter/`

## 问题

Checklist Preview 导出卡背景 `maora_export_frame_ora.png` 为 1024×1024 AI 图，外围/中间带方形白底画板与波浪遮罩，叠字后 WYSIWYG 观感差。

## 修复

| 项 | 做法 |
|----|------|
| 资源 | `scripts/render_ordiio_export_frame.py` 程序化生成 **1080×1440** 全出血圆角卡：玫瑰粉顶栏装饰 + cream 正文 + 底栏，**无外层/内层白底画板** |
| 导出卡 | `MaoraExportCardWidget` 固定 1080×1440；frame `BoxFit.fill`；固定墨色；zone/container/chips/checklist bullets/footer fit score |
| 预览 | 阴影在 `RepaintBoundary` 外；Save 固定底栏；280ms ready 门禁；`toImage(pixelRatio:1)` |

## 验证

- `flutter test test/flows/main_tool_flow_test.dart` ✅

## 导航

- 同批汇总：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Ordiio/cursor-ios-batch-Ordiio-ui-export-room-20260706]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Ordiio]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
- [[2_领域/iOS-Flutter-开发/Flutter-export-frame-aspect-ratio-pitfall]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
