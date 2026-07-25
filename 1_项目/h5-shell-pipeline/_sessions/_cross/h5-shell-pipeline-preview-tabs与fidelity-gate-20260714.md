# h5-shell-pipeline · preview.tabs 与 Preview Fidelity Gate

> 2026-07-14 · 流水线架构 · 根除「预览 HTML ≠ 真机 UI」

## 背景

在 `lock.dimensions` 与 `build.agent` 之间插入 **`preview.tabs`**（步骤 8）：产出 `_preview/{slug}-tabs-preview.html` + `preview-canonical.md`。步骤 9 `build.agent` 单次会话仍负责文档 + Native + 全 H5（刻意不重拆）。

真机与预览差别大的**三类可根除根因**（不含「任务过重」）：

1. **主题真相源错位** — Agent 写 `{light,dark}` colors，`sync_h5_global_theme` 曾只认 flat → fallback 冷灰 candidate，覆盖手改。
2. **实现路径被洗回脚手架** — `dev.h5.build` → `sync_h5_page_scaffold()` **整文件覆盖** Hub/List/Settings Vue（`TAB_ROOT_BLUEPRINT`），抄好的预览 DOM 被抹掉。
3. **数据层空** — KPI 绑 `loadSeason()` 默认 0 / 魔法数 `|| 240`；`ensureBootstrapData` 仅 Hub onMounted。

## 流水线改造（已落地）

### 步骤链

```
preview.tabs → build.agent → dev.h5.build → dev.h5.gate
```

### 主题铁律

| 机制 | 文件 |
|------|------|
| `preview.tabs` 后从 canonical §Colors **解析** `skill-adapt/preview-approved-colors.json` | `preview_tabs.py` |
| 有 `_preview/*-tabs-preview.html` 时 **禁止** candidate fallback | `h5_theme_tokens.py` |
| 删除重复/游离 `THEME:pipeline` 块 | `h5_theme_tokens.py` |
| `build.agent` 出口校验 approved colors | `pipeline_v3_runner.py` |
| `dev.h5.gate` 校验 `--primary` 与 approved 一致 | `verify_h5_theme_system` + `preview_fidelity_gate.py` |

### Preview 锁（根治 scaffold 覆盖）

| 机制 | 行为 |
|------|------|
| `<!-- PREVIEW-IMPL:locked -->` | tab-root Vue 首行标记 |
| `is_view_preview_locked()` | 有 lock 或 canonical DOM markers ≥60% → **跳过** scaffold overwrite |
| 有 preview 时 | **跳过** 通用 `PAGE-SCAFFOLD` hub CSS 注入 |
| `dev.h5.gate` | `preview_fidelity_gate.py` 硬检 Hub/List/Settings marker + pill TabBar |

核心模块：`scripts/batch/preview_fidelity_gate.py`

### 数据契约

| 机制 | 行为 |
|------|------|
| `deriveHubKpis(runs)` | `store/data.ts` 统一聚合，禁止 Hub `|| 240` |
| `main.ts` 启动前 | `ensureBootstrapData()`（模板 + `sync_main_bootstrap`） |
| Gate | 禁止魔法数 KPI；要求 bootstrap 挂载 |

### Prompt 契约

- `phase_preview_tabs.txt`：canonical 须可解析 light/dark，流水线自动写 colors.json
- `phase_build_agent.txt`：tab-root 首行 PREVIEW-IMPL lock；禁止手改 `THEME:pipeline`
- `phase_h5_implementer.txt`：deriveHubKpis + main.ts bootstrap

## 验收标准（Done）

1. `global.css` 仅一块 `THEME:pipeline`，`--primary` === canonical
2. `dev.h5.build` 日志：`skipped page scaffold (preview-locked)`
3. 冷启动后 Hub KPI / Recent 来自 seed，无魔法占位

## 测试

- `test_preview_fidelity_gate.py`（colors 解析 + scaffold 跳过）
- `test_preview_tabs.py`（light/dark 格式）

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 案例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Rolioo/h5-shell-pipeline-Rolioo-预览抄版根除-20260714]]
- 领域：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
