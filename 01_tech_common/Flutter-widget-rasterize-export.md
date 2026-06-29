# Flutter Widget 离屏导出（WYSIWYG）

> Care Card / 分享图等「预览即导出」场景。跨项目通用。

## Care Card 导出 WYSIWYG

| 项 | 说明 |
|----|------|
| **现象** | 预览正常，导出 PNG 布局错位、文字位置不对、背景被灰块遮住 |
| **根因** | 预览用窄宽（如 340px）+ `AspectRatio` 布局，导出用 900×1200 另一套 widget；或导出 widget 与预览不是同一棵树 |
| **修复** | 预览与导出**共用同一 900×1200 widget**；预览外层仅 `FittedBox` / `SizedBox` 缩放展示，不改内部布局 |
| **适用** | 有模板底图 + 叠字的卡片导出（Nibioy Care Card；同类功能可复用） |

## 离屏 rasterize 要点

| 项 | 说明 |
|----|------|
| **现象** | `RepaintBoundary.toImage` 空白、模板图未加载、首帧尺寸不对 |
| **根因** | Asset 未 precache；`ViewConfiguration` 与目标像素不一致；单帧 flush 未完成 layout |
| **修复** | ① 导出前 `precacheImage` 模板 asset；② `ViewConfiguration` **固定 900×1200**（与 widget 设计尺寸一致）；③ **双帧** `WidgetsBinding.instance.addPostFrameCallback` flush 再 capture |
| **适用** | 所有 RepaintBoundary / `RenderRepaintBoundary.toImage` 导出 |

## 反模式

| 禁止 | 原因 |
|------|------|
| 340px 宽 `AspectRatio` 布局后再 scale 到 900px | 换尺寸后 flex/文字换行与预览不一致 |
| 文字区用 opaque 灰块 `Container` 衬底 | 遮住模板空白区背景；改用透明或半透明 scrim |
| 预览与导出各写一套 `_buildPreview` / `_buildExport` |  inevitable drift；合并为一个 builder |

## 关联

- A 面 checklist #03 占位图替换：`02_audit_risk/a面研发checklist/03-Flutter图片资源对齐/SKILL.md`
- 批次索引：`03_inbox/Nibioy-20260626批次修复索引.md`
