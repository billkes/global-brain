# Monthio · 视觉落地与 MASTER token 桥接（hukess-end）

> 包：Monthio · `h5_swift_shell` · 活跃于 `output/Monthio-Swift/`  
> 日期：2026-07-20

## 背景

用户反馈：ui-ux-pro-max 技能产出的设计好看，流水线落地 H5 很丑；纯 MASTER 预览「能看但仍像垃圾」。需追到根因并修复流水线，而非只 patch 单个包 CSS。

## 根因链（由浅到深）

| 层 | 现象 | 根因 |
|----|------|------|
| **落地** | 卡片透明、按钮丑 | `--{prefix}-card-bg` 未定义，组件引用 `var(--card-bg)` 回退 transparent |
| **中间层** | brief/token 与 MASTER 矛盾 | `skill.adapt` 二次 `pick_candidate` 选 c3（暗色 Bauhaus），`persist_design_system` 因 MASTER 已存在 skip → brief/token/kit 用 c3，MASTER 仍是 c1 |
| **Agent 输入** | 跟了具体 token 而非 MASTER | `impl-ui-input.md` / `token-impl-block.md` 写暗色；与 MASTER 浅色 navy 冲突 |
| **技能出厂** | MASTER 本身也只是「能看」 | `DesignSystemGenerator` = 5 域 CSV BM25 拼装，style/color/typography 无协调层 |

## 修复（已实现）

### 1. skill.adapt 对齐 MASTER（方案 A）

- `candidate_aligned_to_master()`：按 MASTER 色板匹配 candidates 并覆盖视觉字段
- `run_skill_adapt_step`：**不再** `pick_candidate`、**不再** re-persist MASTER
- Monthio 重生：`selected-candidate` → c1 / `#1E3A5F` / `#A16207` / Outfit

相关代码：`scripts/batch/skill_adapt.py`、`scripts/batch/uupm_design_system.py`  
前序会话：[[Monthio/2026-07-19-skill-adapt-对齐MASTER]]

### 2. theme token 桥接 MASTER 组件变量

- `build_theme_block` 增加 `--{prefix}-card-bg`（alias → card）
- `_master_shape_tokens()`：从 MASTER 注入 `--shadow-*` / `--space-*`（含前缀别名）
- 修正 `parse_master_shadows` key（`--shadow-md` 勿变成 `----shadow-md`）
- Monthio `global.css` 已 `sync_h5_global_theme`

相关代码：`scripts/batch/h5_theme_tokens.py`、`scripts/batch/uupm_design_system.py`

### 3. Monthio H5 运行时

- `TodayView.vue:76` `habits.filter is not a function`：`loadState` 浅合并导致 localStorage 中 `habits` 非数组 → `normalizeState()` 强制数组

路径：`output/Monthio-Swift/Monthio/h5/src/store/index.ts`

## 配色由谁决定（结论）

1. **色板真相源**：`design-system/*/MASTER.md`（skill.design 出厂）
2. **CSS 变量**：`h5_theme_tokens.sync_h5_global_theme` → `h5/src/styles/global.css` `--{prefix}-*`
3. **组件**：Agent 用 `var(--{prefix}-*)` + kit `c-{prefix}-*`；不应再手编 hex
4. **页面 override**：`design-system/*/pages/*.md` 覆盖 MASTER（README 层级检索）

## README.zh.md 用法是否正确

| 环节 | 是否正确 | 说明 |
|------|----------|------|
| `skill.design` 调 `DesignSystemGenerator` + `--persist` | ✅ | MASTER / candidates / stack 生成符合文档 |
| 层级检索 MASTER + pages | ⚠️ Agent prompt 有索引，但 kit 命名空间与 MASTER Component Specs 未 1:1 | Agent 跟 kit 变量名，不复制 MASTER `.card` CSS |
| `--design-system --persist` 单包人工流程 | ✅ | 流水线等价于自动化该步骤 |
| 技能「AI 生成完整 UI」 | ❌ 流水线未走 Agent 设计阶段 | 仅 token + skeleton；视觉由 Implementer Agent 写 Vue |

**结论**：技能仓库调用方式正确；丑的根因在 **skill.adapt 二次选色** + **token 命名桥接缺失**（card-bg / shadow / space），非 search.py 用法错误。

## 验证

- `pytest test_candidate_aligned_to_master.py test_h5_theme_tokens.py` 通过
- Monthio `design-brief.md` 无 Bauhaus / `#020617`
- `global.css` 含 `--rwwhw-card-bg`、`--shadow-md`、`--rwwhw-shadow-md`

## 待办（未在本会话完成）

- H5 Implementer 阶段重跑，Vue 层全面跟 MASTER 组件 spec
- 考虑 `generator.generate` 后增加 LLM/规则 **视觉协调层**（跨 style/color/typography）
- ambient 背景（橙粉渐变 + 网格）仍来自 kit/ambient brief，非 MASTER 色板 — 可单独收敛

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Monthio]]
- 跨项目 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-MASTER-adapt-token桥接-pitfalls-20260720]]
