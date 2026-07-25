# Rolioo · 预览与真机 UI 差异根除

> 2026-07-14 · 活跃包 · `h5_swift_shell` · `output/Rolioo-Swift/Rolioo` · batch TEST-0714

## 现象

真机 Home 与 `_preview/rolioo-tabs-preview.html` 差别大：冷灰 CTA、Hero 无骰子、棋盘空白、扁平 TabBar、KPI 全 0。

## 根因摘要

| 层 | 问题 |
|----|------|
| 主题 | `sync_h5_global_theme` 刷回 slate；`preview-approved` `{light,dark}` 曾未消费 |
| 结构 | `dev.h5.build` 的 `sync_h5_page_scaffold` 覆盖 `HubView.vue` 为通用脚手架 |
| 数据 | seed 未在启动时注入；Hub 用 `|| 240` 占位 |

## 本包修复

### 流水线状态（会话末）

| 步骤 | 状态 |
|------|------|
| 1–8 preview.tabs | done |
| 9 build.agent | done（Native 目录/签名曾人工修） |
| 10–11 plan.gate / dev.h5.build | done |
| 12 dev.h5.gate | 曾失败已修 gate 项；改 fidelity 后 **0 issues** |
| 13+ | 待续跑 |

### H5 对齐

- **HubView / ListView / SettingsView**：首行 `<!-- PREVIEW-IMPL:locked -->`；Hub 结构对齐 preview（home-hero · float-sheet · board-path · legend · segment · cta-game）
- **global.css**：暖色 `#EA580C` / `#FFFBF7`；浮动 pill TabBar
- **data.ts**：`deriveHubKpis()`；去掉魔法数
- **main.ts**：`ensureBootstrapData()` 在 `createApp` 前
- **defaultSeed.ts**：`Coral Cup Finals` 等 seed + `planId`

### 验证

```bash
# fidelity gate 0 issues（2026-07-14）
PYTHONPATH=scripts python3 -c "..."  # collect_preview_fidelity_violations + verify_h5_theme_system

cd output/Rolioo-Swift/Rolioo/h5 && npm run build  # ✓
```

## 续跑建议

从 `dev.h5.build` 或菜单步骤 12 续跑 `./run.sh --name Rolioo`；真机刷新对比 `_preview/rolioo-tabs-preview.html` 三屏。

## 关键路径

| 用途 | 路径 |
|------|------|
| 预览 HTML | `output/Rolioo-Swift/Rolioo/_preview/rolioo-tabs-preview.html` |
| Canonical | `_preview/preview-canonical.md` |
| 批准色板 | `skill-adapt/preview-approved-colors.json` |

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Rolioo]]
- 流水线：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-preview-tabs与fidelity-gate-20260714]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
