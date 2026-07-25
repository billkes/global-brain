# 存量提纯报告（2026-07-05 · 第二轮 A→B→C 一次跑完）

> 接续 `purify-report-20260705.md` 第一轮（_sessions 77 篇）。

## 本轮动作

| 阶段 | 动作 | 数量 |
|------|------|------|
| **A** | `1_项目/A-Crush/cursor-ios-batch/合包索引/cursor-ios-batch-<项目>-*` → `_sessions/<项目>/` | **48** |
| **A** | 跨项目 checklist → `_sessions/_cross/` | **1**（hukess-Bakioo-Skinoo） |
| **C** | 流水线/规则文档 → `2_领域/` 顶层 + stub | **20** |
| **C** | hukess-session / 视觉蓝图-v2 → `_sessions/_cross/` | **4** |
| **B** | 老项目 inbox 审计 + 追加 pitfalls | **+12 条** |

## 提纯追加（本轮 net-new）

| 目标文件 | 新增 |
|----------|------|
| `Flutter-iap-storekit-pitfalls.md` | +2（partial query 两策略 · query loading 混绑） |
| `Flutter-ui-layout-pitfalls.md` | +1（Gallery copy 到 user_media） |
| `Flutter-widget-rasterize-export.md` | +2（UGC precache · permission fail 不扣费） |
| `Flutter-widget-test-pitfalls.md` | +2（SnackBar 遮挡 CTA · Save 屏外） |
| `Flutter-architecture-patterns.md` | +3（demo mock vault/ops/seed） |
| `Flutter-dart-model-pitfalls.md` | +1（demo seed ↔ 持久化） |

## 当前库存

| 位置 | 数量 | 状态 |
|------|------|------|
| `_sessions/` 正文 | **129** | 溯源库，不删 |
| `1_项目/A-Crush/cursor-ios-batch/合包索引/` stub（cursor-ios-batch） | **已删除**（2026-07-05） |
| `1_项目/A-Crush/cursor-ios-batch/合包索引/` 项目索引 | **~24** | 保留（不需提纯） |
| `1_项目/A-Crush/cursor-ios-batch/合包索引/` 老项目细节 | **~33** | 已 audit，共性已写入 pitfalls |
| `2_领域/` 流水线文档 | **+20** | 从 inbox 升级 |

## 仍保留 inbox 的内容（设计如此）

- `项目功能对齐索引.md` — 总索引
- `*-A面索引.md` / `*-B面合包索引.md` — 项目入口
- `0630-*` / `WanFaGuiYi-*` — 复盘/分工
- `purify-report-*.md` — 提纯报告

## 是否「全部提纯」？

| 维度 | 结论 |
|------|------|
| **跨项目技术 pitfall** | ✅ 已覆盖 87-0630 → 87-0705 全部已知共性 |
| **单包 UI polish 细节** | ⏸ 留 `_sessions/`（Skinoo/Wardio hukess 17+14 篇） |
| **项目索引** | ⏸ 留 `1_项目/A-Crush/cursor-ios-batch/合包索引/`（检索入口） |
| **新产出** | 走 `_sessions/` + `/hukess-end` 同步 append 顶层 |

**结论**：通用知识库提纯 **已完成**；单包会话与项目索引 **按设计保留**，不算漏提纯。

## 导航
- 上级：[[3_资源/MOC-资源]]
