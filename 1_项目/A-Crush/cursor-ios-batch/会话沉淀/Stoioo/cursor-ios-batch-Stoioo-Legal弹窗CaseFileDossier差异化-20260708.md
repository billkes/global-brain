# Stoioo — Legal 弹窗 Case File Dossier 布局与外观差异化（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `rvszp` · 承接 Naiioo 复盘后的 Stoioo 验收链。

## 背景

用户截图指出协议弹窗仍为批次通用「白底圆角文档卡」，与 Pawioo / 默认 Legal kit 同质。参照 Naiioo **Lacquer Docket** 经验，Stoioo 须在 **不破坏 Legal kit 合规结构** 前提下做 **布局 + 外观双差异化**，贴合剧本杀「案件档案」主题。

## 问题

| 项 | 表现 |
|----|------|
| 布局 | 仅 title + close + 段落流，无品牌信息架构 |
| 外观 | 圆角白卡，无深浅主题专用 token，无 Stoioo 案件感 |
| 合规风险 | 若退回 `LEGAL.replace(/\n/g,'<br>')` 或去掉 `formatLegalBody` 将 audit FAIL |

## 方案 — Case File Dossier

**不变量（audit 强制）**

- `formatLegalBody` + `renderLegal`
- `c-rvszp-legal-header` / `c-rvszp-legal-scroll` / `c-rvszp-legal-title`
- `width: min(90vw, 340px)` · `max-height: 85vh` · flex column
- scroll mask 渐变 · 禁 web 滚动条

**布局差异化**

| 区域 | 实现 |
|------|------|
| 左侧 rail | `.c-rvszp-legal-dossier-rail` 竖向渐变条 |
| 档案头 | kicker `STOIOO DOSSIER` + doc tag `PRIV-01` / `TERMS-01` |
| 主标题 | Privacy → `Private Case File`；Terms → `Player Terms File` |
| 副标题 | 原协议名 + `Scene Access · Adult Players · Local Records` |
| 章节 | CSS counter `01` `02`… + flex 行 |
| 正文 | `.c-rvszp-legal-para` 纸张层次卡片（左边线 + paper 底） |
| 关闭 | `.c-rvszp-legal-close--seal` 圆形 case seal，浮于 header 右上 |

**外观差异化**

- 卡片：`c-rvszp-legal-card--dossier` · 档案袋底 · 细边框 · 定位角标
- Token：`--rvszp-legal-dossier-*` · `:root` 浅色 + `@media (prefers-color-scheme: dark)` 各一套
- 遮罩仍用 `--rvszp-scrim`（不写死深色）

## 改动文件

| 文件 | 要点 |
|------|------|
| `assets/rvszp_vault/rvszp_entry.htm` | dossier CSS token + 样式；`renderLegal()` 档案头 markup |
| `本包视觉锁.json` | `welcomeSpec.legalModalStyle: "case-file-dossier"` |

## 与他包对照（勿照抄 layout）

| 包 | Legal 差异化范式 | 关键词 |
|----|------------------|--------|
| Naiioo | Lacquer Docket | Salon Ledger · 金色 rail |
| Stoioo | Case File Dossier | 剧本杀档案袋 · bid-green rail |

Welcome 区仍按本包视觉锁 `legalBlockStyle: glass-hud-card` + `ctaVariant: bid-green-pinned`，**不**采用 Naiioo Consent Pass。

## 验收

- [x] `verify_h5_legal_ui` → `[]`
- [x] `verify_h5_overlay_stack` → `[]`
- [ ] 模拟器：Welcome / Settings 打开 Legal；Light/Dark 切换 dossier token；seal 关闭正常

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-welcome-legal-ui差异化-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-legal-modal-ui-kit-20260707]] §包级品牌差异化
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-h5-shell启动体验与浅色Welcome-20260708]]（同会话链 P0/P1 修复）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
