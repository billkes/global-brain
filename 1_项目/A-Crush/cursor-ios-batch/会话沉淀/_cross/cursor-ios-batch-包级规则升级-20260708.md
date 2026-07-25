# cursor-ios-batch 包级 Cursor 规则升级会话（20260708）

> 跨包流水线：component_kit 之后补齐产包后 Agent 仍须遵守的 alwaysApply 规则。

## 背景

原 4 条 `.cursor/rules` 只管四维防关联；component_kit + V2 视觉 canon + H5 去风味仅在 Prompt/Gate，产包后美化易冲掉 L0 reset（Pawioo 类回归）。

## 规则矩阵（已落地）

| 包类型 | 条数 | 文件 |
|--------|------|------|
| tool/content/video | **6** | iron-1..4 + `component-kit.mdc` + `visual-canon.mdc` |
| h5_shell | **7** | iron-1..5 + `h5-vault-compliance.mdc` + `h5-deflavor.mdc` |

## 新增 3 条规则文件

1. **component-kit.mdc**（iron-5）— baseline → Selection → 逐 id md
2. **visual-canon.mdc**（iron-6）— overlayTokens / formFieldSpec / exportCards / welcomeSpec（skip h5_shell）
3. **h5-deflavor.mdc**（iron-7）— L0 去风味 + 美化禁区；globs 覆盖 vault CSS/JS

`h5-vault-compliance.mdc` 收窄为 Legal + overlay 专项；全局去风味迁 iron-7。

## 仓库改动

| 区域 | 路径 |
|------|------|
| 规则生成 | `scripts/batch/cursor_rules.py` → `write_flutter_cursor_rules` |
| iron 扩展 | `audit_checks.py` iron-5/6/7 |
| 去风味审计 | `h5_deflavor_audit.py` · `a_side/audit_h5_deflavor_baseline.py` |
| Gate | `pipeline_gates.py` · `h5_bundle_gate.py` |
| 文档 | `docs/rules/项目结构规则.md` · `H5壳Flutter交付自检清单.md` |

## Git 提交（本对话 4 commits）

- `92e9975` component-kit + visual-canon
- `b7d94bf` h5-deflavor iron-7
- `ecfffb6` iron 硬骨 + Gate
- `797cf7e` Prompt + 文档

## 与 component_kit 关系

```text
component_kit（知识库 + Gate + Prompt）
  → 包级规则（alwaysApply .mdc，产包后仍约束）
  → S6 批次首跑（未在本对话执行）
```

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-包级规则]]
- [[2_领域/cursor-ios-batch-流水线/包级规则升级规范-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-component-kit-流水线-20260708]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
