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

## 导航

- 上行：[[h5-legal-md-sync-20260707]]
- 上行：[[MOC-cursor-ios-batch-流水线]]
