# Swaioo · Customize Flair 美化 + 导出卡深色对比度与画框对齐

> 日期：2026-07-06  
> 包：`output/Swaioo-Flutter/`  
> 关联：Phase 5 UI 精修、导出 checklist WYSIWYG

## 背景

1. **Customize flair** 页面布局简陋，与 Coin Store / 视觉蓝图 §18 差距大。  
2. **Export checklist** 预览在深色模式下文字对比度不足；文案未落在固定背景图 `swuva_checklist_uv_export_tt.png` 的内框 cream 安全区。

## 根因

### Customize flair

- 原实现仅 GridView + 底部纯文本，缺 intro 卡、余额条、进度与 bundle 玻璃栏。

### 导出卡对比度

- 背景 raster **固定浅奶油色**，文字却用 `Theme.of(context).textTheme` + `colorScheme`（深色模式 `onSurface` 为浅色）。
- `RepaintBoundary.toImage` 截的是同一 widget → 预览与保存到相册的 PNG 均不可读。

### 导出卡画框对齐

- padding `(28, 36, 28, 28)` 过紧，标题/checklist 压到玫瑰金内框与顶部 medallion 装饰区。
- 叠加 `SwuvaPivotuvHub` 与图内 medallion 重复占位。

## 图片安全区（`swuva_checklist_uv_export_tt.png`）

| 边 | 比例 | 360×480 像素 |
|----|------|--------------|
| 左/右 | 15% | 54px |
| 顶 | 16%（medallion 下） | 78px |
| 底 | 10% | 48px |

中央 cream 区为唯一适合叠字区域；装饰扇形/侧栏不可放正文。

## 改动摘要

### Customize flair（`swuva_flair_uv_unlock_layer.dart`）

- 可滚动主体 + 底部固定 bundle 栏。
- Intro 玻璃卡（Pivot + 说明 + 解锁进度条）、余额条、Section「Profile badges」+ X/5 计数。
- 徽章 tile：tier 图标/色、Neumorphic well、Equipped/Tap to equip/coins pill、锁定半透明遮罩。
- 底部 bundle 玻璃卡 + 渐变 hint + Unlock Full Flair Set。

### 导出卡（`swuva_export_uv_card.dart`）

- **固定墨色**（不随 App 深浅主题）：`_swuvaInkuvPrimary` `#3D3229` 等；chip 固定浅底 `#F5F0E8`。
- **安全区 padding**：`EdgeInsets.fromLTRB(54, 78, 54, 48)`。
- 移除重复 `SwuvaPivotuvHub`；flair pill 用固定 rose accent。

业务逻辑（解锁/装备/扣费/RepaintBoundary 导出）未改。

## 验证

- `flutter analyze` 两文件无 issue。
- 手动：深色模式下 Export Preview 标题/清单/日期均深色可读；文案不越内框。

## 涉及文件

- `lib/.../swuva_flair_uv_unlock_layer.dart`
- `lib/.../swuva_export_uv_card.dart`
- 资源：`assets/raster_uv_vault_tt/swuva_checklist_uv_export_tt.png`（只读分析，未改）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 跨项目踩坑：[[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]] §固定浅色导出 frame 勿跟 App 主题走字色
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
