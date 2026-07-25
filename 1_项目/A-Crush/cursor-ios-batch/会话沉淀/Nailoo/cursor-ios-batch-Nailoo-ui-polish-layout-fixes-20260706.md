# Nailoo — UI 美化与移动端布局溢出修复

> 日期：2026-07-06  
> 工作区：`output/Nailoo-Flutter/Nailoo`  
> 状态：已完成；8 次本地提交，工作区干净

## 背景

同一会话内用户连续提出 GemStore、Capture Nail Photo、Salon Prep Card 预览在真机/移动端报错或观感粗糙，要求通过测试框架定位并修复。

## 变更摘要

### 1. IAP 充值加载遮罩（`nauji_shared_uj_widgets.dart`）

- `NaujiPurchaseujOverlay`：Risograph 卡片 + 条纹顶栏 + 渐变图标 + 静态三点指示（无旋转动画，符合 motion spec）
- GemStore / 导出 Save 共用；导出页传 `FontAwesomeIcons.image`

### 2. GemStore 标准包网格溢出（`nauji_gem_uj_store.dart`）

| 现象 | 根因 | 修复 |
|------|------|------|
| Standard Packs 黄黑条纹 ~4px（390pt）/ ~45px（320pt） | `childAspectRatio:1.28` 格高不足 + Column 固定内容 | 改为 **1.06**；卡片 `SizedBox.expand` + 紧凑 padding；币数/价格 `FittedBox` |
| 余额行 / AppBar 横向溢出 | 大数字 + 标题 Row 无约束 | 余额改 Column；AppBar 标题 `FittedBox` |

**测试**：`test/flows/gem_store_layout_test.dart`（390×844、320×568）

### 3. Capture Nail Photo 美化（`nauji_camera_uj_capture.dart`）

- 暗角 + 颗粒背景；3:4 取景框 + 暖色角标
- Risograph 提示卡 + 底部快门控制栏
- **测试**：`test/flows/camera_capture_layout_test.dart`

### 4. Salon Prep Card 预览溢出（`nauji_export_uj_compose.dart`）

| 现象 | 根因 | 修复 |
|------|------|------|
| 真机预览 RenderFlex overflow | 3:4 安全区内 Hero + 双备注 + Checklist + 独立 footer 超出高度 | **`FittedBox(scaleDown)`** 包裹内容列；缩略图 **64×64**；footer 并入列；`Image.file` 加 `errorBuilder` |

**测试**：`test/flows/export_prep_layout_test.dart`（预览页 + compose 组件）

### 5. Git 提交拆分（master 领先 origin 8 commits）

| SHA | 说明 |
|-----|------|
| `939887d` | 皮肤 raster 压缩 + riso header |
| `c292e0b` | 加载遮罩 |
| `40265fe` | 导出 compose + Prep 溢出修复 + 测试 |
| `a29629a` | GemStore + IAP + 测试 |
| `829ca8d` | 拍照页 + 测试 |
| `c484ea7` | Shade/Bloom/Entry Detail |
| `8accbf6` | 构建状态 / iOS 工程 / 功能文档 |
| `590da79` | 根 `.gitignore` 补 `build/` |

## 测试踩坑（本会话）

- **Widget test 中 `Image.file` 喂无效 JPEG**（`List.filled(0xFF)`）→ `pump` 长时间挂起、exit 1；改用 **无照片** 或 harness 有效 mock 图
- **`naujiWaitForText` + Wallet 异步 boot** 会清空 `naujiEntriesuj` → 预览页测试需 **手动 hydrate** entry + `naujiDocsujRoot`

## 可复用铁则

1. **IAP 网格卡**：先算 `(屏宽-padding-spacing)/2 ÷ aspectRatio` 是否容纳 icon+双行+按钮，再定 `childAspectRatio`
2. **导出帧 3:4 动态区**：`Column+Spacer` 在 fractional safe area 内易溢 → **`LayoutBuilder` + `FittedBox(scaleDown)`** 保 WYSIWYG
3. **布局回归**：专测文件 + `FlutterError.onError` 收集 `overflowed` 字符串，比肉眼扫 simulator 稳

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Nailoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]]
- [[2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
