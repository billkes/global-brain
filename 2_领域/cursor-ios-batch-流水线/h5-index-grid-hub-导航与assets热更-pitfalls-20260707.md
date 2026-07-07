# h5_shell Index Grid Home 导航与 assets 热更 pitfalls（20260707）

> 来源：Pawioo `#/home` hub 与 Tab 重复、无数据 CTA、vault 热更不生效。

## 现象 A：hub 与 Tab 双轨

- Welcome 后 `#/home` 上排 Reference/Journal/Household **且** 底部 tabBar 同款三项。
- 或 KPI 版 hub 去掉上排入口后 **仅留 tabBar**，用户认为「首页不该是 hub + 底栏」。

## 根因

| 点 | 说明 |
|----|------|
| Designer deck | `Index grid home → drill-down` 被实现成「hub + tabBar 双入口」 |
| Gate 历史 | 曾要求 `renderHome` **必须**拼 tabBar（与产品意图相反） |
| h5 vs tool | `h5_shell` Welcome 落地路由由 H5 SPA 自定，易与 tool_flutter「Tab1=Home」混淆 |

## 推荐模式

1. **`#/home`**：页内 **entry cards** 进三个 tab-root；**不**拼 `U.tabBar()`；用 `c-paaow-page--hub`。
2. **Tab 根页**：拼 tabBar + `navigate(tabRoute, true)`（replace）。
3. **KPI**：横条/card 只读，**不**占与入口同权重的 hex 网格。
4. **Quick actions**（Compare/Export）：`data-empty` + snack；Settings 可仅 AppBar。
5. **Gate**：home 有 tabBar → 警告；home 同时 tab 入口 + tabBar → 警告。

## 现象 B：改 vault JS 模拟器仍旧 UI

- Hot Reload / Hot Restart **不更新** `assets/{prefix}_vault/` 内 JS/CSS/HTM。

## 修复

- 停 `flutter run` → 建议 `flutter clean` → 全量重装（或删 app）。
- 交付自检：《H5壳Flutter交付自检清单》§2 vault full rebuild 条。

## 反模式

- home 六宫格 + tabBar 六项重复
- hub 仅 KPI + tabBar（无页内 Tab 入口却去掉 tabBar）
- 用 Hot Restart 验收 H5 改动

## 流水线

- `h5_bundle_gate`：`_verify_hub_home_tab_bar`、`_verify_hub_tile_route_dedup`、`_verify_empty_state_cta_guard`
- `designer-deck.json` → `navigationPattern.constraints["Index grid home → drill-down list"]`

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/Pawioo/cursor-ios-batch-Pawioo-IndexGrid-Home-hub导航与视觉-20260707]]
