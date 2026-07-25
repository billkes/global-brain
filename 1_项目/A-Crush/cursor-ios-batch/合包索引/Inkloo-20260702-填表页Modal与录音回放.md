# Inkloo 填表页 Modal 美化 + 录音回放 + Customize Layout（2026-07-02 对话续跑）

> 产出：`Inkloo-Flutter/Inkloo/`  
> 文件：`uy_modals_pj.dart` · `uy_template_fill_view_pj.dart` · `uy_voice_memo_player_pj.dart` · `uy_sheet_detail_view_pj.dart` · `uy_app_constants_pj.dart`

---

## 背景

| 问题 | 页面 / 组件 |
|------|-------------|
| Attach Photo 弹窗裸 Row + Camera/Gallery 图标，无层次 | Template Fill → `uyShowPhotoAttachPj` |
| 附加照片固定 80×80 + `BoxFit.cover`，只露一条 | Template Fill → `_UyAttachedPhotoPreviewPj` |
| Record Stroke Notes 弹窗固定 180px 灰底，像无响应 | Template Fill → `uyShowVoiceRecorderPj` |
| 录完仅「Voice note attached」Chip，**无法当场试听** | Template Fill compose 页 |
| Customize Layout 点击无选中态，面板裸 Row/IconButton | Template Fill → `_UyCustomizePanelPj` |

---

## Photo Attach Sheet（`_UyPhotoAttachSheetPj`）

| 项 | 做法 |
|----|------|
| **模板** | 对齐 §Inkloo dusty-rose Bottom Sheet（Shelf Filter / Stroke Log） |
| **壳** | `isScrollControlled` · `backgroundColor: surface` · r=28 · `SafeArea` · `SingleChildScrollView` |
| **顶栏** | handle · image 40×40 槽 · `Attach Practice Photo` + 副标题 · xmark |
| **来源** | 双卡 `_uySourceCardPj`：`surfaceContainerHighest` + outline · icon 槽 · Camera / Gallery + hint |
| **预览** | 选图后 4:3 `AspectRatio` + `BoxFit.cover` · Confirm pill · Retake |
| **测试** | `practice_photo_attach_flow_test.dart` — 保留 `Camera` / `Gallery` 文案 |

---

## 附加照片比例展示（compose 页）

| 项 | 做法 |
|----|------|
| **勿用** | `width: 80, height: 80, fit: BoxFit.cover`（竖图裁成横条） |
| **应用** | 全宽 `Image.file(..., fit: BoxFit.contain)` + `ColoredBox(surfaceVariant)` 防 pillarbox 黑边 |
| **分区** | `Attached photo` 标题 + 说明 · 圆角 outline 容器 |
| **文件** | `_UyAttachedPhotoPreviewPj` in `uy_template_fill_view_pj.dart` |
| **沉淀** | `Flutter-ui-layout-pitfalls.md` §Inkloo 填表页附加照片比例展示 |

---

## Voice Recorder Sheet（`_UyVoiceRecorderPj`）

| 项 | 做法 |
|----|------|
| **壳** | 同 Photo Attach sheet 范式 |
| **顶栏** | microphone 槽 · `Record Stroke Notes` + rhythm/pressure 副标题 · xmark（录中 stop 后 pop） |
| **计时** | 渐变计数卡 · primary 48px 计时 · `AnimatedSwitcher` · 录中红点 + Recording |
| **CTA** | pill `Start Recording` / 录中 **`error` 色 `Stop & Save`** |
| **录音** | mono AAC 44100 · 直写 `uyAudioPathPj` · `hasPermission` + `isRecording` · 停录 **`length >= uyMinVoiceBytesPj (512)`** 否则 Alert + 删文件 |
| **测试** | `voice_memo_recorder_panel_test.dart` — 保留 `Start Recording` / `00:00` |

---

## 录音回放（#08 录音回放 checklist）

| 项 | 做法 |
|----|------|
| **根因** | compose 页只写 path + Chip，无 `AudioPlayer` UI（#08 Step 4 compose 缺播放 UI） |
| **组件** | **`UyVoiceMemoPlayerPj`**（`uyipj_helper/uy_voice_memo_player_pj.dart`） |
| **播放** | `audioplayers` · `DeviceFileSource(..., mimeType: 'audio/mp4')` · iOS `AudioContext playback` |
| **校验** | 文件 `< 512B` → `Could not play recording` + 删除钮；勿假成功 Chip |
| **删除** | `AlertDialog` Cancel / Delete → stop player → 删文件 → `onDelete` |
| **落点** | Template Fill 录完即挂载；Sheet Detail 共用同一 player（删详情页内联 `AudioPlayer`） |
| **常量** | `UyAppConstantsPj.uyMinVoiceBytesPj = 512` |
| **真机** | 模拟器常 28B 空壳 m4a → **勿在模拟器判录音失败**（见 #08 验证环境） |
| **沉淀** | `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md` §典型案例 Inkloo |

---

## Customize Layout 选中态 + 面板美化

| 项 | 做法 |
|----|------|
| **勿用** | 裸 `ActionChip` toggle（展开/收起无视觉反馈） |
| **应用** | **`_UyActionToggleChipPj`**：对齐 filter tag — 选中 primary+白字+✓+shadow；未选浅底深边 |
| **Key** | `uy_customize_layout_toggle_pj` |
| **面板** | **`_UyCustomizePanelPj`** 包 Ink 卡 · sliders 标题行 · Divider |
| **计数** | Grid density / Slot count：**渐变计数卡 + 44px 圆形 ±**（复用 Stroke Log 范式） |
| **字段** | Header / Footer 走 **`_uyFieldDecorationPj`** + hint |
| **文案** | 保留 test 依赖：`Grid density` · `Header label` · `Footer note` · `Slot count` · bounds 提示 |
| **测试** | `template_customize_panel_test.dart` |

---

## 验收

```bash
cd Inkloo && flutter test \
  test/pages/practice_photo_attach_flow_test.dart \
  test/pages/voice_memo_recorder_panel_test.dart \
  test/pages/template_customize_panel_test.dart \
  test/pages/template_fill_workspace_test.dart \
  test/pages/practice_sheet_detail_test.dart
```

**手工（真机）**：Template Fill → 录 3–5 秒 → 停录 → **当场** Voice Note 卡点播放 → 保存 → Detail 再播。

---

## 关联

| 主题 | 路径 |
|------|------|
| Bottom Sheet 母版 | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Inkloo dusty-rose Bottom Sheet |
| Photo / Voice sheet | 同上 §Inkloo Photo Attach · §Inkloo Voice Recorder |
| 照片比例 | 同上 §Inkloo 填表页附加照片比例展示 |
| Customize 面板 | 同上 §Inkloo Customize Layout |
| 录音回放 checklist | `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md` |
| 填表字格（前序） | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-DrillPicker与填表页精修.md` |
| A 面索引 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md` |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
