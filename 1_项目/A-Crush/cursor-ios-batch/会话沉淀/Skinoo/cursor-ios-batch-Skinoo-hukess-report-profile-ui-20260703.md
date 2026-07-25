# Skinoo hukess 会话 — Report 页 + Dermal 四入口 UI 精修（2026-07-03）

## 触发链

`/hukess-start` 美化 Report a Problem 页并优化逻辑 → `/hukess-end` 前补 **Dermal Profile 四入口** 美化。

## 交付总览

| 主题 | 状态 | 文件 |
|------|------|------|
| Report 页视觉 | ✅ | `ikbsy_report_iks_form_me.dart` |
| Report 页逻辑 | ✅ | 同上 |
| Dermal 四入口 | ✅ | `ikbsy_dermal_iks_profile_me.dart` |
| GemStore / Shell FAB | ⏭️ 未改 | 已符合视觉蓝图 |

## 1. Report a Problem 页

**路由**：Profile → `iksPageRoute(IkbsyReportIksFormby)`（已有 `IkbsyGlobalIksBgby`）。

### 视觉（对齐 `视觉蓝图.md` §Abuse Report Handler + designer visual lock）

- 说明 **blob 卡**：`CupertinoIcons.exclamationmark_bubble_fill` + 标题/副标
- **分类 chip**：Bug / Purchase issue / Content concern / Other；Cupertino 图标 + 选中硬阴影
- **描述区**：`IkbsyBlobIksCardby` 包裹多行输入 + 字数 `n / 500`
- **Send Report**：blob 圆角 + `iksHardShadow`；有内容主色激活、无内容灰态
- **成功页**：居中 blob 卡 + `checkmark_seal_fill` + 感谢文案 + OK pop
- **AppBar**：`CupertinoIcons.back` + 透明底

### 逻辑（范式 C · 见 `Flutter-ui-layout-pitfalls.md` §Report concern 假请求 UX）

- `_iksDescMe.addListener` → Send 按钮随输入实时启用（修复原先不 rebuild）
- 提交前 `unfocus()`；发送中禁用分类/输入/返回
- `Future.delayed(1.2s)` → `iksAppendReportKp` 本地 log → 全页成功态；**无 mailto**

### 验收

```bash
cd Skinoo && dart analyze lib/ikbsy_skinoo/ikbsy_spark_flow/ikbsy_mod_spark_flow/ikbsy_report_iks_form_me.dart
```

Profile → Report a Problem → 选分类 → 填描述 → Send → 成功页 → OK。

## 2. Dermal Profile 四入口

**文件**：`ikbsy_dermal_iks_profile_me.dart`

### 结构

- blob 卡内 **分区**：`STORE & SUPPORT`（GemStore、Report）+ `LEGAL`（Terms、Privacy）
- **分隔线** `indent: 72` 对齐图标列

### 每行 `_iksMenuRowMe`

- 左 **4px 强调条**：GemStore `primary`、Report `secondary`、Legal `outline`
- **44×44** 图标槽：`primaryContainer` + 圆角 12 + 细边框
- 标题 `bodyLarge` w600 + 副标题 `labelSmall` outline
- 右 chevron + `InkWell` 水波纹

### 图标

| 入口 | 图标 |
|------|------|
| GemStore | `CupertinoIcons.cart_fill` |
| Report | `exclamationmark_bubble_fill` |
| Terms | `doc_text_fill` |
| Privacy | `lock_shield_fill`（与 Terms 区分） |

### 验收

```bash
dart analyze lib/ikbsy_skinoo/ikbsy_spark_flow/ikbsy_mod_spark_flow/ikbsy_dermal_iks_profile_me.dart
```

## 复用经验

1. **Report Send 按钮**：`_iksDescMe.text` 参与 `onPressed` 判断时须 **controller listener + setState**，否则输入后按钮仍 disabled。
2. **Profile 菜单行**：Fanioo 左 accent + icon 槽 + 副标模式可映射 Skinoo ocean lock（4px 条 + blob 卡内 section label）。
3. **push 子页**：Report 已走 `iksPageRoute`；勿裸 `Scaffold(transparent)` push。

## 关联

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-designer-visual-lock-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-report-concern-20260703.md`
- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §Report concern 假请求 UX

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
