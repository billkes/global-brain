# Fanioo QA 与弹窗精修会话（2026-07-03 · hukess-end）

**Repo：** `cursor-ios-batch/output/Fanioo-Flutter/Fanioo`  
**范围：** Lane Tone / 倒计时对比度 / 内购加载 / 长按发现性 / 三类 Bottom Sheet 美化 / 布局溢出与 Snack 崩溃

---

## 1. Lane Tone Pack「无效果」

| 现象 | 根因 |
|------|------|
| 预览区 `ERROR BUILD / Concert Stage` | `demo_mock/generate_media.py` 占位图，非崩溃 |
| Apply 后无滤镜 | `_rtfamApply` 只 `copy` 文件，未烘焙 `ColorFilter.matrix` |

**修复：**
- `RtfamAppPresenter.rtfamBakeToneFilter()` — Canvas + `ColorFilter.matrix` 输出 PNG
- `_rtfamApply` 烘焙后写回 `rtfamIdolPhotoPath` + `rtfamAppliedPreset`
- Compose 接收 `RtfamToneApplyResult`（preset + 新路径）
- Tone Studio 打开时读取已有 preset

**文件：** `rtfam_app_presenter.dart`、`rtfam_lane_tone_studio.dart`、`rtfam_look_record.dart`、`rtfam_compose_layer.dart`

---

## 2. Compose 倒计时对比度

- 卡片背景：`primaryContainer` 实色（非半透明）
- 文案：`onPrimaryContainer`；编辑图标同色 20px
- `RtfamHexFrame` 新增 `rtfamIconColor`；深底倒计时卡传 `onPrimaryContainer`
- 同步：`rtfam_runway_home.dart`、`rtfam_countdown_runner.dart`

**文件：** `rtfam_hex_frame.dart`、`rtfam_compose_layer.dart`

---

## 3. Coin Store 内购页

| 问题 | 修复 |
|------|------|
| 一直 skeleton | 模拟器 `queryProductDetails` 可能挂起；加 12s `TimeoutException` |
| `!productsLoaded` 永久 loading | `rtfamProductsLoading` 仅 `rtfamQuerying`；init 失败也 mark loaded |
| build 期 setState | `initLazy` 改 `addPostFrameCallback`；query 用 `_rtfamScheduleNotify` |
| 充值无遮罩 | `_rtfamBuyPack` 本地 `setState`；购买用即时 `notify`；渐变 Processing 卡片 |

**文件：** `rtfam_iap_presenter.dart`、`rtfam_coin_store_layer.dart`

---

## 4. 长按 / 语音入口发现性

- `rtfamLongPressHint()` — Runway 草稿区、Vaultline 列表顶
- Runway 缩略图 / Vault 行 / Look Detail AppBar：`···` → `rtfamShowLookContextMenu`
- 录音实现仍在 `rtfamShowVoiceRecorderSheet`（`record` 包，M4A → `user_media/audio/`）

**文件：** `rtfam_shared_widgets.dart`、`rtfam_runway_home.dart`、`rtfam_vaultline_home.dart`、`rtfam_look_detail_layer.dart`

---

## 5. Bottom Sheet 美化（差异化）

| Sheet | 风格 |
|-------|------|
| Filter Vault | 蓝渐变头 + filter hex + 分区表单 + 渐变 Apply |
| Look Actions | 车道色左条 + 操作卡片（图标圆 + 副标题）+ Delete 红区 |
| Voice Note | 深色渐变头 + 状态 pill + 计时面板 + 六边形录音钮 800ms 脉冲 + 渐变 Save |

**文件：** `rtfam_modals_sheets.dart`（`_RtfamVaultFilterSheet`、`_RtfamLookContextSheet`、`_RtfamVoiceRecorderSheet`）

---

## 6. Look Actions 溢出 101px + Snack 崩溃

**溢出：** `_RtfamLookContextSheet` 的 `Column` 包进 `SingleChildScrollView`；`isScrollControlled: true`

**Snack / Overlay：**
- 现象：`Looking up a deactivated widget's ancestor` / `No Overlay widget found`
- 根因：先 `Navigator.pop` 再用已失效 context 调 `rtfamShowSnack`
- 修复：Compose `_rtfamSave`、Voice `_rtfamSave` — **先 snack 再 pop**
- `rtfamShowSnack`：入口 `context.mounted` 校验；主题色在 insert 前捕获；`Navigator.maybeOf(rootNavigator)?.overlay` fallback

**文件：** `rtfam_modals_sheets.dart`、`rtfam_compose_layer.dart`、`rtfam_shared_widgets.dart`

---

## 通用勿踩（本包追加）

1. **IAP init/query**：禁止在 `didChangeDependencies` 同步 `notify`；Coin Store 用 post-frame + 本地 `setState`
2. **IAP 购买遮罩**：独立路由页不能仅靠 AppRoot `notify`，须 `_rtfamBuyPack` 触发本地 rebuild
3. **深底 Hex 图标**：必须传 `rtfamIconColor: onPrimaryContainer`，默认 `onSurface` 不可见
4. **滤镜 Apply**：预览 `ColorFilter` ≠ 持久化；须 `rtfamBakeToneFilter` 写盘
5. **Sheet 内容多**：必须 `SingleChildScrollView` + `isScrollControlled`，勿裸 `Column(mainAxisSize: min)`
6. **pop 后 snack**：禁止 pop 后用 `navigator.context`；先 snack 再 pop，或 post-frame + 预捕获 overlay

---

## 验证

```bash
cd Fanioo && flutter analyze lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_modals_sheets.dart
cd Fanioo && flutter analyze lib/rtfam_fanioo/rtfam_dock_vault/rtfam_mod_dock_vault/rtfam_iap_presenter.dart
```

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
