# Paiooi BandTree 展开折叠 + Nook Vault 弹窗 UI/键盘

| 项 | 说明 |
|----|------|
| **范围** | BandTree Tab 展开/折叠；Save to Nook Vault bottom sheet 美化、限高滚动、键盘适配 |
| **BandTree 按钮** | `Collapse all` 误绑清空搜索；`Expand all` 用 toggle 行为混乱 → `PiaiiSetiiBandExpandAllAction`；互斥显示（有展开→仅 Collapse，全收→仅 Expand） |
| **BandTree 空态** | 无 readings 时不应整页挡树；改顶部轻提示 + 始终展示参考树 |
| **BandTree 美化** | Hero 渐变卡；房间 icon/色；分类卡展开高亮；叶子行 PPM badge；`PiaiiOutlineiiButton` |
| **Vault 弹窗美化** | 渐变头；ROOM TAG chip；READING 卡 + 独立 PPM badge 行；NOOK NOTE；SETTLE-IN TARGET 日期 |
| **限高滚动** | 新增 `PiaiiSheetiiScrollBody`：`ConstrainedBox(maxHeight ≈ 82% 屏)` + `SingleChildScrollView` |
| **键盘：输入不可见** | 曾按 `viewInsets>0` 隐藏 Hero/日期区 + `AnimatedPadding` 双算 → 布局剧变 |
| **键盘：自动关闭** | 同上：键盘弹起触发 rebuild → 条件分支卸组件 → TextField 失焦 → 键盘立刻收起 |
| **最终修复** | ① **稳定 widget 树**（勿随键盘 hide/show 区块）② `showModalBottomSheet` builder 外层 **`Padding(bottom: viewInsets.bottom)`** 抬 sheet ③ 内层 scroll + `FocusNode` + 延迟 `Scrollable.ensureVisible` ④ PPM badge 勿挤在同一 Row |
| **文件** | `piaii_band_tree_layer.dart` · `piaii_modal_sheets.dart` · `piaii_shared_glyphs.dart` · `piaii_redux_actions.dart` · `piaii_redux_reducer.dart` |
| **跨项目** | [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]] §Bottom sheet 键盘弹起勿条件卸组件 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
