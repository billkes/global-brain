# Wardio Compose Look Mirror 双源选图（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Wardio-Flutter/Wardio`

---

## 现象

Compose Look 页 **Add Mirror Photo** 硬绑相机（`Permission.camera` → `WrduiMirroruiCaptureOverlay`），无法从相册选 mirror 图。

## 修复

- 点 **Add Mirror Photo** → `showModalBottomSheet<ImageSource>`：
  - **Take Photo** → 相机权限 → Mirror try-on 拍摄页
  - **Choose from Library** → 相册权限（`isGranted || isLimited`）→ `ImagePicker.gallery` → 复制到 `user_media/photos/`
- 成功后 SnackBar：`Mirror photo saved`
- 测试模式：`_wrduiPickuiMirrorImage` 早退 `wrduiSyncuiTestMirrorPath()`，不再 push 相机页

## 改动文件

- `lib/.../wrdui_composeui_look_layer.dart` — `_wrduiAttachuiMirror` + `_wrduiPickuiMirrorImage`
- `test/flows/main_tool_flow_test.dart` — sheet 选 Take Photo；去掉 testMode 下 `Icons.circle` 快门 tap

## hukess-start 审计（同轮）

| 项 | 结论 |
|----|------|
| IAP 购买逻辑 | ✅ lazy init · stream listen · 取消不误 Toast · 点击前 SKU 校验 |
| 购买 loading | ✅ `wrduiLoaderuiVisible` + Flow Panel 遮罩 + 金币圆槽 spinner |
| 查询 loading | ✅ 余额卡 refresh → 20px `CircularProgressIndicator` |
| 权限 | ✅ Podfile 四宏齐全；Gallery / Mirror 相册均判 limited |

## 验证

```bash
cd Wardio && flutter test test/flows/main_tool_flow_test.dart
```

真机：Add Mirror Photo → Choose from Library 可选图；权限不弹窗需全量 rebuild。

## 关联

- 范式：`2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Detail 页 Reference / Mirror 双源选图
- 同型：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Bakioo/cursor-ios-batch-Bakioo-session-photo-picker-20260703.md`
- 权限前置：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-permission-runtime-20260703.md`

**触发链**：用户截图 Compose Look + `/hukess-start`（购买/loading/权限）→ Mirror 双源选图 → 测绿 → `/hukess-end`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Wardio]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
