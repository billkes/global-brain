# h5_shell：retry slot 与 render 按屏拆分 — pitfalls（20260707）

> 从 Pawioo 首包成品复盘提炼，适用于所有 `h5_shell` 包。

## 现象 1：Flutter retry 图永远不出

| 项 | 说明 |
|----|------|
| **表现** | `资源计划.md` 写了 `retry_illustration`，但 `image_prompts.json` 为 `entries:[]`，`panel_ao_raster_bt/` 仅 `.gitkeep` |
| **根因** | `download_all_workspace_images` 只对 `tool_flutter` 读 `assetSlots`；h5_shell 走 content 路径且列表为空；维度锁 `assetSlots=[]` |
| **修复** | PR-A：`include_h5_vault` 时 `build_h5_shell_retry_slots()` 注入 1 slot；pipeline 传 `h5_shell=True`；phase9 gate 告警 |

## 现象 2：h5_modular_full 退化为单文件 render

| 项 | 说明 |
|----|------|
| **表现** | 仅 `paaow_render.js`（614 行），无 `paaow_render_splash.js` 等 |
| **根因** | prompt 只要求 functional-render **函数**，未强制 **每屏独立文件**；gate 只查 `panels/` 目录存在 |
| **修复** | PR-B：kit/shell prompt 硬约束 ≥5 个 `{prefix}_render_*.js`；`h5_bundle_gate` 软警告；允许 entry 内联 sprite 替代 marks.svg |

## Agent 自检

- [ ] 维度锁 / 本包资源布局 `assetSlots` 含 `retry_illustration`
- [ ] `paaow_panels/` 下 render 模块数 ≥5（functional-render + modular_full）
- [ ] entry.htm 末尾调用 `router.start()` 且加载 core + render 模块

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[cursor-ios-batch-h5-kit-deck-十一维-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/Pawioo/cursor-ios-batch-Pawioo-h5-shell-成品复盘-pr-ab-20260707]]
