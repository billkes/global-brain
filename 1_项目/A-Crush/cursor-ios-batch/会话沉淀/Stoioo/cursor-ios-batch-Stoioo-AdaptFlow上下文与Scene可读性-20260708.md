# Stoioo · Adapt Flow 上下文与 Scene 可读性（20260708）

> 路由 `#/scripts/:id/adapt` · S05 流程编辑 · `renderAdapt()`

## 现象

Adapt Flow 页过于简约：仅标题 + 数字 chip + Scene N / 300s，用户不知在改哪个剧本、数字含义、Scene 是否可点。

## 修复（短文案 · 不过度描述）

| 区域 | 改动 |
|------|------|
| 顶部 intro | 剧本名 kicker +「Adjust timed scenes for N players at your table」+ `N scenes · ~X min total` |
| Table size | section label；chip 文案 `4 players` … `8+ players`；`playerCount===8` 映射选中 `8+` |
| Scene 列表 | label「Scene beats」；折叠行 = 标题 + 副标题（`Player X · tap to edit`）+ `5:00` + chevron |
| 展开态 | 副标题改「Edit duration, role, and clue gate」 |
| 时长 | `formatSceneSec` 替代裸 `300s`（含 stepper 联动） |
| 底部 | footer hint「Save to use this flow in game nights」 |

## 产出

- `Stoioo/assets/rvszp_vault/rvszp_entry.htm` — CSS `c-rvszp-adapt-*` / `c-rvszp-expansion__*` · `renderAdapt()` · `adaptPlayerLabel()`
- 规范回写：`data/static/component_kit/data_display/expansion_tile.md` §`adapt_flow_head`

## 验收

- [ ] 进入 Adapt 可见剧本名与玩家数说明
- [ ] Scene 行可识别为可展开编辑
- [ ] 改 stepper 后头部时长同步为 `m:ss`

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ScriptDetail丰富化-20260708]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-子页风味滚动条去风味-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
