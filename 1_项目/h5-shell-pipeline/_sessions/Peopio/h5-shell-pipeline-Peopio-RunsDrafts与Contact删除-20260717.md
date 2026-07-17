# Peopio — Runs 页 Drafts 迁移 · 统计扩展 · Contact 删除

> 日期：2026-07-17  
> 包：`output/Peopio-Swift/Peopio/h5` · batch TEST-0717 · `h5_swift_shell`  
> 主题：Tab2 Runs 信息架构 + 联系人详情删除

## 完成摘要

| 项 | 结果 |
|----|------|
| Your Drafts 从 Hub 迁出 | ✅ 整块从 `HubView.vue` 移除 |
| Drafts 落点 Tab2 Runs | ✅ 位于 Hero + 筛选 + **统计区下方** |
| 统计区扩展 | ✅ 3 项 → 8 项 KPI 网格（3 列） |
| Course 筛选联动 | ✅ All / Work / Social / Family 同步过滤统计、草稿、已完成 runs |
| 共享 draft 逻辑 | ✅ 新建 `src/lib/draftFlow.ts` |
| Contact 右上角删除 | ✅ `PersonDetailView` TopBar trailing 垃圾桶 + confirm |
| 构建 | ✅ `npm run build:deploy` 通过 |

## 同批次前置（本会话续跑上下文）

| 项 | 说明 |
|----|------|
| 事件独立表 | `PersonEvent` + `events_v1`；只增删不改 |
| People / 详情 | 列表「新增事件」；详情 Events 卡片内 Add event；Edit 在 hero 铅笔 |
| Reference Slides | `WizardSlidesView.vue` 美化 |
| Hub Tab1 | 保留关系星域；vault KPI 仍显示 draftCount，主列表 drafts 已迁走 |

## Runs 页信息架构（最终）

```
TopBar (+ 新建)
Hero — Runs & drafts
Course 筛选 chip（All / Work …）
统计网格 8 项
Your Drafts（+ New Rehearsal Plan + 卡片列表）
工具栏（Sort / 日期范围）
Recent Sessions（已完成 runs）
```

### 统计 8 项

| 指标 | 含义 |
|------|------|
| Completed | 已完成次数 |
| This week | 本周次数 |
| Drafts | 草稿总数 |
| Avg wpm | 平均语速 |
| Ready | stepCompleted ≥ 3 的草稿数 |
| Total time | 累计排练分钟 |
| On pace | 无 overtime 占比 |
| Last run | 距上次完成（Today / Nd） |

筛选 **Work** 时上述三项数据源均只含 `course === 'work'`；**All** 不过滤。再点已选 chip 切回 All。新建草稿：选 Work → Work 草稿；选 All → 默认 Work。

## 关键文件

| 文件 | 变更 |
|------|------|
| `src/lib/draftFlow.ts` | `draftBadge` / `progressSegs` / `openDraftById` / `startNewRehearsalPlan` / `listDraftRows` |
| `src/views/RunsView.vue` | 布局重排 + `runs-stats` 网格 + `runs-drafts` 区块 |
| `src/views/RunsView.logic.ts` | `statsTiles` / `filteredRuns` / drafts 与 chip 联动 |
| `src/views/HubView.vue` | 移除 `hub-drafts` section |
| `src/views/HubView.logic.ts` | 删 `drafts`/`startWizard`；`openDraft` 委托 `draftFlow` |
| `src/views/PersonDetailView.vue` | TopBar `#trailing` 删除按钮 → `removeProfile` + 确认框 |

## draft 打开路由（`openDraftById`）

| stepCompleted | 跳转 |
|---------------|------|
| ≤ 0 | `/wizard/import` |
| 1 | `/wizard/timemap` |
| 2 | `/wizard/slides` |
| 3 | `/live` |
| ≥ 4 | 有 run → `/export?runId=`；否则 `/live` |

## Contact 删除行为

- 确认文案含姓名 + 事件一并删除提示
- 删除前停止录音/播放
- `removeProfile(id)` 级联 `removeEventsForProfile`
- 成功后 `router.replace('/people')` + snack

## 验证

```bash
cd output/Peopio-Swift/Peopio/h5 && npm run build:deploy
```

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 关联：[[Peopio/h5-shell-pipeline-Peopio-Tab1关系星域-20260717]] · [[Peopio/h5-shell-pipeline-Peopio-人际小档案台账锚定-20260717]]
