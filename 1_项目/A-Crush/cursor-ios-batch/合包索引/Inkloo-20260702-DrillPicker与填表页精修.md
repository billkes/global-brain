# Inkloo Drill Picker 弹窗 + Template Fill 填表页精修（2026-07-02 对话批次）

> 产出：`Inkloo-Flutter/Inkloo/lib/uyipj_inkloo/uyipj_flux_path/`  
> 文件：`uy_modals_pj.dart` · `uy_template_fill_view_pj.dart`

---

## 背景

| 问题 | 页面 |
|------|------|
| Browse Drills 弹窗内容空荡、ListTile 无层次 | Script Tab → Drill Picker bottom sheet |
| Archive Review 等填表页字格无 hint、格子过高、区块间距过大 | Template Fill Workspace |

---

## Browse Drills 弹窗（`_UyDrillPickerBodyPj`）

| 项 | 做法 |
|----|------|
| **模板** | 对齐已精修 **Shelf Filter / Stroke Log**：handle + icon 标题行 + 副标题 + 关闭 |
| **壳** | `backgroundColor: surface` · `SafeArea(top: false)` · `useRootNavigator: true` |
| **字母状态条** | 圆形 primary 字母徽章 + 「N drills on shelf X」/ 空字母「Letter X · empty shelf」 |
| **列表** | **`_UyDrillPickerCardPj`** 卡片：icon 槽 + 标题 + style/stage/grid meta chip + footer 一行 + premium **30 coins** pill + chevron |
| **索引栏** | 圆角容器 + outline；有 drill 的字母 **primaryContainer 浅底**；选中 **primary pill + shadow** |
| **空态** | 圆形容器 + bookOpen；正文 **「No drills on this shelf letter yet」** 仅中心区一处（header 用不同文案，避免 test `findsOneWidget` 失败） |
| **图标** | 按书体映射 penNib / tableCells / signature / scroll / stamp；复用 **`UyTwoColorIconPj`** |

**测试**：`alphabet_index_drill_picker_sheet_test.dart` — smoke 尺寸 · 断言 `Horizontal Sweep Drills` · 空字母 Z 断言单条 empty copy。

---

## Template Fill 填表页（`UyTemplateFillViewPj`）

| 项 | 做法 |
|----|------|
| **字格过高** | `GridView` 加 **`mainAxisExtent: 52`**（勿仅用默认 `childAspectRatio: 1` → 2 列时单格 ~170px 高） |
| **无 hint** | 每格 **`hintText: 'Char ${i+1}'`**；Reflection **`What did you notice in today's strokes?`**；Stroke **`e.g. 120`** |
| **区块标题** | **Character Grid** + 说明「Enter one practice character per cell」 |
| **间距** | 字格区 padding **12/8**；Reflection + Stroke 同组 **8px**；Reflection **minLines: 2**（原 3） |
| **样式** | 抽 **`_uyFieldDecorationPj`**：filled · 圆角 12 · outline/focus 统一 |

**测试**：`template_fill_workspace_test.dart` · `template_customize_panel_test.dart` pass。

---

## 填表页 Modal + 录音 + Customize（2026-07-02 对话续跑）

| 项 | 文件 | 要点 |
|----|------|------|
| Photo Attach | `uy_modals_pj.dart` | Bottom sheet 双卡来源 + 预览 |
| 照片比例 | `uy_template_fill_view_pj.dart` | contain 全宽预览 |
| Voice Recorder | `uy_modals_pj.dart` | 渐变计时 + mono AAC + 512B 校验 |
| 当场回放 | `uy_voice_memo_player_pj.dart` | compose + detail 共用 player |
| Customize | `uy_template_fill_view_pj.dart` | toggle 选中态 + Ink 卡面板 |

**详见**：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md`

---

## 关联全局大脑

| 主题 | 路径 |
|------|------|
| Bottom sheet 范式 | `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Inkloo Browse Drills · §Inkloo Template Fill · **§Photo Attach · §Voice Recorder · §Customize Layout** |
| 录音回放 | `2_领域/App-Store-审核风控/a面研发checklist/08-Flutter录音回放/SKILL.md` |
| Modal + 录音续跑 | **`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-填表页Modal与录音回放.md`** |
| Widget test | `2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md` §Modal 空态 duplicate text |
| 本包索引 | `1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-A面索引.md` |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
