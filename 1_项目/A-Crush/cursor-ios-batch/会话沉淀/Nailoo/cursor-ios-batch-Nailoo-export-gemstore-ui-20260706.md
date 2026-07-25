# Nailoo — 导出卡合成 + GemStore 差异化布局

> 日期：2026-07-06  
> 工作区：`output/Nailoo-Flutter/Nailoo`  
> 状态：已完成实现；主流程测试曾通过（导出段），GemStore 无专项测试

## 背景

用户先后提出三项 UI 任务：

1. **审计**：对照 `功能文档.md` / `视觉蓝图.md` 检查导出卡「约束 + 设计导出效果」是否完成  
2. **修复 + 美化**：Quick Share Card、Salon Prep Card 合成布局  
3. **差异化**：GemStore 内购页两个商品列表换展现形式

## 结论（审计）

| 维度 | 修复前 | 修复后 |
|------|--------|--------|
| 3:4 + RepaintBoundary WYSIWYG | ✅ | ✅ |
| 帧图资源加载 | ✅ | ✅ |
| 免费额度 / Save to Photos 门控 | ✅ | ✅ |
| Risograph header band | ❌ | ✅ |
| 内容映射帧图安全区 | ❌ | ✅ |
| Share：palette strip、saved date、contain 照片 | ❌ | ✅ |
| Prep：64×64 thumb、checklist 面板、Nailoo footer | ❌ | ✅ |

**根因**：原实现用 `Column + Spacer + Padding(20)` 堆内容，未按 `视觉蓝图.md` §Export Card Composition 做图层栈与比例安全区映射，导致截图中标题截断「W」、照片压框、清单贴底溢出。

## 实现摘要

### 导出卡合成（新增共享组件）

**文件**：`lib/nauji_nailoo/nauji_drift_lane/nauji_drift_lane_leaf/nauji_export_uj_compose.dart`

- `NaujiShareujExportCard`：surface 底 → 帧图 → 88pt riso band → 安全区内 chips / photo well(contain) / title / saved date  
- `NaujiPrepujExportCard`：surfaceVariant 底 → 帧图 → header「Salon Visit Prep」→ meta + 备注卡片 + 64×64 thumb → 深色 checklist 面板 → footer「Nailoo」  
- `NaujiExportujFrameInsets`：按 900×1200 帧图内边框定义 fractional safe insets

**改动文件**：

- `nauji_export_uj_share.dart` — 引用 `NaujiShareujExportCard`  
- `nauji_export_uj_prep.dart` — 引用 `NaujiPrepujExportCard`

### GemStore 两列表差异化

**文件**：`nauji_gem_uj_store.dart`

| 区块 | 布局 | 视觉 |
|------|------|------|
| **Limited-Time Promo**（置顶） | 横滑 292×224 | 暖色横幅 + 深色渐变卡 + riso 顶条 + 金色 CTA + 浮动折扣角标 |
| **Standard Packs**（在下） | 2 列网格 `aspectRatio: 1.28` | 浅色货架格 + 左主色竖条 + 描边价格钮；最高价标「Max」 |

符合 `视觉蓝图.md` §IAP Store Layout Canon（禁止纯 ListTile；标准双列 + 促销横滑）。

## 验证

- `flutter test test/flows/main_tool_flow_test.dart` — 导出段曾 PASS  
- `nauji_export_uj_compose.dart` / `nauji_gem_uj_store.dart` — linter 无 error  
- 模拟器截图待用户复验 GemStore 与导出预览

## 可复用经验（单包级）

1. **导出帧图 WYSIWYG**：动态内容必须用 `LayoutBuilder` + fractional `Positioned`/`Padding` 对齐帧图内圆角框，禁止在帧上直接 `Column+Spacer` 裸堆。  
2. **IAP 差异化**：同页两列表可通过「顺序对调 + 卡片纵横比 + CTA 样式（实心 vs 描边）+ 区块横幅」区分，无需违反蓝图网格/横滑约束。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
