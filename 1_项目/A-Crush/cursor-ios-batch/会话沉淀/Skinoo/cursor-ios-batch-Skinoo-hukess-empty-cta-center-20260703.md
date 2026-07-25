# Skinoo hukess 会话 — Glowplan 空态 Create Folder 按钮居中（2026-07-03）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

**触发链**：截图反馈 Create Folder 左偏 → 查 `IkbsyEmptyIksZenby` → 去 FAB 避让 hack → `/hukess-end`

---

## 现象

Glowplan 无 folder 空态：icon / 标题 / 副标题水平居中，**Create Folder 主按钮明显左偏**（右留白大于左）。

---

## 根因

上一轮 Glowplan 精修为避开右下角 FAB，给空态 CTA 加了 **`iksReserveTrailingKp: 72`** → 内部 **`Padding(padding: EdgeInsets.only(right: 72))`**。仅缩右侧宽度，**不是**对称 inset，视觉上按钮整体左移。

对齐第二大脑：`2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §SingleChildScrollView 内空态/Column 水平贴左（同类：块级 CTA 在 cross 轴未真正居中）。

---

## 修复

| 项 | 做法 |
|----|------|
| **共享空态** | 删除 `iksReserveTrailingKp` 参数与 asymmetric padding |
| **Column** | 补 **`crossAxisAlignment: CrossAxisAlignment.center`** |
| **CTA** | 恢复全宽 `SizedBox(width: double.infinity)` + `FilledButton` |
| **调用方** | `ikbsy_glowplan_iks_home_kp.dart` 去掉 `iksReserveTrailingKp: 72` |

**FAB 与 CTA**：空态区在 scroll 内容中部，FAB 在 shell 右下；**勿**用单侧 padding 假避让，会破坏居中。若未来真重叠，用 scroll bottom padding 或 FAB 仅保留单入口。

---

## 改动文件

- `lib/.../ikbsy_shared_iks_widgets_me.dart` — `IkbsyEmptyIksZenby`
- `lib/.../ikbsy_glowplan_iks_home_kp.dart` — 空态调用

---

## 第二大脑索引

- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` — §空态 CTA 勿用 asymmetric padding 避让 FAB
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-welcome-glowplan-quickactions-20260703.md` — 原引入 `iksReserveTrailingKp` 的会话（已 supersede 避让方案）

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
