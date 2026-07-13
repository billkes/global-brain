# h5-shell-pipeline — skill.pages H5 canonical 页面差异化（2026-07-13）

## 背景

用户对比 `output/Buildioo-Swift/Buildioo/design-system/buildioo/pages` 与 `output/Prompio-Swift/Prompio/design-system/prompio/pages`，发现 9 个 canonical 页面内容几乎相同（仅标题不同），质疑设计系统页面覆盖是否失效。

涉及活跃包：Buildioo、Prompio（batch TEST-0714，`h5_swift_shell`）。

## 现象

| 层级 | 表现 |
|------|------|
| 包内 | `splash.md` 与 `hub.md` diff 仅 `# Splash` vs `# Hub` 标题行 |
| 包间 | 骨架同为 landing「Hero + Feature grid + CTA」；差异仅 PROJECT 名与少量 layout 数值 |
| Page Type | 多数页面被判为 **Product Detail**（Buildioo query 含 `shopping` → 子串命中 `shop`） |

## 根因

1. **`skill.pages` 委托 ui-ux-pro-max `persist_design_system`** 生成每页 override
2. **`page_query` 被 `base_query`（整段 `searchQuery`）淹没** — `{base_query} {page} screen` 中页面名权重极低
3. **`_detect_page_type` / `_generate_intelligent_overrides`** 对同一长 query 返回相同 landing CSV 记录
4. **真正差异化在 `MASTER.md`**（颜色、字体、pattern），`pages/*.md` 未承担 H5 壳页面语义

关键代码路径：

- `scripts/batch/skill_pages.py` → `persist_design_system(candidate, page, ...)`
- `ui-ux-pro-max-skill/.../design_system.py` → `format_page_override_md` / `_generate_intelligent_overrides`

## 修复

### 1. 本地 H5 canonical 页面生成器（不再走 uupm 通用 landing 检索）

| 新增 | 作用 |
|------|------|
| `H5_PAGE_SPECS` | 9 页各一套语义模板（splash/welcome/hub/list/detail/store/export/plaza/settings） |
| `_format_h5_page_override_md` | 写出差异化 override + Product Context + Design System Anchors |
| `_write_h5_page_file` | 落盘 `design-system/<slug>/pages/<page>.md` |
| `_persist_pages(..., h5_canonical=True)` | 仅 MASTER 仍调 uupm；canonical 页面走本地生成 |

### 2. 每页注入内容

- **Product Context**：受众、核心场景、local feature、product flow（来自 `skill-input/context.json` + CSV row）
- **Design System Anchors**：`pattern.name/sections`、`style.name/effects`（来自 `selected-candidate.json`）
- **页面语义**：如 splash 要求 `shellReady`；plaza 要求 `#/plaza` + Settings 长按版本号；hub 要求 category chips + Tab bar

### 3. 变更文件

- `scripts/batch/skill_pages.py` — 核心实现
- `scripts/batch/tests/test_skill_pages.py` — 9 项单测

## 验证

```bash
PYTHONPATH=scripts python3 -m pytest scripts/batch/tests/test_skill_pages.py -v
# 9 passed
```

对 Buildioo / Prompio 重跑 `run_skill_pages` 后：

- splash → `Page Type: Splash / Launch`，含 `shellReady`
- hub → `Page Type: Hub / Home Dashboard`，含 category chips
- 两包 hub.md 在 Product Context 与 Design Anchors 上明显不同

## 后续注意

- 已有产包需重跑 `skill.pages` 阶段才能刷新 `pages/*.md`（MASTER 不受影响）
- `sync_pages_from_spec`（plan.gate 后从 `功能文档.md` 补屏）对 **非 canonical** 自定义屏仍走 uupm
- 若 uupm 升级 `format_page_override_md`，H5 canonical 路径已解耦，不受影响

## 关联选型（修复时两包 candidate）

| 包 | candidate | Style | Pattern |
|----|-----------|-------|---------|
| Buildioo | c3 | Predictive Analytics · #EC4899 · Fredoka | Hero + Features + CTA |
| Prompio | c2 | Inclusive Design · #0D9488 · Baloo 2 | Horizontal Scroll Journey |

## 导航

- [[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- [[1_项目/h5-shell-pipeline/_sessions/索引-Buildioo]]
- [[1_项目/h5-shell-pipeline/_sessions/索引-Prompio]]
- [[2_领域/cursor-ios-batch-流水线/h5-skill-pages-canonical页面同质化-pitfalls-20260713]]
- [[2_领域/cursor-ios-batch-流水线/V3-skill准备阶段-pitfalls-20260709]] — §2 pages 路径（互补）
