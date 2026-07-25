# Skinoo hukess 会话 — Folder 弹窗四件套美化（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`  
**状态**：✅ 已收口（`/hukess-end`）

---

## 触发链

`/hukess-start` 美化弹窗（Create Folder 截图）→ Check in today → **Build routine** → **Log product combo** → `/hukess-end`

---

## 交付总览

| 主题 | 状态 | 入口函数 |
|------|------|----------|
| New ritual folder | ✅ | `iksShowCreateFolderSheetMe` |
| Check in today | ✅ | `iksShowCheckinSheetMe` |
| Build routine | ✅ | `iksShowRoutineBuilderSheetMe` |
| Log product combo | ✅ | `iksShowComboJournalSheetKp` |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass |
| 第二大脑 | ✅ | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Skinoo 四弹窗 |

**改动文件**

- `Skinoo/lib/ikbsy_skinoo/ikbsy_spark_flow/ikbsy_mod_spark_flow/ikbsy_modals_iks_sheets_kp.dart`
- `Skinoo/test/flows/main_tool_flow_test.dart`

---

## 统一视觉模板（ocean+slate visual lock）

| 要素 | 约定 |
|------|------|
| 入场 | **`showGeneralDialog`** bottom + **scale 0.9→1 fade** @ 320ms `easeOutCubic` |
| 全宽 | `Align(bottomCenter)` → **`SizedBox(width: MediaQuery.width)`** |
| 壳 | handle · blob 图标头 · 副标题 · `xmark` 关闭 · 描边 + 上阴影 |
| 列表 toggle | 卡片行 + 步骤/产品 **Cupertino icon** + **Switch.adaptive scale 0.82** |
| 输入 | blob `OutlineInputBorder` + `surfaceContainerHighest` + placeholder |
| 布局 | **`Flexible` + `SingleChildScrollView`** 中间区 + **footer pinned** 主按钮 |

**勿**：纯 `showModalBottomSheet` slide-only（与 designer visual lock 冲突）

---

## 各弹窗要点

### 1. New ritual folder

- 头 `tray_fill` · 副标题「Group routines by season」
- 季节 **`IkbsySeasonIksChipby`** + `iksSeasonIconMe`
- Key：`iks_create_folder_name_me` · `iks_create_folder_submit_me`

### 2. Check in today

- 头 `checkmark_seal_fill` · 副标题 = folder 名
- AM/PM：**`_IkbsyCheckinStepGroupby`**（Morning/Evening ritual）
- footer：Save Check-in + **OutlinedButton.icon** Voice
- Key：`iks_checkin_note_me` · `iks_checkin_submit_me`

### 3. Build routine

- 头 `slider_horizontal_3` · 副标题 = folder 名
- **复用 `_IkbsyCheckinStepGroupby`**（与 Check-in 同 AM/PM 步骤 icon 映射 `_iksCheckinStepIconMe`）
- Key：`iks_routine_title_me` · `iks_routine_notes_kp` · `iks_routine_save_me`

### 4. Log product combo

- 头 `cube_box_fill` · 副标题 = folder 名
- 新增 **`_IkbsyProductToggleGroupby`** + **`_iksProductTypeIconMe`**（Cleanser→drop、Toner→waveform、Serum→hex、Moisturizer→drop、SPF→sun、Mask→sparkles、Eye Care→eye）
- 产品图预览：**`ClipRRect` blob + `BoxFit.cover`**
- footer：Gallery / Camera + Save combo
- Key：`iks_combo_name_me` · `iks_combo_note_kp` · `iks_combo_gallery_me` · `iks_combo_camera_kp` · `iks_combo_save_me`

---

## 测试踩坑（本会话实测）

| 坑 | 修复 |
|----|------|
| 卡片 toggle 后 **`SwitchListTile` finder 为 0** | 改 Key / `find.byType(Switch)`；产品 toggle 非必测可省略 |
| pinned Save 在 600pt 视口外 → 弹窗未关 → `pageBack` 后 **`scrollUntilVisible` Bad state** | 提交前 **`ensureVisible(Key(...))`**；Save 后 **`expect(find.text('Build routine'), findsNothing)`** |
| 弹窗内 scroll + 首页 scroll 并存 → `iksPrimaryVerticalScrollMe()` 误选 | 弹窗用 Key 点提交，勿依赖全页 scroll |
| 同文案（Spring / Create Folder）误点背景 | 输入/提交一律 **Key**，勿 `find.text().first` |
| Combo save 后 snackbar 偶发未捕获 | `iksWaitForText('Combo saved to journal')` 替代裸 `expect` |

---

## 关联索引

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-designer-visual-lock-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-filter-glowplan-ui-20260703.md`（filter sheet 同模板先例）
- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Skinoo Create Folder / Check-in / Build routine / Log product combo

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
