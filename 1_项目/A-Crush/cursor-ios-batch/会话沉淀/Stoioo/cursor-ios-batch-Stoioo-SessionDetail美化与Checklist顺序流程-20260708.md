# Stoioo — Session Detail 美化 + Checklist 顺序流程（2026-07-08）

> 活跃包 · `h5_shell` · `/sessions/:id` · Tab2 游戏夜详情

## 现象

1. Session Detail 扁平 `list-row` + 四等宽底栏，与 Archive/Adapt HUD 层级不一致  
2. 美化后变灰按「前 N 行」展示，但 `toggleCheck` 只 `checklistDone++`、忽略 `nid` → 点哪都行、灰行可重复点  
3. 无「开始 / 结束」约束，用户困惑能否未 start 就勾选、完成后能否再改

## 方案

### 视觉（Case File Session Dossier）

| 区块 | 实现 |
|------|------|
| 档案头 | `session-detail__dossier` · `STOIOO SESSION` · 进度条 · status 印章 |
| 计时 HUD | Checklist 大数字 · **动态指引** `session-detail__hint` · start/end 胶囊 |
| Flow | beat + flow-dot + `formatSceneSec` · countdown 胶囊 |
| Clue | 纸质档案卡 + Voice clue |
| 底栏 | Export 全宽 · Passcode/Reference/Split 横排 |

### 数据

| 字段 | 用途 |
|------|------|
| `checkedNodeIds[]` | 按序前缀勾选（`sessionCheckedIds` 规范化） |
| `sceneActive` | `Mark scene start` 后为 true，勾选完成置 false |
| `status` | 全勾满 → `'completed'`，锁定 scene 与计时按钮 |

### 流程铁则

1. **Mark scene start** → `sceneActive=true`，当前 scene `--active` 高亮  
2. **点当前 scene** → 入 `checkedNodeIds`，`sceneActive=false`  
3. **顺序** — 只能勾 `idx === checked.length`；乱点 snack  
4. **撤销** — 仅最后一条且非 `sceneActive`  
5. **Mark scene end** — 仅记录 `marks`（带 `nodeId`），须已 start  
6. **completed** — 全行 `--locked`，按钮 `disabled`

### 指引文案（HUD `sessionFlowHint`）

- 待开始：`Mark scene start when your table is ready for Scene 1.`  
- 进行中：`Scene running — tap Scene N when this beat is done.`  
- 已完成：`All scenes complete — export your game-night timeline below.`

非法操作 snack：`Mark scene start before completing this beat.` 等。

## 改动文件

- `assets/rvszp_vault/rvszp_entry.htm` — CSS `session-detail__*` / `session-scene--*` · `sessionCheckedIds` · `sessionFlowHint` · `persistSession` · `handleTimeMark` · `toggleCheck` · `renderSessionDetail` · `createSession`（`checkedNodeIds` + `sceneActive`）

## Pitfall（单包记录 · 待 ≥2 包验证后升域）

> 列表美化若用 `idx < checklistDone` 表现完成态，**必须**与 `toggleCheck` 共用同一数据源（`checkedNodeIds` 顺序前缀），否则灰态与点击语义分裂。

## 验收

- [ ] 未 start 不能勾选；start 后仅当前行可勾  
- [ ] 不能跳关；灰行 completed 后不可再改  
- [ ] HUD 指引随状态切换  
- [ ] 旧 session 首次操作后写入 `checkedNodeIds`

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Archive详情CaseFileDossier美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-AdaptFlow-Scene-item美化-20260708]]
- 骨架屏：`skeleton.md` §scene-run-row（Sessions 列表）；Session Detail 无首帧 skeleton

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
