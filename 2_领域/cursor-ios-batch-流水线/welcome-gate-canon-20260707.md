# Welcome Gate Canon — 流水线优化

> 根因：合规 gate 验骨架，不验品牌/trust/字号/checkbox 渲染；Plan spec 粒度不一致。  
> 案例：Pawioo Welcome 二次加工（2026-07-07）。

## 设计原则

**Compliance Invariant + Differentiation Surface**

- **固定（全包）：** 18+、Checkbox、禁用 CTA、Legal 链接、`welcomeAccepted`、checkbox 可见、合规区 ≥14px
- **差异化（每包）：** `welcomeSpec.layoutVariant`、trust 文案（来自 Screen Inventory）、deck 色形字、legal 容器形态

禁止 `ios-welcome-page-schemes.md` scheme 库；允许 canon 枚举内按 designer deck 选型。

## 落盘清单

| 层 | 文件 | 改动 |
|----|------|------|
| Spec | `global-brain/.../cursor-ios-batch-视觉蓝图深度模板-v2.md` §10 Welcome Gate Canon | Plan 必填槽位表 + welcomeSpec |
| Spec | `prompts/flutter/phase_pm_ui_plan.txt` | Deliverable 2/4 引用 canon |
| Implement | `prompts/flutter/phase_h5_implementer.txt` | Must-have #9 |
| 基线 | `docs/H5去风味规范.md` §3 | checkbox 排除 appearance:none |
| 产品 | `docs/H5壳Flutter产品要求.md` §9 | canon 说明 |
| 自检 | `docs/H5壳Flutter交付自检清单.md` | audit_h5_welcome_canon |
| Gate | `scripts/batch/welcome_canon.py` | Plan + H5 校验逻辑 |
| Gate | `scripts/batch/pipeline_gates.py` | V2 章节 + welcomeSpec |
| Gate | `scripts/a_side/audit_h5_welcome_canon.py` | Phase 6 硬审计 |
| Gate | `scripts/batch/a_side_checks.py` | 注册 audit |
| Gate | `scripts/batch/h5_bundle_gate.py` | 软警告 |

## layoutVariant 枚举

- `hero-top-card-legal` — 上图下文 + legal 卡片
- `hero-split-trust` — 分栏 trust
- `hero-minimal-pinned` — 短 hero + 大字号品牌
- `hero-hex-brand` — hex 品牌区（shapeLanguage=hex）

## 验收

- Plan gate：`视觉蓝图 Welcome Gate Canon` + `本包视觉锁 welcomeSpec`
- Phase 6：`audit_h5_welcome_canon.py` PASS
- H5 Gate：welcome canon 软警告（不阻断）

## 复盘 fix 勿照抄他包 layout（h5_shell · 20260708）

| 项 | 说明 |
|----|------|
| **现象** | 防范他包踩坑时整段抄 Welcome/Store CSS（如 flex 底栏 CTA），与本包 `welcomeSpec.layoutVariant` / `ctaVariant` 冲突 |
| **根因** | 混淆「机制可复用」与「表达层须差异化」；未先读 `本包视觉锁.json` |
| **修复** | 只复用 Native inset 注入、boot 时序、Bridge 契约；布局/CTA/legal 形态按本包 `welcomeSpec` 实现（例：Stoioo `hero-hex-brand` + `bid-green-pinned` ≠ Naiioo Consent Pass） |
| **案例** | Naiioo Consent Pass + flex CTA（0708）· Stoioo 纠正为 hex + fixed pinned（0708） |

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[h5-hash-router-tab-nav-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Welcome页优化与Gate-Canon落地-20260707]] — Pawioo gold sample 会话
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-复盘fix勿照抄他包-20260708]]
