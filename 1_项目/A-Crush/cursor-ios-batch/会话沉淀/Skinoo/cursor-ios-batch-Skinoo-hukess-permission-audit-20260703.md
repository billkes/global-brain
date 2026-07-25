# Skinoo hukess 会话 — 权限运行时审计（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 触发链

`/hukess-start 检查权限` → 用户提供 Glowplan **Voice reflection** 截图（直接弹「No microphone permission」，无系统授权框）→ 按 A 面 check #02 审计 → 修复 → `/hukess-end`

---

## 交付总览

| 主题 | 状态 | 文件 |
|------|------|------|
| Podfile `PERMISSION_*` 宏 | ✅ | `ios/Podfile` |
| 麦克风双检（permission_handler + hasPermission） | ✅ | `ikbsy_modals_iks_sheets_kp.dart` |
| 导出相册写权限（photosAddOnly → photos） | ✅ | `ikbsy_export_iks_preview_me.dart` |
| 相册选图 isLimited | ✅ 原本正确 | `ikbsy_modals_iks_sheets_kp.dart` |
| Info.plist 声明 | ✅ 无需改 | `ios/Runner/Info.plist` |

---

## 1. 现象与根因

**现象**：Voice reflection 点红色麦克风 → 立刻弹自定义 Alert「No microphone permission」，**不出现 iOS 系统麦克风授权弹窗**。

**根因**：`ios/Podfile` 的 `post_install` 未在 `GCC_PREPROCESSOR_DEFINITIONS` 中启用 `PERMISSION_*=1`。`permission_handler` 在 iOS 上因此无法真正调起系统授权，`request()` 直接返回 denied（A 面 check #02 典型坑，与 Bakioo 同型）。

---

## 2. 审计矩阵

| 权限 | Info.plist | 触发场景 | Dart 请求 | 修复前 |
|------|------------|----------|-----------|--------|
| 麦克风 | NSMicrophoneUsageDescription | Voice reflection 录音 | `Permission.microphone` + `AudioRecorder.hasPermission()` | ❌ Podfile 无宏 |
| 相机 | NSCameraUsageDescription | Combo journal 拍标签 | `Permission.camera` | ❌ Podfile 无宏 |
| 相册读 | NSPhotoLibraryUsageDescription | Combo journal 选图 | `Permission.photos` + `isLimited` | ✅ |
| 相册写 | NSPhotoLibraryAddUsageDescription | 导出 summary / combo card | `photosAddOnly` → fallback `photos`（仅 `isGranted`） | ⚠️ 仅用 `photos` 且接受 `isLimited` |

---

## 3. 代码改动

### Podfile

`post_install` 内 `flutter_additional_ios_build_settings` 之后追加：

```ruby
'PERMISSION_CAMERA=1',
'PERMISSION_MICROPHONE=1',
'PERMISSION_PHOTOS=1',
'PERMISSION_PHOTOS_ADD_ONLY=1',
```

已执行 `cd ios && pod install`。

### Dart

| 符号 | 说明 |
|------|------|
| `iksEnsurePhotosSavePermissionKp` | 导出前：先 `photosAddOnly.request()`，失败再 `photos.request()`，仅 `isGranted` 通过 |
| `_iksToggleRecordMe` | `Permission.microphone.request()` 后加 `!await _iksRecorderMe.hasPermission()` 双检（check #08 建议） |

---

## 4. 验收

| 检查项 | 结果 |
|--------|------|
| `audit_permission_runtime.py` | exit 0 |
| `flutter test`（7 tests） | pass |
| 真机四条系统弹窗 | ⏳ 待用户删 App 重装 / 重置隐私后验 |

**真机验收步骤**：删 App 重装（或设置 → 隐私 → 重置 Skinoo）→ **Hot Restart 或重装**（改 Podfile 后勿只 hot reload）→ 依次验：相机 / 相册选图 / 麦克风 / 导出存相册。

---

## 5. 关键文件

| 区域 | 文件 |
|------|------|
| iOS 宏 | `ios/Podfile` |
| 麦克风 / 选图 | `ikbsy_modals_iks_sheets_kp.dart` |
| 导出存相册 | `ikbsy_export_iks_preview_me.dart` |
| 权限弹窗 | `ikbsy_dialog_iks_gate_me.dart`（未改） |
| 测试 mock | `test/helpers/ikbsy_test_harness.dart`（未改，已 mock granted + hasPermission） |

---

## 6. 复用要点（跨项目）

1. **permission_handler 不弹窗直接失败** → 先查 Podfile 是否有 `PERMISSION_*=1`，对照 Info.plist 四条 key。
2. **相册写** → 先 `photosAddOnly`，再 fallback `photos`；保存场景**不接受** `isLimited`。
3. **相册读（选图）** → `!isGranted && !isLimited` 才拒绝。
4. **麦克风** → `permission_handler` + `AudioRecorder.hasPermission()` 双检；**模拟器不可靠**（check #08），结论以真机为准。

---

## 7. 子文档 / 关联

| 文件 | 主题 |
|------|------|
| `2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL.md` | Podfile 宏 + Dart 模式 |
| `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md` | hasPermission · 模拟器限制 |
| `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Bakioo/cursor-ios-batch-Bakioo-permission-audit-20260703.md` | 同型修复参考 |
| `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-filter-glowplan-ui-20260703.md` | 前轮 Skinoo UI hukess |

---

## 8. 未做 / 已知

- **未 commit**（用户未要求）
- 真机四条权限弹窗 **未在本会话实测**（依赖用户重装后验证）
- 录音 playback / 空壳 m4a / RecordConfig 通道数等 **未在本轮 scope**（属 check #08，非权限问题）
- iOS 模拟器默认无麦克风；截图环境若为模拟器，修复后仍可能因模拟器限制无法录音

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
