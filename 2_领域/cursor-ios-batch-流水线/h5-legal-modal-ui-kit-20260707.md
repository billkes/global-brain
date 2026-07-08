# h5_shell Legal Modal UI Kit

> Pawioo 验证通过的 Modal Interior 实现；流水线 audit-5c 强制项。

## 与 br-dump 前后对比

| | br-dump（旧） | kit（现） |
|---|--------------|-----------|
| 结构 | 单 div + `<br>` | header + scroll + section/para |
| 宽度 | 300px | min(90vw, 340px) |
| 滚动提示 | 无 / web 滚动条 | mask 渐变（无滚动条） |
| 审计 | 无 | `audit_h5_legal_ui.py` |

## 引用

- Kit 片段：`A-Crush/cursor-ios-batch/data/static/h5_legal_kit/`
- 规范：`A-Crush/cursor-ios-batch/docs/H5壳Legal弹层规范.md`
- Canonical：`output/Pawioo-Flutter/Pawioo/assets/paaow_vault/`

## L1 包级铁律（第 5 条）

h5_shell 包在 scaffold 阶段由 `cursor_rules.py` 写入 `.cursor/rules/h5-vault-compliance.mdc`（`alwaysApply: true`），与 architecture / dimension-boundary / package-naming / programming-style 并列。

| 层级 | 文件 | 受众 |
|------|------|------|
| L1 包级 | `h5-vault-compliance.mdc` | Cursor Agent 改 vault / legal 时强制 |
| L2 批次 | `cib-h5-legal-vault.mdc` | 改 kit / sync / audit 脚本时强制 |
| L3 审计 | audit-5b / audit-5c | CI / 流水线 gate |

触发：`packType=h5_shell` 或 CSV `pack_type`；`row is None` 时仍可读 `本包登记信息.json` 写第 5 铁律。

## 包级品牌差异化（≥2 包验证）

在 kit 不变量之上，各包 **禁止** 共用默认白卡外观；须按 `本包视觉锁.json` 落地独立范式：

| 包 | 修饰类 / 视觉锁字段 | 布局要点 | 主题关键词 |
|----|---------------------|----------|------------|
| Naiioo | `c-zsnar-legal-card--docket` · `lacquer-consent-pass` | 金色 rail · kicker · 章节竖线 · 圆形 close | Salon Ledger |
| Stoioo | `c-rvszp-legal-card--dossier` · `legalModalStyle: case-file-dossier` | 档案 rail · doc tag · 章节编号 · seal close | Case File / 剧本杀 |

**铁则**

- 正文仍走 `formatLegalBody` + `{prefix}_legal_bundled.js`，不改协议源
- 深浅主题各一套 `--{prefix}-legal-*` token，遮罩用 `--{prefix}-scrim`
- Welcome legal 区与 Legal overlay **可不同范式**（如 Stoioo：glass-hud-card + dossier modal）

案例：[[1_项目/A-Crush/cursor-ios-batch/_sessions/Naiioo/cursor-ios-batch-Naiioo-welcome-legal-ui差异化-20260708]] · [[1_项目/A-Crush/cursor-ios-batch/_sessions/Stoioo/cursor-ios-batch-Stoioo-Legal弹窗CaseFileDossier差异化-20260708]]

## 导航

- 上行：[[h5-legal-md-sync-20260707]]
- 上行：[[MOC-cursor-ios-batch-流水线]]
