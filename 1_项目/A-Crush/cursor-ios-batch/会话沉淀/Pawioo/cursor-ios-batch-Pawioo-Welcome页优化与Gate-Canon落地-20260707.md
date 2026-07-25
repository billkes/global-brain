# Pawioo · Welcome 页优化与 Welcome Gate Canon 流水线落地

> 日期：2026-07-07 · 活跃包 · `h5_shell` · 前缀 `paaow`

## 背景

Pawioo 欢迎页经模拟器验收：内容过少、合规文案 11px（`--font-micro`）、大块空白、checkbox 不可见、底部白条与 hero 脱节。用户追问：为何流水线产出仍需二次加工，且如何在保持差异化的前提下从流水线根治。

## Pawioo 包内改动（H5 vault）

| 项 | 文件 | 要点 |
|----|------|------|
| 内容与美化 | `paaow_render.js` `renderWelcome()` | 品牌 title/tagline、lead、≥3 trust bullets（Reference/Journal/Export）、legal glass-card |
| 字号 | `paaow_baseline.css` | 合规区 14px+；禁止 welcome-age/check 用 micro |
| Checkbox | `paaow_baseline.css` L0 reset | `appearance:none` 排除 checkbox/radio；welcome 自定义白底描边 + SVG 勾 |
| 布局 | `paaow_baseline.css` | hero body flex + legal card；pin 区渐变融入 hero |
| 蓝图 gold sample | `视觉蓝图.md` | §Welcome Gate Canon 表 + Per-screen §2 更新 |

验收：`audit_h5_welcome_canon.py` PASS。

## 根因结论（为何二次加工）

| 类型 | 说明 |
|------|------|
| Spec 缺口 | 蓝图 Anti-Patterns 要求 trust copy，Per-screen / 功能文档仅写 18+ + checkbox |
| Gate 缺口 | 验路由/结构，不验字号、trust 密度、checkbox 渲染 |
| 基线 bug | 全局 `input { appearance:none }` 清空 checkbox 原生样式 |
| Agent 优先级 | H5 Implementer Must-have 无 Welcome；19 屏中门闸被做成最小合规屏 |

改动前后架构相同（`c-paaow-hero-page`），差的是**内容填充 + token 误用 + CSS bug**，非路由/Bridge 重构。

## 流水线落地（Compliance Invariant + Differentiation Surface）

**固定（全包）：** 18+、Checkbox、禁用 CTA、Legal、`welcomeAccepted`、checkbox 可见、合规区 ≥14px。

**差异化（每包）：** `welcomeSpec.layoutVariant`（4 枚举）、trust 文案来自 Screen Inventory、deck 色形字、legal 容器形态。禁止 scheme 库抽奖。

### 已改仓库路径（A-Crush/cursor-ios-batch）

- Spec：`prompts/flutter/phase_pm_ui_plan.txt`、`phase_h5_implementer.txt` Must-have #9
- 文档：`docs/H5去风味规范.md`、`H5壳Flutter产品要求.md`、`H5壳Flutter交付自检清单.md`
- Gate：`scripts/batch/welcome_canon.py`、`pipeline_gates.py`（V2 章节 + welcomeSpec）
- Audit：`scripts/a_side/audit_h5_welcome_canon.py` → `a_side_checks.py` Phase 6
- 软警告：`h5_bundle_gate.py`
- 测试：`scripts/batch/tests/test_welcome_canon.py`（19 passed）
- 领域：`2_领域/cursor-ios-batch-流水线/welcome-gate-canon-20260707.md`
- 模板：`cursor-ios-batch-视觉蓝图深度模板-v2.md` §10 Welcome Gate Canon

### layoutVariant 枚举

`hero-top-card-legal` · `hero-split-trust` · `hero-minimal-pinned` · `hero-hex-brand`

## 下一批生效

1. Plan 产出 Welcome Gate Canon 表 + `本包视觉锁.json` `welcomeSpec`
2. H5 Implementer 按 Must-have #9 实现
3. Phase 6 `audit_h5_welcome_canon.py` 硬 fail

已有 Pawioo 已通过 audit，无需重跑 Plan。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/welcome-gate-canon-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-视觉蓝图深度模板-v2]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
