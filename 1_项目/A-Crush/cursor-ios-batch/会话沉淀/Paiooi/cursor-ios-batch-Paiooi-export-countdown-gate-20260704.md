# Paiooi audit-extra-2 — Countdown export gate (2026-07-04)

| 项 | 结论 |
|----|------|
| **检查** | Move-in Compliance Countdown Export Preview → Save to Photos |
| **实现** | `piaii_export_countdown_layer.dart` 内联 gate（未拆 mesh_gate presenter），行为合规 |
| **顺序** | debounce → free≤0 时 Insufficient/Confirm → photos 权限 → `RepaintBoundary.toImage` → **`Gal.putImageBytes` 成功** → `PiaiiSetiiFreeRemainingAction` 或 `PiaiiSetiiCoinBalanceAction` |
| **失败路径** | 权限拒、Confirm 取消、`byteData==null`、gal catch → **不 dispatch** |
| **UI** | `PiaiiFreeTieriiFooter`：`Free exports remaining: N`（N>0）；N=0 显示 coin 价文案 |
| **持久化** | `free_remaining_v1` 默认 3；middleware 写 prefs |
| **对照** | `Flutter-widget-rasterize-export.md` §导出门禁；Seasonal Recap 同文件 **无** coin/free gate（audit-extra-5 独立） |

**Agent 验收**：MVP 包 gate 可在 view 层，只要 gal 成功后扣费、第 4 次弹 Confirm 即可 PASS。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
