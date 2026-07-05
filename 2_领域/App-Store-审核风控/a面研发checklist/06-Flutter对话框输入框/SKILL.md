---
name: check-flutter-dialog-textfield
description: >-
  A 面研发 check 第 6 步：检测并修复单个 Flutter 工程中带输入框的居中弹窗（AlertDialog）
  关闭时 TextEditingController 红屏崩溃问题。覆盖 showDialog + TextField + Cancel/Confirm、
  直接 Navigator.pop、controller 生命周期未延迟释放。
  当用户提到「对话框输入框」「弹窗红屏」「TextEditingController was used after being disposed」
  「showDialog TextField」「hkpemPopDialog」时使用。
---

# 06 Flutter 对话框输入框

> 路径约定见主 `SKILL.md`「项目目录约定」。**一次只处理一个 `<项目>`。**

与 AnimatedContainer 圆角陷阱同属 `cursor-ios-batch/docs/Flutter常见陷阱.md` 运行时类问题；自动校验见本目录 `scripts/audit_dialog_textfield.py`。

## 现象

`showDialog` 内带 `TextField` 的居中弹窗，输入内容后点 **Cancel / Confirm / Submit** 红屏：

```text
A TextEditingController was used after being disposed.
```

**原因**：`Navigator.pop` 后 `State.dispose()` 立刻 `controller.dispose()`，退场动画期间 `TextField` 仍会 rebuild 并访问 controller；或未 unfocus 直接 pop。

## 硬性规范

| 禁止 | 必须 |
|------|------|
| 弹窗 `StatefulWidget` 在 `dispose()` 里直接 `_ctrl.dispose()` | `hkpemDeferDialogControllerDisposal(context, [_ctrl, ...])` |
| 按钮里直接 `Navigator.pop(context)`（输入框可能有焦点） | `hkpemPopDialog(context, result?)` |
| 在 `showDialog` 外层方法里 `final ctrl = TextEditingController()` 内联给 `AlertDialog` | 弹窗独立 `StatefulWidget`，controller 在 `initState` 创建 |
| pop 后立即 `ctrl.dispose()` 或永不 dispose | 等 route 动画 `dismissed` 再 dispose |

## 检测

### Step 1: 是否存在带输入框的居中弹窗

```bash
rg -l 'showDialog' <项目>/lib --glob '*.dart' | xargs rg -l 'TextField|TextFormField' 2>/dev/null
rg -n 'AlertDialog' <项目>/lib --glob '*.dart' -A 8 | rg 'TextField|TextFormField'
```

无 `AlertDialog` + `TextField` 组合 → **N/A**，跳过本步。

### Step 2: 高风险写法

```bash
rg -n 'final\s+\w+\s*=\s*TextEditingController\s*\(\)' <项目>/lib --glob '*.dart'
rg -n 'Navigator\.(of\(context\)\.)?pop' <项目>/lib --glob '*.dart' | rg -i 'dialog|ctx|alert'
rg -n 'hkpemPopDialog|hkpemDeferDialogControllerDisposal' <项目>/lib --glob '*.dart'
```

| 情况 | 判定 |
|------|------|
| `AlertDialog` 的 `content:` 为 `TextField`，按钮用 `Navigator.pop` | ❌ |
| `showDialog` 外层内联 `TextEditingController()` 传给弹窗 | ❌ |
| 弹窗 `dispose()` 直接 `_ctrl.dispose()` | ❌ |
| 有输入框弹窗但项目无 `hkpemPopDialog` helper | ❌ |
| 已用 helper + `StatefulWidget` 弹窗 | ✅ |

### Step 3: 自动校验（推荐）

```bash
python3 scripts/audit_dialog_textfield.py <项目>
```

脚本路径：本技能目录 `06-Flutter对话框输入框/scripts/audit_dialog_textfield.py`。退出码：`0`=通过，`1`=有问题。

### 判定输出

