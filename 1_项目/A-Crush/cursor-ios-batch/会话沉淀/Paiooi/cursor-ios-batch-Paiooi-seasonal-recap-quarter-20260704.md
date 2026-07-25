# Paiooi audit-extra-5 — Seasonal recap quarter scope (2026-07-04)

| 项 | 结论 |
|----|------|
| **检查** | Seasonal Recap Summary Card Screen |
| **根因** | `_piaiiComputeii` 用全量 `piaiiReadingsii`/`piaiiChecksii`，未按 `piaiiSeasoniiKey`（如 `2026-Q3`）过滤 → 空季度仍显示历史统计 |
| **修复** | `PiaiiRecapiiLayer.piaiiBoundsiiForSeason` + `piaiiIsiiInSeason`；readings 按 `piaiiSavediiAt`、checks 按 `piaiiCheckediiAt` 落入季度区间 |
| **聚合** | avg PPM = 当季 readings + checks 的 `ppmValue` 均值；check count = 当季 checks 条数；best/worst room 优先 readings，仅 checks 时回退 check 标签 |
| **空态** | 当季双空 → `PiaiiEmptyiiState` **NO DATA THIS SEASON** + `piaiiHeadlineiiBold: true`（w800） |
| **Share Recap** | `_piaiiShareiiRecap` 仅 photos 权限 + `Gal.putImageBytes`；**无** free/coin gate（与 export countdown 不同） |
| **路由** | push 经 `PiaiiNaviiCoordinator.piaiiPageiiRoute` 已包 `PiaiiGlobaliiBackground` |

**Agent 验收**：有当季数据时预览卡显示 Avg PPM + Checks logged；无当季数据时 bold 空态；Share 不弹 coin 对话框。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
