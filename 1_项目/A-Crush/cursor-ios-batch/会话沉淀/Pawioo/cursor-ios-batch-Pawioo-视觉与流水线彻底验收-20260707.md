# Pawioo — 视觉与流水线彻底验收（六层 Gate）

**日期：** 2026-07-07  
**策略：** 最稳路径（文档冻结 → token → 功能 → 视觉分批 → 机读脚本 → audit-report 闭环）

## 完成层

| Gate | 内容 | 状态 |
|------|------|------|
| L0 | `视觉验收清单.md` + 蓝图 7 节 + 审计 extra-17~20 | ✅ |
| L1 | primaryContainer / section-card / chip-label / tab-inactive token | ✅ |
| L2 | pet save 默认 species/room、label 映射、export 单复数 | ✅ |
| L3 | Journal 空态无 rail、Household 横滑 hex、Reference depth、表单 section-card | ✅ |
| L4 | dark token 双块 + tab/chip 对比度 token | ✅ |
| L5 | A-Crush 4 机读脚本 + run_audit_signals 接入 | ✅ |
| L6 | audit-report extra-1~20 全覆盖；flutter analyze 0 | ✅ |

## 关键修复

- **F1** `U.editState` 与 `bindEditState` 统一；新宠默认 cat/living；save-pet fallback
- **F2** `labelForSpecies` / `labelForRoom` → Household 显示「Cat · Living」
- **F3** `pluralizePets` → Export「1 pet settling in」
- **18** Journal 空态 `.c-paaow-journal-empty`，无 A–Z rail
- **17** `.c-paaow-pet-scroll` + `.c-paaow-pet-hex`

## 机读复现

```bash
python3 cursor-ios-batch/scripts/a_side/audit_h5_dark_tokens.py cursor-ios-batch/output/Pawioo-Flutter/Pawioo
python3 cursor-ios-batch/scripts/a_side/audit_h5_hardcoded_hex.py cursor-ios-batch/output/Pawioo-Flutter/Pawioo
python3 cursor-ios-batch/scripts/a_side/audit_h5_visual_structure.py cursor-ios-batch/output/Pawioo-Flutter/Pawioo
python3 cursor-ios-batch/scripts/a_side/audit_h5_routes_reachable.py cursor-ios-batch/output/Pawioo-Flutter/Pawioo
cd cursor-ios-batch/output/Pawioo-Flutter/Pawioo && flutter analyze
```

## 已知限制

- L4 人工 smoke 矩阵（19×2×状态）需在真机/WebView 按 `视觉验收清单.md` §状态维度执行并截图归档
- Export 像素 diff ≤2% 需设备端 save 对比（extra-1 逻辑已 PASS，像素需 QA 补档）

## 下一包复用

- `视觉验收清单.md` 模板可克隆至下一 h5_shell 包
- 机读脚本已通用化（vault 路径约定）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
