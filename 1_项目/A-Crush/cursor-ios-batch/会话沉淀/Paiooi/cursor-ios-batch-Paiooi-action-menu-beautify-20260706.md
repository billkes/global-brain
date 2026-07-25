# Paiooi 右上角三点菜单弹窗美化与溢出修复

| 项 | 说明 |
|----|------|
| **需求** | Main Tab Shell 右上角 `⋯` 点击后的 bottom sheet 需美化，对齐 Squircle / cyan 视觉锁 |
| **入口** | `piaii_tab_shell_layer.dart` → `_piaiiShowiiActionMenu`（`Icons.more_horiz`） |
| **美化** | 渐变标题区「Quick Actions」；分组标签 INSIGHTS / VAULT & STORE / SUPPORT；卡片式 `PiaiiActionMenuiiTile`（渐变图标底 + 标题 + 副标题 + chevron）；关键入口分色（导出绿、商店金、举报红） |
| **新增组件** | `piaii_shared_glyphs.dart`：`PiaiiActionMenuiiTile`、`PiaiiActionMenuiiSectionLabel` |
| **溢出 1** | `PiaiiOutlineiiButton` Row 右侧溢出 3.5px（BandTree「Expand/Collapse all」窄宽） |
| **根因 1** | `mainAxisSize: min` + 裸 `Text`，父级约束 ~97.5px 时图标+文案撑破 |
| **修复 1** | 文案改 `Flexible` + `maxLines: 1` + `TextOverflow.ellipsis` |
| **溢出 2** | 美化后菜单 Column 底部溢出 ~216px（小屏高度不足） |
| **根因 2** | `showModalBottomSheet` 默认非 scrollControlled，多分组卡片总高超 viewport |
| **修复 2** | `isScrollControlled: true` + `ConstrainedBox(maxHeight: 88% 屏高)` + `SingleChildScrollView`；菜单项标题/副标题加 ellipsis |
| **文件** | `Paiooi/lib/piaii_paiooi/piaii_surface/piaii_spark_zone/piaii_tab_shell_layer.dart`、`piaii_shared_glyphs.dart` |
| **跨项目** | 见 [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]] §BottomSheet 壳 / 按钮 Row Flexible |
| **验收** | 热重载后点 `⋯` 无黄黑条纹；小屏可滚动；BandTree 展开/收起按钮无横向溢出 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