```
| 类型 | 数量 | 说明 |
|------|------|------|
| AlertDialog+TextField 弹窗 | N | 文件:行号 |
| 缺 hkpemPopDialog | M | ... |
| 缺 hkpemDeferDialogControllerDisposal | K | ... |
```

无问题 → ✅ N/A 或 ✅ 通过。

## 修复

1. **在 UI helper 文件实现两个函数**（若项目尚无；典型路径 `lib/**/ui_widgets.dart` 或 `*_ui_widgets.dart`）：

   ```dart
   void hkpemPopDialog<T>(BuildContext context, [T? result]) {
     FocusManager.instance.primaryFocus?.unfocus();
     WidgetsBinding.instance.addPostFrameCallback((_) {
       if (context.mounted) Navigator.of(context).pop(result);
     });
   }

   void hkpemDeferDialogControllerDisposal(
     BuildContext context,
     List<TextEditingController> controllers,
   ) {
     final animation = ModalRoute.of(context)?.animation;
     if (animation == null) {
       for (final ctrl in controllers) {
         ctrl.dispose();
       }
       return;
     }
     void onStatus(AnimationStatus status) {
       if (status == AnimationStatus.dismissed) {
         animation.removeStatusListener(onStatus);
         for (final ctrl in controllers) {
           ctrl.dispose();
         }
       }
     }
     if (animation.status == AnimationStatus.dismissed) {
       for (final ctrl in controllers) {
         ctrl.dispose();
       }
       return;
     }
     animation.addStatusListener(onStatus);
   }
   ```

2. **每个带输入框的 `AlertDialog` 改为独立 `StatefulWidget`**：
   - `initState`：`TextEditingController()`
   - `dispose`：`hkpemDeferDialogControllerDisposal(context, [_ctrl])`
   - Cancel / Confirm：`hkpemPopDialog(context, result?)`
   - 弹窗关闭后的 SnackBar / 回调放在 `showDialog(...).then(...)` 或 `await showDialog` 外层，勿在 pop 同一帧用已卸载的 dialog context

3. **验证**：

   ```bash
   python3 scripts/audit_dialog_textfield.py <项目>
   flutter analyze <项目>/lib
   ```

4. **手工复现**（必做）：打开弹窗 → 输入文字 → 点 Cancel → 再打开 → 输入 → 点 Confirm，确认无红屏。

## 提交信息

```
fix(ui): 修复带输入框弹窗关闭时 controller 红屏

- 新增 hkpemPopDialog / hkpemDeferDialogControllerDisposal
- AlertDialog+TextField 改为 StatefulWidget 弹窗
- 关闭前先 unfocus，退场动画结束后再 dispose controller
```

## 常见模式（参考）

| 模式 | 处理 |
|------|------|
| 外层 `final ctrl = TextEditingController(); showDialog(...)` | 抽成 `_XxxDialog extends StatefulWidget` |
| Submit 后 `ScaffoldMessenger.of(context)` 在 dialog 内 pop 前调用 | pop 返回 `bool`，外层 `.then` 再 showSnackBar |
| 底部 sheet 带输入框（非 AlertDialog） | 须 **StatefulWidget sheet** + `hkpemDeferDialogControllerDisposal(routeAnimation, ctrls)`；**禁止** `await showModalBottomSheet` 后外层 dispose；加 `SingleChildScrollView`（Quotoo Tier Editor） |
| 纯文案 Confirm 弹窗（无 TextField） | 不在本步范围 |

## 附加资源

- 校验脚本：[scripts/audit_dialog_textfield.py](scripts/audit_dialog_textfield.py)
- 批次文档：`cursor-ios-batch/docs/Flutter常见陷阱.md` §2
- 批次文档：`cursor-ios-batch/docs/Flutter常见陷阱.md` §2

## 导航
- 上级：[[2_领域/App-Store-审核风控/a面研发checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
