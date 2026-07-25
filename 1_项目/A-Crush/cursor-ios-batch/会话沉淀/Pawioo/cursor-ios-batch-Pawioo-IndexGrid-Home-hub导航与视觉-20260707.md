# Pawioo Index Grid Home · hub 导航与视觉重构（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 触发 | `#/home` Gentle & Settle 与底部 Tab 入口重复；Compare/Export 无数据可点；hub 六宫格视觉丑；改代码后模拟器仍见旧 UI |
| 结论 | hub 保留为 Welcome 落地页；**home 无 tabBar** + **页内三大入口卡片** + KPI 条 + quick actions；流水线 gate/prompt/deck 同步 |

## 问题链

### 1. Gentle & Settle 为何是「首页」

- 非 Tab1 名，而是 **AppBar 品牌副标题**（`Pawioo - Gentle & Settle`）。
- `h5_shell` **豁免** tool_flutter「Welcome → Tab1」；Designer deck 抽到 **Index grid home → drill-down**，Splash/Welcome 后 `navigate('#/home', true)`。

### 2. 首版 hub 缺陷

| 现象 | 根因 |
|------|------|
| 上排 Reference/Journal/Household 与底栏 Tab 重复 | Index grid 实现把 tab-root 路由同时放在 hub tile 与 tabBar |
| Compare/Export 像「没作用」 | 无数据仍可跳转或进空态/占位 export |
| `flutter run` + Hot Restart 仍见旧 UI | **assets vault 不进 Dart 热更包**，须 full rebuild |

### 3. 用户意图澄清

- **路线 A 内容规范**（KPI、空态门闸）保留。
- **home 不要与 Tab 双轨导航**：hub 用页内入口，**`#/home` 不渲染 tabBar**。
- 视觉：六同质 hex → **Explore 大卡片 + KPI 横条 + Quick actions 列表**。

## 成品方案（Pawioo vault）

### `#/home` 信息架构

1. Tagline 一句
2. **Explore**：3 张插图 entry card → `#/reference` / `#/journal` / `#/household`
3. **Today's snapshot**：3 列圆角 KPI（只读）
4. **Quick actions**：Compare / Export（`data-empty` + toast）；Settings 仅 AppBar
5. **`c-paaow-page--hub`**，**无 `U.tabBar()`**

### Tab 根页

- `#/reference` / `#/journal` / `#/household` 仍拼 tabBar，Tab 切换用 `replaceState`。

## 流水线（A-Crush `billkes/release/2.0.0`）

| 变更 | 说明 |
|------|------|
| `h5_bundle_gate._verify_hub_home_tab_bar` | **反转**：home **禁止** tabBar；应 `page--hub` |
| `_verify_hub_tile_route_dedup` | 仅当 **hub 同时有 tab 入口 tile + tabBar** 时警告 |
| `_verify_empty_state_cta_guard` | Compare/Export 须 disabled 门闸 |
| `phase_h5_kit_block.txt` / implementer / deck constraints | hub 语义写死 |
| `H5壳Flutter交付自检清单.md` | vault 改动须 **full rebuild**，禁仅 Hot Restart |

## 关联提交（产包仓）

**Pawioo-Flutter**（节选）：

- `427110d` — overlay 栈 + home 入口卡片/KPI CSS（同批 render/core/baseline）
- `7c2dae5` / `33b5e5e` — deck + hub gate 约束（A-Crush）

## 验收口诀

> Index grid：**home = 页内入口 + 无 tabBar**；Tab 内才 tabBar；改 vault 必 **flutter clean**。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-index-grid-hub-导航与assets热更-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
