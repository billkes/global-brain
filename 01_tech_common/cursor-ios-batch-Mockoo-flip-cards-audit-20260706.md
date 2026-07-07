# Mockoo audit-extra-5 · Client Lane Detail 翻转卡验收要点

## 通过判据（Agent 目视 + grep）

| 项 | 期望 |
|----|------|
| 动效 | 仅 version board：`AnimatedContainer`/`Tween` **220ms** + **`Curves.easeOutCubic`** Y 轴 `rotateY` |
| 交互 | **单击** toggle 正/背面；**勿**用 `Hero`（视觉锁 `motion.forbidden` 含 Hero） |
| 布局 | 375pt 下卡宽 **`min(168, (contentW - gap) / 2)`**、高 **220**；**>2 张** 时 `ListView` 横滑 |
| 隔离 | Orders/Archive **3 列网格** 无 `rotateY` / flip 动画（仅 lane detail 有 220ms） |

## 易漏修

- 背面文字：外层 `rotateY(π)` 后须内层 **`Transform(rotateY(π))`** 反旋，否则背面镜像。
- 卡宽写死 180pt 会在 375 上 **2 张即溢出**；应按 `(maxWidth - 12) / 2` 动态算，与功能文档 `(375-48)/2` 一致。
- `AnimatedContainer` 同时 lerp `transform` 即可；路由/Sheet 仍 **0ms**（勿把 220ms 套到 grid tile）。

## 案例

Mockoo `sofrp_lane_detail_wave.dart`（2026-07-06 audit-extra-5）

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
