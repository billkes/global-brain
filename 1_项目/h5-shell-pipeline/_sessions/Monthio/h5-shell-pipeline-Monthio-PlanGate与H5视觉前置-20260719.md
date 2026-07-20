# h5-shell-pipeline · Monthio · Plan Gate 与 H5 视觉前置

> 会话日期：2026-07-19  
> 活跃包：Monthio（TEST-0717 · `h5_swift_shell`）

## 背景

Monthio `--force` 跑包后在 plan.gate 硬失败；修复 Legal MD gate 后 H5 dev 出现 PostCSS `@import` 报错，kit 样式未加载；Welcome / Tab1 实现草率，缺少创意与高级感。

## 结论摘要

| 问题 | 根因 | 修复策略 |
|------|------|----------|
| plan.gate Legal 硬拒 | Agent 写 `eighteen plus` / `twenty-four hours`，gate 只认字面 `18+` / `24 hours` | 放宽 `h5_legal_md_gate.py` + prompt 强调字面短语（已提交） |
| kit 样式未生效 | `@import` 写在 `:root` 之后，PostCSS 忽略 | `h5_theme_tokens.normalize_css_imports` 自动归位 |
| Welcome/Tab1 草率 | 规范在 `pages/*.md` 但 Agent 路径索引优先、规范后读 | **前置** prompt + `agent-spec-index` 内联 Scene Brief；gate 不加重炫酷度拒收 |

## 1. plan.gate · Legal MD

**现象：**

```
MD/privacy: missing 18+ age rating
MD/terms: missing 18+ age rating
MD: missing global phrase '24 hours'
```

**根因：** 字面匹配 vs 英文单词写法。

**改动：** `h5_legal_md_gate.py` 接受 `eighteen` / `twenty-four hours`；`phase_agent_plan_spec.txt` 增加 gate 字面短语说明。

## 2. H5 · `@import` 与 kit.css

**现象：** Vite 控制台 `@import must precede all other statements`；按钮/面板像没套样式库。

**根因：** `global.css` 第 135 行 `@import` 位于 THEME `:root` 块之后 → `kit.css` 未加载。

**改动：**

- `normalize_css_imports()` 抽取并置顶所有 `@import`
- `_verify_css_import_order()` UX Gate 兜底
- Monthio 包内 `global.css` 已手动归位

## 3. Welcome / Tab1 视觉深度（前置硬规则）

**现象：** Welcome 仅 `Welcome to Monthio` + 4 步纯文字；Tab1 为 generic panel + 空态 CTA。

**策略：** 约束写在 Agent **开工前**，不做 gate 后置「炫酷度」拒收。

**改动落点：**

| 层 | 文件 |
|----|------|
| Prompt 最前 | `prompts/h5_shell/phase_h5_implementer.txt` — `### Visual Depth — Welcome + Tab1` 在 Required Reading 之前 |
| 索引最前 | `scripts/batch/agent_spec_index.py` — h5 阶段 `agent-spec-index.md` 顶部内联 Scene Brief |
| 摘要抽取 | `scripts/batch/h5_page_prompts.py` — 从 welcome/hub.md 抽 Hard constraints / Required / Avoid |
| 生成规范 | `page_scene_spec.py` + `skill_pages.py` — hero 密度、空态骨架、禁止 sole Welcome to X |
| 清单 | `docs/H5壳H5实现检查清单.md` — 新增「Welcome + Tab1 视觉深度」节 |

**刻意不做：** 不加重 `welcome_canon.py` 做炫酷度 gate。

**后续：** 现有 Monthio Vue 不会自动变好看；需重跑 `agent.h5` 或手改 UI。

## Git 提交（h5-shell-pipeline）

1. `fix(h5): 修复 global.css 的 @import 顺序，确保 kit 样式生效`
2. `feat(h5): Welcome/Tab1 前置视觉深度约束，内联 Scene Brief 到 Agent`
3. `chore(registry): 同步 Monthio TEST-0717 批次运行与 contentpack 登记`

## 验证

- `test_h5_legal_md_gate` / `test_h5_theme_tokens` / `test_h5_page_scaffold` / `test_prompt_templates` 通过
- Monthio `skill-input/agent-spec-index.md` 已含 Front-loaded Welcome/Tab1 段

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Monthio]]
- 专题：[[Monthio/2026-07-19-Welcome-Tab1前置视觉深度]]
