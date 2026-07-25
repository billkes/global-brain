# Paiooi audit-12 placeholders 替换

**日期**: 2026-07-04 · **包**: Paiooi (87-0703-0705)

## 症状

- 5 张 live PNG 同 MD5 `40b8140c…`（237 B uniform PLACEHOLDER）
- audit-11 已对齐路径（disk=5 referenced=5），但占位图属 audit-12 范围

## 操作

1. **Agent GenerateImage ×4**：grain · pattern_geo · export_frame · recap_frame → `install_generated.py --force`
2. **Splash gradient-only**：`PiaiiSplashiiLayer` 改 `LinearGradient` 徽标底；删 splash PNG；移除 `piaiiSplashiiScrimPath`；manifest `skipped: true`
3. live entries 4 张，均 ≥5120B、MD5 各异

## 结果

| 指标 | 修复前 | 修复后 |
|------|--------|--------|
| uniform PLACEHOLDER | 5（同 MD5） | **0** |
| live PNG | 5×237 B | **4**（598K–1.5M） |
| splash | 占位 PNG | **gradient-only** |
| `audit_placeholders.py` | exit 1 | **exit 0** |
| `audit_assets.py` | exit 0 | **exit 0** |

## 结论

audit-11 path 对齐通过后，须单独跑 audit-12：phase9 / assets 脚本不验 uniform MD5；splash 可合法跳过 PNG（gradient-only + manifest skipped）。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Paiooi]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
