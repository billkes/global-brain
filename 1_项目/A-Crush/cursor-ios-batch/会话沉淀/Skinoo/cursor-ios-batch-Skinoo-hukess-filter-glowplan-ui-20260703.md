# Skinoo hukess 会话 — FollowShelf 筛选弹窗 + Glowplan 空态/Quick actions（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 触发链

`/hukess-start` 美化 FollowShelf 两个筛选弹窗 → 用户反馈 Glowplan **Quick actions 对比度不足** + **Create Folder 未居中** → `/hukess-end`

---

## 交付总览

| 主题 | 状态 | 文件 |
|------|------|------|
| Filter by concern / product type 弹窗美化 | ✅ | `ikbsy_modals_iks_sheets_kp.dart` · `ikbsy_shared_iks_widgets_me.dart` |
| Quick actions 禁用态对比度 | ✅ | `ikbsy_shared_iks_widgets_me.dart` `IkbsyQuickIksActionRowby` |
| 空态 Create Folder 居中 | ✅ | `ikbsy_glowplan_iks_home_kp.dart` |
| GemStore / Shell FAB / Welcome SafeArea | ⏭️ 本轮未改 | 前轮 hukess 已交付 |

---

## 1. FollowShelf 筛选弹窗（Concern + Product Type）

**入口**：FollowShelf AppBar → `line_horizontal_3_decrease` / `tag_fill`

**对齐**：`视觉蓝图.md` §Concern Filter Sheet / §Product Type Filter Sheet · `cursor-ios-batch-Skinoo-designer-visual-lock-20260703.md` scale-in 动效

### 视觉

- 新增 **`IkbsyFilterIksChipby`**：blob 圆角（`iksBlobRadius`）、选中 primary 底 + ✓ + hard shadow；未选中 `surfaceContainerHighest` + outline 边
- Sheet：**拖拽 handle** → 左 icon blob 槽 + 标题 + 选中计数/引导副标 + 右上关闭
- 容器：圆角顶 + 细描边 + 上阴影；**maxHeight 48%** 屏高，`SingleChildScrollView` 防溢出
- 动效：`showGeneralDialog` + **scale 0.9→1 + fade** @ 320ms `easeOutCubic`（非纯 slide）

### 逻辑

- 多选 chip → **Apply** 写 Bloc / **Clear** 清空并关闭
- 仍走 `iksSetConcernFilterKp` / `iksSetProductTypeFilterMe`

### 关键代码

| 符号 | 说明 |
|------|------|
| `_iksFilterSheetKp` | 共用 sheet 壳；第三参 `IconData` 区分 concern vs product |
| `iksShowConcernFilterSheetMe` | `CupertinoIcons.line_horizontal_3_decrease` |
| `iksShowProductTypeFilterSheetKp` | `CupertinoIcons.tag_fill` |

### 验收

FollowShelf → 点两个筛选图标 → handle/标题/chip 选中态/Apply·Clear/关闭/scale-in。

---

## 2. Glowplan Quick actions 对比度

**现象**：空态下 Check In / Export 两行文字、chevron 过浅（`onSurface @ 0.38`），图标仍 full primary，视觉不一致。

**修复**（`IkbsyQuickIksActionRowby`）：

| 态 | 文字 | 图标槽 | chevron |
|----|------|--------|---------|
| 启用 | `onSurface` w600 | `primaryContainer` + primary icon | `secondary` |
| 禁用 | **`outline`**（非 38% 透明） | `surfaceContainerHighest` + outline icon | `outline` |

**逻辑未改**：无 folder → Check In disabled；无 check-in → Export disabled。

---

## 3. 空态 Create Folder 居中

**现象**：Welcome 文案居中，**Create Folder** 按钮左偏。

**根因**：`IkbsyEmptyIksZenby(iksReserveTrailingKp: 72)` 仅给按钮加 **右侧 72px padding**（前轮为避 FAB 重叠），破坏水平居中。

**修复**：Glowplan 空态 **移除 `iksReserveTrailingKp: 72`**。FAB 浮于 scroll 区外，空态 CTA 与标题同轴居中即可；勿用非对称 padding「假居中」。

**关联踩坑**：`Flutter-ui-layout-pitfalls.md` §Skinoo Glowplan 首页（已更正 reserve 用法）

---

## 4. 关键文件

| 区域 | 文件 |
|------|------|
| 筛选 sheet | `ikbsy_modals_iks_sheets_kp.dart` |
| Filter chip / Quick action / Empty | `ikbsy_shared_iks_widgets_me.dart` |
| Glowplan 首页 | `ikbsy_glowplan_iks_home_kp.dart` |
| FollowShelf 入口 | `ikbsy_shelf_iks_home_kp.dart`（未改，仅调 sheet） |

---

## 5. 复用要点（跨项目）

1. **Filter bottom sheet**：弃 M3 `FilterChip` → 自绘 blob chip + `showGeneralDialog` bottom align + scale-in；48% maxH + scroll。
2. **禁用 list row**：勿 `onSurface.withOpacity(0.38)`；用 **`outline` 色** + 图标槽同步降饱和。
3. **空态 CTA vs FAB**：FAB 重叠用 **bottom scroll padding**（如 `padding bottom 140`）或 FAB 专责创建；**勿** CTA 上单侧 `iksReserveTrailingKp` 偏移。
4. **scale-in sheet**：对齐 Skinoo visual lock — `iksImageScrim` barrier + `Alignment.bottomCenter` ScaleTransition。

---

## 6. 子文档 / 关联

| 文件 | 主题 |
|------|------|
| `cursor-ios-batch-Skinoo-designer-visual-lock-20260703.md` | ocean+slate · scale-in |
| `cursor-ios-batch-Skinoo-hukess-report-profile-ui-20260703.md` | 前轮 Report + Dermal |
| `Flutter-ui-layout-pitfalls.md` | §Skinoo Glowplan · §FollowShelf filter sheet · §Quick action 禁用对比度 |

---

## 7. 未做 / 已知

- `main_tool_flow_test.dart` 在「Spring Hydration → Build Routine」仍 **Bad state: No element**（前轮即存在，与本会话 UI 改动无关）
- 本轮未跑 GemStore 内购视觉 audit（hukess-start 清单项 ⏭️）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
