# h5_shell 试点后流水线修复（Pawioo 20260707）

## 背景
Pawioo 首包 h5_shell 全流程 49m 跑通；审计 65% 耗时、Assets 0/0、H5 Gate 误报、图标未落地。

## 已落地修复

| # | 改动 | 文件 |
|---|------|------|
| 1 | h5_shell 自动跳过 audit-8/9/10 + form-typography 类 audit-extra；pipeline 写 PASS N/A | `audit_checks.py`, `pipeline.py` |
| 2 | H5 Gate：inline `<style>` ≥200 字符视为 polish；禁 iconfont 等软警告 | `h5_bundle_gate.py` |
| 3 | PM/H5 prompt：资源计划 Flutter slot≤1、SVG sprite 清单、5 项质量前置 | `phase_h5_shell_block.txt`, `phase_h5_implementer.txt`, `phase_h5_assets_block.txt` |
| 4 | 脑库：PASS 无新结论时 **不写** placeholder | `_global_brain_block.txt`, `phase_auditor.txt` |
| 5 | uupm icons.csv Style Config → iconStyle 抽卡（+4 preset） | `uupm_deck_sync.py` |
| 6 | 文档 §8.5 H5 图标资源命名红线 | `H5去风味规范.md` |

## 预期收益
- Auditor 少跑 3–4 项 Agent（约 10–15min/包）
- Assets 不再因 Flutter 业务 slot 空转
- 下一包 H5 应自带 icon sprite + 少一轮 audit-extra 修复

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- 相关：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]] · [[2_领域/cursor-ios-batch-流水线/h5-shell-试点后流水线修复-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
