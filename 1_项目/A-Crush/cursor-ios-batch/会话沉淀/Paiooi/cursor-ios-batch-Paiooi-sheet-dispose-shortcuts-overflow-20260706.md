# Paiooi Sheet dispose 安全 + 布局溢出修复

| 项 | 说明 |
|----|------|
| **范围** | 真机/热重载日志中的 Widget 异常：sheet 关闭、窄按钮、Unlock Shortcuts 网格卡 |
| **dispose 红屏** | `Looking up a deactivated widget's ancestor is unsafe` — `_PiaiiVaultSaveiiSheet` / `_PiaiiDailyCheckiiSheet` / Quick Edit 的 `dispose` 调用 `piaiiDeferiiControllerDisposal(context, …)`，内部 `ModalRoute.of(context)` 在 element 已 deactivate 后查 ancestor |
| **dispose 修复** | ① `piaiiDeferiiControllerDisposal` 改签名：只收 **`Animation<double>?`**，禁止 BuildContext<br>② 新增 **`PiaiiSheetiiRouteAnimMixin`**：`didChangeDependencies` 缓存 `ModalRoute.of(context)?.animation`；dispose 用 `piaiiCachedRouteAnimii`<br>③ Quick Edit / Vault Save / Daily Check 三 sheet State 混入 mixin |
| **LateInitializationError** | 热重载后 `_piaiiPpmFocusii has not been initialized` — `late` FocusNode 在 initState 赋值，热重载不 rerun initState 但 dispose 已跑 |
| **FocusNode 修复** | Vault / Daily Check：`final FocusNode _piaiiPpmFocusii = FocusNode()` 字段直初始化；listener 仍在 initState 注册；dispose 直接 dispose FocusNode（不走 defer helper） |
| **Outline 按钮横向溢出** | Nook 页 `Row` 两 `Expanded` + `PiaiiOutlineiiButton`，约束 ~97.5px：`RenderFlex overflowed 3.5px on the right` |
| **Outline 修复** | `PiaiiOutlineiiButton` 内 Row 外包 **`FittedBox(fit: BoxFit.scaleDown)`**；horizontal padding 16→12；文案单行 ellipsis |
| **Unlock Shortcuts 纵向溢出** | `piaii_shortcuts_unlock_layer.dart` 2 列 Grid `mainAxisExtent: 160`，卡内 padding 16×2 → 内容区 h≈128；Column 含 title + subtitle + Spacer + FilledButton → **overflow 10px bottom**（约束 w=133.5, h=128） |
| **Shortcuts 修复** | ① `mainAxisExtent: 176` ② `Positioned.fill` 撑满单元格 ③ 卡 padding 12 ④ subtitle 包 **`Expanded` + maxLines/ellipsis** ⑤ 按钮 **`visualDensity: compact`** |
| **其它日志** | tab 三点菜单 / Report 键盘 overflow — 前序会话已修（scroll + SafeArea 无双算 viewInsets）；若仍见黄条需 **Hot Restart** |
| **文件** | `piaii_shared_glyphs.dart` · `piaii_modal_sheets.dart` · `piaii_shortcuts_unlock_layer.dart` |
| **验证** | Hot Restart 后：开关 Vault / Log check sheet 无 deactivated 断言；Nook 底栏双按钮无横向溢出；Unlock Shortcuts 四卡无纵向溢出 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
