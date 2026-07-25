# Paiooi Report Concern 键盘弹起 Column 溢出

| 项 | 说明 |
|----|------|
| **现象** | Report 页聚焦 `TextField` 时 `RenderFlex overflowed by 4.0 pixels on the bottom`；栈指向 `piaii_report_layer.dart:62` Column |
| **根因** | `Scaffold` 默认 `resizeToAvoidBottomInset: true` 已随键盘缩小 body；底栏 `Padding(bottom: MediaQuery.viewInsetsOf(context).bottom + 8)` **重复计入键盘 inset** |
| **修复** | 去掉 footer 的 `viewInsets.bottom`；`SafeArea(top: false)` + `const EdgeInsets.fromLTRB(16, 8, 16, 8)`；上方 `Expanded` + `ListView(keyboardDismissBehavior: onDrag)` 不变 |
| **文件** | `Paiooi/lib/piaii_paiooi/piaii_surface/piaii_spark_zone/piaii_report_layer.dart` |
| **跨项目** | 见 [[2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls]] §Scaffold resize 与 footer viewInsets 双算 |
| **验收** | 热重载后 Report 页聚焦输入框，无黄黑 overflow 条；Send 按钮仍贴键盘上方 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
