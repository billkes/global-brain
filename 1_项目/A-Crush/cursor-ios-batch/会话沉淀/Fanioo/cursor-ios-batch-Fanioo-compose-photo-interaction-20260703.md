# Fanioo Compose Look 照片交互 + SnackBar 修复（2026-07-03）

**Package:** Fanioo-Flutter · **Prefix:** `rtfam` · **架构:** MVP + setState

---

## 1. 问题背景

用户反馈 Compose Look 页 **CLOSET PHOTO** 点占位框无反应；原逻辑 Gallery→idol、Camera→closet，closet 无法从相册选图。

---

## 2. 照片交互优化

### 改动文件

| 文件 | 改动 |
|------|------|
| `rtfam_shared_widgets.dart` | `rtfamSoftPhotoPreview` 增 `rtfamOnTap` / `rtfamEmptyHint`；空态「Tap to add」；有图「Change」角标 |
| `rtfam_compose_layer.dart` | `_RtfamComposePhotoSlot`；`_RtfamMediaTargetSheet`；MEDIA 工具栏先选槽；可点击预览 + `_RtfamPhotoSourceSheet` |
| `rtfam_camera_capture.dart` | `rtfamFilePrefix`（`idol` / `closet`）；始终落盘 `rtfamPhotoDir()` |

### 交互规则

- **MEDIA Gallery / Camera** → 先弹 `_RtfamMediaTargetSheet` 选 Idol / Closet，再执行选图或拍照
- **点照片槽** → sheet：Gallery / Camera / Remove（closet 可相册）
- 移除 Idol Photo 时清空 `appliedPreset`

### 相机图不显示（2026-07-03 二轮）

**用户反馈**：MEDIA 栏 Gallery/Camera 不清楚进哪个槽；相机拍完预览仍空。

**根因**：
1. **UX**：MEDIA Gallery 硬绑 idol、Camera 硬绑 closet，无选槽提示。
2. **路径**：Gallery/Camera 用 `path.startsWith(documentsDir)` 跳过复制，但 `rtfamRelativePhotoPath` 假定文件在 `user_media/photos/` → `rtfamResolveMediaFile` 返回 null → 预览空态。

**修复**：
- 新增 `_RtfamMediaTargetSheet` + `_rtfamMediaToolTap('gallery'|'camera')`：MEDIA 按钮先选 Idol / Closet（Gallery 推荐 Idol，Camera 推荐 Closet）
- `rtfam_camera_capture.dart`：去掉 documents 早退，始终 `writeAsBytes` 到 `rtfamPhotoDir()`
- `rtfam_compose_layer.dart`：Gallery 仅在 `path.startsWith(rtfamPhotoDir())` 时跳过复制
- Compose 预览 `FutureBuilder` 加 `ValueKey(photoPath)` 强制刷新

**改动文件（二轮）**：`rtfam_compose_layer.dart` · `rtfam_camera_capture.dart`

---

## 3. 照片来源 Sheet 美化（差异化）

私有组件：`_RtfamPhotoSourceSheet`、`_RtfamPhotoSourceActionRow`

- 渐变底板 + 金色拖拽条 + 阴影
- 六角头图 + gold bar 标题 + slot 说明文案
- 操作行：渐变 slab + 六角图标 + 副标题 + RECOMMENDED pill
- **Idol**：推荐 Gallery · **Closet**：推荐 Camera

对齐：`cursor-ios-batch-Fanioo-iap-compose-ui-polish-20260703.md`

---

## 4. SnackBar 红屏（两轮修复）

### 4.1 `Looking up a deactivated widget's ancestor is unsafe`

**栈**：`rtfamShowSnack` → `OverlayEntry.builder` → `Theme.of(context)`

**根因**：builder 闭包内用已 pop 页面的 `context` 取 Theme。

**修复**：
- 调用时一次性缓存 `colorScheme`、文字样式、成功/危险色
- `OverlayEntry.builder` 内**禁止** `Theme.of`

### 4.2 `No Overlay widget found`

**栈**：`Overlay.of(context, rootOverlay: true)` + `Navigator-[GlobalObjectKey].context`

**根因**：`NavigatorState.context` 是 Navigator 自身 context；Overlay 是其**子节点**非祖先，`Overlay.of(navigator.context)` 找不到。

**修复**：
```dart
// rtfamShowSnack
final rtfamOverlay = rtfamOverlayState ??
    Navigator.maybeOf(context, rootNavigator: true)?.overlay ??
    Overlay.maybeOf(context, rootOverlay: true);
if (rtfamOverlay == null) return;
```

**调用方模式**（pop 后仍要 snack）：
```dart
final rtfamNavigator = Navigator.of(context);
final rtfamOverlay = rtfamNavigator.overlay; // await 前缓存
await ...;
if (!mounted) return;
rtfamNavigator.pop();
if (rtfamOverlay != null) {
  rtfamShowSnack(
    rtfamNavigator.context,
    rtfamOverlayState: rtfamOverlay,
    ...
  );
}
```

### 已改调用点

- Compose **Save Look**
- Tone Studio **Apply Filter**
- Prep Card **Export**
- Voice Note **Save**

---

## 5. 勿踩

| 勿 | 因 |
|----|-----|
| `OverlayEntry.builder` 内 `Theme.of(outerContext)` | pop 后 rebuild 红屏 |
| `Overlay.of(NavigatorState.context)` | Navigator context 无 Overlay 祖先 |
| pop 后用 compose 页 `context` 调 snack | 已 deactivate |
| await 后 `Navigator.of(context)` 无 mounted 守卫 | lint + 潜在崩溃 |
| `startsWith(documentsDir)` 跳过媒体复制 | relative 指向 `user_media/photos/` 但文件不在该目录 → 预览/详情 null |
| MEDIA 工具栏硬绑 idol/closet 槽位 | 用户不知图片进哪张槽 |

---

## 6. 验证

```bash
cd Fanioo && dart analyze \
  lib/rtfam_fanioo/rtfam_skin/rtfam_shared_widgets.dart \
  lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_compose_layer.dart \
  lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_camera_capture.dart
```

手动：
- MEDIA Gallery/Camera → 选槽 sheet → 对应 Idol/Closet 槽即时显示
- 点槽位 → 来源 sheet（Gallery/Camera/Remove）仍正常
- Save Look · Apply Filter · Export Prep Card → 无红屏，SnackBar 正常

---

## 7. 关联

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-iap-compose-ui-polish-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-sheet-textfield-dispose-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-hukess-session-20260703.md`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
