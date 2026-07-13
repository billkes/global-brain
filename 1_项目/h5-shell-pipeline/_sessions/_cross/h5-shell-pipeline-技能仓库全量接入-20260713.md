# h5-shell-pipeline — 技能仓库全量接入（V3）

> 日期：2026-07-13  
> 仓库：`h5-shell-pipeline`  
> 关联计划：技能仓库全量接入（ui-ux-pro-max-skill → V3 单 Agent 流水线）

## 目标

将 `ui-ux-pro-max-skill` 从「仅生成 MASTER」升级为完整技能栈：

```
prepare.context → skill.design → skill.enrich → skill.adapt → skill.pages → skill.tokens
→ lock.dimensions → build.agent → plan.gate → dev.h5.gate → native.check
```

设计原则：**脚本做检索与结构化 brief，Agent 做扩写与实现**（不增加 Agent 调用次数）。

## 交付摘要

### 阶段 0 — 基础设施

| 模块 | 职责 |
|------|------|
| `skill_resolve.py` | `resolve_uupm_package_dir` / `resolve_subskill_dir` / `uupm.integrations` 开关 |
| `config.py` + `config.yaml.example` | `uupm_integrations`、`design_gemini_api_key` |
| `workspace.ensure_workspace_skills` | 兄弟 skill symlink（brand/design/design-system） |

### 阶段 1 — 核心补全

| 步骤 | 产物 |
|------|------|
| `skill.enrich` | `ux-checklist.md` · `icon-brief.md` · `h5-interface-brief.md` · `chart-brief.md`（条件） |
| `skill.pages` | `design-system/{slug}/pages/{page}.md`（canonical 9 路由）+ `sync_from_spec` |
| `skill.adapt` 增强 | `css-motion-brief.md` · `icon-sprite-manifest.json` · anti_style fallback |
| `skill_stack_brief` | `stack-h5-vanilla.md`（Tailwind → monolith CSS） |
| `skill_context` | `designerSeeds` · `native_stack_for_pack_type` |

### 阶段 2 — 兄弟 Skill

| 模块 | 产物 |
|------|------|
| `skill.tokens` | `design-tokens.json` / `.css` / `token-impl-block.md` |
| `skill_logo` | 可选 `resources/logo-brief.md`（需 `design.gemini_api_key`） |
| `skill_brand` | `brand-check.json`（WARN-only） |

### 阶段 3 — 门禁与 Prompt

| 模块 | 职责 |
|------|------|
| `dev.h5.gate` | `h5_bundle_gate` 全套 + `skill_ux_gate`（reduced-motion / font-size / focus） |
| `plan.gate` 扩展 | ux-checklist · pages≥5 · design-tokens.css · 视觉蓝图 enrich 引用 |
| `prompts.py` | `UX_CHECKLIST_BLOCK` · `PAGE_OVERRIDES_BLOCK` · `TOKEN_IMPL_BLOCK` 等 |

### 阶段 4 — 登记与测试

- `design_diversity` 扩展：`uxDomainsUsed` · `pageOverrideCount` · `iconLibrary` · `tokenHash`
- pytest：`test_skill_*` 共 96 passed / 1 skipped

## H5 图标桥接（本会话追加）

**问题**：技能仓库 `icons.csv` 面向 React/Phosphor（含 `Library` + `Import Code`），与《H5去风味规范》§8.5「内联 SVG sprite、禁第三方图标库、跨包不差异化」存在张力。

**解法**：

1. 新建 `skill_icons.py`：`normalize_icon_slug` · `h5_symbol_id` · `parse_icon_names_from_brief`
2. `skill.enrich` 在 `icon-brief.md` 末尾追加 **H5 Delivery Canon**（忽略 Import Code，symbolId = `{prefix}-mark-{slug}`）
3. `skill.adapt` 的 `icon-sprite-manifest.json` 输出 `symbols[].symbolId`（如 `eebun-mark-home`）

Buildioo 实测 prefix=`eebun`，生成 20 个 symbol ID。

## 风险与约束

- Prompt 膨胀：Agent 注入用「路径 + 摘要」，全文靠 Required Reading
- Node 依赖：`generate-tokens.cjs` 有 Python fallback
- Gemini Logo：默认关闭
- page overrides：canonical 预生成 + plan.gate 后 `sync_from_spec` 补全

## 验证

```bash
cd h5-shell-pipeline
export PYTHONPATH="${PWD}/scripts"
pytest scripts/batch/tests/ -q
# → 96 passed, 1 skipped
```

## 导航

- [[索引-流水线]]
- [[h5-icon-sprite与uupm-brief桥接-pitfalls-20260713]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
