# Monthio · uupm 检索 query 修复 · 背景设计能力边界 · H5 落地差距

> 日期：2026-07-19～20 · 包：Monthio（B0717-03 · h5_swift_shell）· 代码仓：`h5-shell-pipeline`

## 背景

对照 `ui-ux-pro-max-skill/README.md` 审查流水线调用 uupm 的方式；修复 BM25 query 误用；Monthio 局部重跑验证；尝试同步 H5 业务层；澄清「背景怎么设计」与「出图」边界。

## 1. uupm query 长度与合理性

### 改动前

| 部分 | Monthio 实测 |
|------|-------------|
| 基础 `searchQuery` | ~100 字（含中文 CSV 回显） |
| `avoid_query_suffix` 拼接 | +2783 字（registry 历史 Theme blob） |
| **skill.enrich 主 query** | **2883 字** |

与 README 示例（`"beauty spa wellness"` / `"SaaS dashboard"` 等 **短英文关键词**）严重偏离。BM25 词权重被历史包噪声稀释。

### 代码修复（已合入 `h5-shell-pipeline`）

| 文件 | 变更 |
|------|------|
| `design_diversity.py` | `theme_search_query_from_row` 仅 `{name} mobile app` + 英文 scene hints；token 去重；扩展 track/场景 hint 表 |
| `uupm_design_system.py` | `design_query_from_context` **不再** 拼接 `avoid_query_suffix`；有 `row` 时始终走 `theme_search_query_from_row` |
| `skill_enrich.py` | `enrich_domain_query()` 按 domain 追加短 hint；`enrich-meta.json` 增 `domainQueries` |
| `skill_context.py` | 删除 `avoid_query_suffix`（防撞改由 registry similarity + `anti-collision-context.json`） |

### 改动后（Monthio 重跑）

| 指标 | 前 | 后 |
|------|----|----|
| enrich 主 query | 2883 | **211** |
| 含中文 | 是 | **否** |
| Candidate category | Mood Tracker | **Habit Tracker** |
| style-brief #1 | Feature-Rich Showcase | **Heat Map & Heatmap Style** |

防撞信息**仍**在 `anti-collision-context.json` 供 Agent / similarity，**不**进入 uupm 搜索文本。

## 2. 局部重跑与 MASTER 刷新

已跑：`prepare.context` → `skill.design` → `skill.enrich`（Monthio）。

- `candidates.json` / enrich brief 已按新 query 更新。
- `persist_design_system` 默认 `force=False`，**已有 MASTER 不会覆盖**；需 `--force` 或删 MASTER 后重跑，或手动 `persist_design_system(..., force=True)`。
- 验证时 force 刷新 MASTER：`Habit Tracker` · `#D97706` · Fira Sans/Code。

备份：`output/Monthio-Swift/Monthio/_skill_compare_before/`。

## 3. H5 业务层同步（未完成对齐）

执行：`skill.adapt` → `skill.tokens` → `sync_h5_global_theme` → `npm run build:deploy`，并手改 habit 色板 / 年视图热力 / 字体。

| 层 | 结论 |
|----|------|
| `_preview/monthio-tab1-preview.html` | **对味**（用户确认） |
| `h5/` runtime + `rwwhw_entry.htm` | **与静态 preview 差很多**（用户确认） |

**待查方向（未在本会话闭环）**：

- `global.css` 中 `@import` 顺序 / PostCSS 警告
- `persist_design_system` skip 导致 MASTER 与 `selected-candidate` 时间线不一致
- H5 `ambient.css` 分层 vs preview 构建路径不一致
- localStorage 旧 habit 色未刷新

## 4. 背景「怎么设计」— uupm 能力边界（不含出图）

用户明确：**不关心 AI/图库出图**，只问背景设计规则能否检索。

### uupm Basic 能查

| Domain | 背景设计相关内容 |
|--------|------------------|
| `style` | gradient mesh、glass、aurora、parallax、heatmap 等 **CSS 关键词与实现要点** |
| `landing` | hero 全屏背景策略（gradient vs overlay、对比度） |
| `color` | background / muted 色板 |
| `gsap` | 背景动效 tier |
| `ux` | 背景上对比度、图片 perf（非选图） |

**无**独立 `background` domain；**无**背景图 URL / 素材库。

### H5 流水线承接

```
uupm style/landing/color
  → MASTER + style keywords
  → ambient_canvas.py（motif：mesh / heatmap grid / journey lane…）
  → skill-adapt/ambient-canvas-brief.md
  → global.css --{prefix}-ambient-* + ambient.css 分层
```

与 [[2_领域/cursor-ios-batch-流水线/h5-design-anti-saas与ambient-canvas-pitfalls-20260713]] 同链；本次 query 修复让 style 检索更贴近产品（如 Habit Tracker / Heat Map）。

## 5. 关联 prior 会话

- [[Monthio/2026-07-19-skill-adapt-对齐MASTER]] — adapt 禁止二次选色；本次 MASTER 已换 candidate 色系，需再跑 adapt+tokens 并解决 H5/preview 分叉。
- [[Monthio/2026-07-19-Welcome-Tab1前置视觉深度]] — Tab1 静态 preview 管线。

## 6. 后续建议

1. `skill.design` 在 query/候选变化时 **force 刷新 MASTER** 或写 gate 检测 MASTER/candidates 不一致。
2. `_ensure_google_fonts_import`：已有 Outfit `@import` 时不升级 Fira — 换字体需先清旧 import。
3. 背景设计：可在 `skill.enrich` 增 `style`+`landing` 专向 query 写入 `ambient-canvas-brief` 补充段（仍 CSS，不出图）。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Monthio]]
