# Skinoo hukess 会话 — Routine Folder Detail UI 精修（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 触发链

`/hukess-start` 用户截图 Routine Folder Detail（空 routine）→ 对齐 Glowplan / 视觉蓝图 §Routine Folder Detail → `/hukess-end`

---

## 交付总览

| 主题 | 状态 | 文件 |
|------|------|------|
| Header blob 卡（季节 icon + 双 stat tile） | ✅ | `ikbsy_folder_iks_detail_kp.dart` |
| Actions 改 `IkbsyQuickIksActionRowby` 列表 | ✅ | 同上 |
| 空态 minHeight 垂直呼吸 | ✅ | 同上 |
| 有 routine 时 AM/PM band 展示 | ✅ | 同上 |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` 通过 |

---

## 1. 现象与根因

| 现象 | 根因 |
|------|------|
| Header 右侧大块浅蓝占位 | `IkbsyBlobIksCardby` 偏移 shadow 外露 + 内容仅左对齐 Chip/两行字，卡片视觉失衡 |
| 四个 `OutlinedButton` Wrap 宽度不齐 | 未对齐 Glowplan Quick actions 的 blob 列表行 |
| 空态偏上、按钮与上方 action 重复感强 | ScrollView 内空态无 minHeight；Wrap 按钮与底部 CTA 功能重复但样式分裂 |

---

## 2. 修复要点

### Header

- `Padding(top:6, right:6)` 预留 blob 阴影裁切区（对齐 GemStore 网格踩坑）
- **Row**：52×52 季节 icon 槽 + season pill + **双 stat tile**（flame streak / cube combos）
- 去掉默认 M3 `Chip`

### Actions

- `IkbsySectionIksHeaderby('Actions', subtitle: …)`
- `IkbsyBlobIksCardby(padding:0)` + 四条 **`IkbsyQuickIksActionRowby`**（与 Glowplan 同组件）

### 空态

- `ConstrainedBox(minHeight: screen×0.32 clamp 220–320)` 包 `IkbsyEmptyIksZenby`，ScrollView 内垂直居中呼吸
- **勿** `iksReserveTrailingKp` 假居中

### 有 routine

- `IkbsySectionIksHeaderby('Saved routine')`
- AM/PM **`_iksRoutineBandMe`**：`surfaceContainerHighest` blob 带 sun/moon icon + steps 文案

---

## 3. 测试注意

- 空态页存在两处 **Build Routine**（Quick action 行 + 空态 CTA）；`ikbsyTapText(..., iksLast: true)` 默认点 CTA，仍开 Routine Builder Sheet ✅

---

## 4. 关联

| 文件 | 主题 |
|------|------|
| `cursor-ios-batch-Skinoo-hukess-filter-glowplan-ui-20260703.md` | Quick action / 空态居中先例 |
| `Flutter-ui-layout-pitfalls.md` | §Skinoo Glowplan · blob shadow padding |
| `视觉蓝图.md` §Routine Folder Detail | 布局验收源 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
