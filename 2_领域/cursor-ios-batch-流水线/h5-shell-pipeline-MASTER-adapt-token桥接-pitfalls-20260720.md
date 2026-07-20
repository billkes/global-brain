# H5 壳包 · MASTER / skill.adapt / theme token 桥接 pitfalls

> 适用：`h5-shell-pipeline` V3 · `ui-ux-pro-max-skill` · 所有 `h5_*_shell` 包  
> 日期：2026-07-20 · Monthio 确诊 · 与 Rolioo/Meowio preview.tabs 主题漂移同类

## 现象

- 技能 `MASTER.md` / preview 好看，落地 H5 丑（暗色 Bauhaus、硬阴影、卡片透明）
- Agent brief 与 MASTER 色板不一致（如 MASTER `#1E3A5F`，brief 写 `#0F172A` + Playfair）
- 组件 `background: var(--{prefix}-card-bg)` 无效，卡片透出 ambient 网格

## 根因

| # | 层 | 说明 |
|---|-----|------|
| 1 | **skill.adapt 二次选色** | `pick_candidate` 选 c3，但 `persist_design_system(..., force=False)` 跳过已存在 MASTER → 中间产物与 MASTER 分叉 |
| 2 | **token 命名不一致** | theme 写 `--{p}-card`，kit/Agent 引用 `--{p}-card-bg` |
| 3 | **MASTER 组件 spec 未桥接** | MASTER 用 `--shadow-md` / `--space-md`；流水线仅写 `--{p}-shadow-sm` 等，Agent CSS 取不到值 |
| 4 | **（深层）** | `DesignSystemGenerator` 为 CSV 检索拼装，非协调设计引擎 |

## 修复（canonical）

1. **`candidate_aligned_to_master()`** — adapt 产物从 MASTER 派生，禁止二次 `pick_candidate`
2. **`build_theme_block`** — 输出 `--{prefix}-card-bg: {card}`
3. **`_master_shape_tokens()`** — MASTER shadow/spacing → `:root`（含 `--shadow-md` 与 `--{prefix}-shadow-md`）
4. **`parse_master_shadows`** — token 名 `--shadow-md` → key `shadow_md`（勿双横线）
5. Agent 读 **`MASTER.md` + pages override**，token 只作 `--{prefix}-*` 别名

## 检查清单

- [ ] `skill-adapt/design-brief.md` 的 primary/accent 与 `MASTER.md` Color Palette 一致
- [ ] `selected-candidate.json` 与 MASTER 同色板（非另一 dial 候选）
- [ ] `global.css` 存在 `--{prefix}-card-bg` 且非空
- [ ] `global.css` 存在 `--shadow-md` 或 `--{prefix}-shadow-md`（若 kit 引用）
- [ ] 无 `----shadow-*` 错误变量名
- [ ] `impl-ui-input.md` 与 MASTER 无矛盾 Visual Identity 段

## 导航

- [[1_项目/h5-shell-pipeline/_sessions/Monthio/h5-shell-pipeline-Monthio-视觉落地与MASTER-token桥接-20260720]]
- [[1_项目/h5-shell-pipeline/_sessions/Monthio/2026-07-19-skill-adapt-对齐MASTER]]
- [[2_领域/cursor-ios-batch-流水线/h5-icon-sprite与uupm-brief桥接-pitfalls-20260713]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
