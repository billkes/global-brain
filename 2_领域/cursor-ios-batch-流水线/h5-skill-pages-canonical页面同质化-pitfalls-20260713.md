# h5-shell-pipeline skill.pages canonical 页面同质化 pitfalls（20260713）

> **跨包共性**：凡 `h5_shell` / `h5_swift_shell` / `h5_oc_shell` 走 `CANONICAL_H5_PAGES` 的批次均适用。

## 1. uupm 通用 landing 检索无法区分 H5 壳 9 页

**现象**：`design-system/<slug>/pages/*.md` 9 文件内容几乎相同，仅 `# {Page} Page Overrides` 标题不同；跨包也仅 PROJECT 名与少量 layout 数值差异。

**根因**：

- `skill.pages` 每页调用 `persist_design_system(candidate, page, workspace, page_query)`
- `page_query = base_query + "{page} screen"`，而 `base_query` 为整段 `searchQuery`（主题/受众/场景），页面名权重极低
- uupm `_detect_page_type` 子串匹配被主题词污染（如 `shopping` → `shop` → 全页 **Product Detail**）
- `_generate_intelligent_overrides` 对同一长 query 返回相同 landing CSV Sections

**修复（2026-07-13）**：

- H5 canonical 9 页改由 `skill_pages.H5_PAGE_SPECS` + `_format_h5_page_override_md` 本地生成
- `_persist_pages(..., h5_canonical=True)`：仅 MASTER 仍调 uupm
- 每页注入 Product Context + Design System Anchors（来自 context.json / selected-candidate.json）

**勿回退**：不要把 canonical 页面再交给 uupm `format_page_override_md` 除非先隔离 `page_query`（去掉长 base_query）。

## 2. 差异化主战场是 MASTER，不是 pages

**事实**：`skill.design` + `skill.adapt` 锁定的颜色/字体/pattern 写在 `MASTER.md`；`pages/*.md` 职责是**相对 Master 的页面级偏差**（splash 无 Tab、plaza 隐藏入口等）。

**排查顺序**：先 diff `MASTER.md`，再 diff `pages/*.md`；若仅后者相同而前者不同，多半是 §1 未修复或产包未重跑 `skill.pages`。

## 3. 产包刷新

**事实**：修复流水线代码后，已有 `output/<App>/` 不会自动更新 pages；须重跑 `skill.pages` 或整包 pipeline 该阶段。

## 4. 与 V3-skill准备阶段 §2 的关系

- §2（20260709）：Agent 查找路径须含 `<slug>/pages/` — **路径问题**
- 本文：**内容同质化问题** — 互补，不替代

## 导航

- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-skill-pages-H5页面差异化-20260713]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[2_领域/cursor-ios-batch-流水线/V3-skill准备阶段-pitfalls-20260709]]
