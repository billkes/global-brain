# Pawioo h5_shell 成品复盘 + 流水线 PR-A/B（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 触发 | 全流水线跑完后成品分析 → 制定后续改动 → **PR-A/B 已落地** |
| 结论 | 11 维 H5 Kit 首包全绿可审；两处非阻塞瑕疵已通过脚本/ prompt/ gate 闭环 |
| 单测 | `test_programming_layout` + `test_h5_bundle_gate` + `test_phase9_asset_gate` → **25 passed** |

## Pawioo 成品状态（跑完后）

| 阶段 | 状态 | 备注 |
|------|------|------|
| PM+UI+Plan | done | 146s |
| Programmer (+ H5 agent) | done | entry 7889B · render.js 614 行 · core.js 526 行 |
| Auditor | done | 956s |
| Assets | done | 8 张 vault PNG 已生成 |
| flutter analyze | 0 issues | |

### 11 维 Kit 验证 ✅

- Utility-first + 30+ `u-paaow-*` · `Paaow.ui.*` · hash-router · per-screen-scope · raw-localStorage · no-motion
- entry.htm 已 wire：`core.js` + `render.js` + `router.start()` + vanilla-delegation

### 两处原瑕疵（PR 前）

1. **Flutter retry 光栅缺失**：`assets/panel_ao_raster_bt/` 仅 `.gitkeep`；`image_prompts.json` 空
2. **h5_modular_full 退化为 monolith**：单文件 `paaow_render.js`，未按屏 `{prefix}_render_<slug>.js` 拆分

## PR-A：Flutter retry slot（已实现）

| 文件 | 改动 |
|------|------|
| `asset_naming.py` | `build_h5_shell_retry_slots()` — 1 条 `{prefix}_panel_retry_offline.png` |
| `programming_layout.py` | `include_h5_vault=True` 注入 assetSlots；h5 不再走 tool 六图 |
| `pipeline.py` / `flutter_ops.py` | `h5_shell` 预下载走 `download_tool_flutter_assets` |
| `phase9_asset_gate.py` | `h5_shell_retry_slot_issues()` 缺件/过小告警 |
| `phase_h5_assets_block.txt` | 补充 retry 生成说明 |

## PR-B：按屏 render 拆分（已实现）

| 文件 | 改动 |
|------|------|
| `phase_h5_kit_block.txt` | 硬约束：`{prefix}_render_<slug>.js` ≥5，禁 monolith |
| `phase_h5_shell_block.txt` | PM 资源计划列每屏 JS · `audit-extra-h5-modular-split` |
| `h5_bundle_gate.py` | 软 gate 计数 render 模块；entry 内联 ≥8 `<symbol>` 可替代 marks.svg |

## 对已有 Pawioo 包

维度锁 `assetSlots` 仍可能为空（改脚本前已生成）。补 retry 任选：

1. 重跑 scaffold / `apply_layout_to_workspace` 刷新维度锁后重跑 assets
2. 或 Assets Agent 按 `资源计划.md` Flutter slot 手补 `paaow_panel_retry_offline.png`

Monolith `paaow_render.js` 仅 **warning**，不阻塞；下一包 Programmer 应产出 ≥5 个 render 文件。

## 未做（P1  backlog）

- PR-C：Auditor 解析 `资源计划.md` 缺件盘点
- PR-D：`image_prompts.json` 渲染后保留 `status=rendered` 归档
- PR-F：modular-split 提升为 iron 硬审

## 关联产出路径

- 工作区：`A-Crush/cursor-ios-batch/output/Pawioo-Flutter/Pawioo/`
- 前缀：`paaow` · vault：`assets/paaow_vault/paaow_entry.htm`
- 登记：`kitDeckSelections` 11 维 · `h5VaultPattern=h5_modular_full`

## 导航

- [[../索引-Pawioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]]
- 前序：[[cursor-ios-batch-Pawioo-h5-shell-rerun-prep-20260707]] · [[../_cross/cursor-ios-batch-h5-kit-deck-scheme-b-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
