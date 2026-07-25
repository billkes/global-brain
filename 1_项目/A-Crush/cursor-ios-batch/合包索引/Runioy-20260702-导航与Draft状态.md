# Runioy 导航栈 + Drill Draft 状态（2026-07-02 对话批次）

> 包：`A-Crush/cursor-ios-batch/output/Runioy-Flutter/Runioy/`  
> 索引：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260701-A面索引.md`

---

## 1. Save 后落到 Splash 卡死

| 项 | 说明 |
|----|------|
| **现象** | Confirm Save 成功后到启动页（Runioy + 跑步 icon），无法操作；终端 **R** 热重启才恢复 |
| **根因** | `fapon_quell_save_confirm_layer.dart` 使用 **`popUntil((r) => r.isFirst)`**；栈底 `initialRoute` 为 `/splash`；Splash 的 2s 自动跳转只在 **首次 initState** 执行，pop 回去不再导航 |
| **修复** | **`pushNamedAndRemoveUntil(FaponCrestRouteMap.faponHome, (_) => false)`** 清栈回 Tab Shell |
| **文件** | `fapon_quell_save_confirm_layer.dart` |

---

## 2. Forge Lane 手势 / 系统返回 → Splash 卡死

| 项 | 说明 |
|----|------|
| **现象** | Tab1 Forge Lane 侧滑返回或 Android 返回 → 同上 Splash 冻结 |
| **根因** | Splash → Home 用 **`pushReplacementNamed`**，Splash 仍可能在栈底；Home 可 pop 到 Splash |
| **修复** | ① Splash / Welcome → **`pushNamedAndRemoveUntil(..., (_) => false)`**<br>② `/home` 路由包 **`PopScope(canPop: false)`**<br>③ Splash **`activate`**：若曾已路由离开又被 pop 回来 → postFrame 再调 `_faponRouteNext` |
| **文件** | `fapon_quell_splash_layer.dart` · `fapon_merk_welcome_layer.dart` · `fapon_crest_route_map.dart` |

**禁止模式**：Boot 后子流程结束用 `popUntil(isFirst)` 或依赖 `isFirst` 作「回主页」语义。

**推荐模式**：

```dart
Navigator.of(context).pushNamedAndRemoveUntil(
  FaponCrestRouteMap.faponHome,
  (Route<dynamic> route) => false,
);
```

---

## 3. Drill Draft 滑块/tag 子页返回被重置

| 项 | 说明 |
|----|------|
| **现象** | 调好 Duration / Intensity / tag 后进 Session log / Form photo / Voice 保存，返回 builder 恢复默认；附件在 builder 页不可见 |
| **根因** | `FaponMerkDrillRecord.props` 仅 **`[faponDrillId, faponSavedAt]`** → Cubit **`emit` 被 Equatable 吞掉**；本地 `setState` 有新值，Bloc `faponWorkingDraft` 仍为 `faponNewDraft` 默认；Session log 返回 **`_faponSyncFromBloc`** 用旧 draft 覆盖 |
| **修复** | ① **`props` 纳入全部可变字段**<br>② 子页 push 前 **`_faponFlushDraftToBloc()`**<br>③ 返回 **`_faponSyncFromBloc()`**（三入口统一 `_faponOpenSubRoute`）<br>④ builder 增加 **Draft attachments** 摘要区（log 预览 / 照片缩略图 / 语音时长）<br>⑤ 完整展示仍在 **Save 后 → Drill Album → Saved Drill Detail** |
| **文件** | `fapon_merk_drill_record.dart` · `fapon_merk_draft_builder_layer.dart` |
| **沉淀** | `2_领域/iOS-Flutter-开发/Flutter-dart-model-pitfalls.md` §Equatable props 过窄 |
| **测试** | `test/a_side/drill_working_draft_test.dart` |

---

## 4. UI 小修（同批对话）

| 项 | 文件 | 要点 |
|----|------|------|
| Drill Album filter chip 美化 | `fapon_velm_filter_chip.dart` · album + filter sheet | 渐变选中态 / 描边未选 / 280ms 动画 |
| 空态 stat pill 对比度 | `fapon_quell_stat_empty.dart` | label 混色 + primary 描边；Forge Lane / Album 空态共用 |

---

## 验收

| 场景 | 期望 |
|------|------|
| Confirm Save | 回 Forge Lane Tab Shell，非 Splash |
| Forge Lane 侧滑返回 | 无反应（根页拦截） |
| Draft 调 slider → Session log 保存返回 | slider/tag 保留；attachments 区有笔记摘要 |
| Save 后进 Album Detail | session / photo / voice 分区可见 |

```bash
flutter test test/a_side/drill_working_draft_test.dart test/pages/drill_draft_builder_test.dart test/pages/splash_screen_test.dart
```

---

## 关联

| 文档 | 路径 |
|------|------|
| 黑屏 + 导航卡死 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-黑屏修复.md` §导航 |
| Equatable 模型 | `2_领域/iOS-Flutter-开发/Flutter-dart-model-pitfalls.md` |
| UI 精修 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-UI精修.md` |
| 布局踩坑 · 导航栈 | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Runioy initialRoute 栈 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
