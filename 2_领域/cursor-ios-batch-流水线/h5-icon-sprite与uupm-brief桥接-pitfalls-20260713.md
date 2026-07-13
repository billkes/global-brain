# H5 图标 sprite 与 uupm icon-brief 桥接 pitfalls

> 适用：`h5-shell-pipeline` V3 · `ui-ux-pro-max-skill` icons 域  
> 日期：2026-07-13

## 现象

技能仓库 `skill.enrich` 生成的 `icon-brief.md` 含 Phosphor `Import Code`；Agent 可能误引 CDN/npm 图标库，触发《H5去风味规范》§8.5 与 `h5_bundle_gate` 告警。

## 根因

| 层 | 技能仓库语义 | H5 kit 约束 |
|----|-------------|-------------|
| 选型 | `icons.csv` → Library + React import | 仅语义参考 |
| 交付 | 通用 UI 栈 | entry 内联 `<symbol>`，`{prefix}-mark-*` |
| 差异化 | 可按主题检索图标 | **跨包图标风格统一，不抽卡** |

## 修复（已实现）

1. **`skill_icons.py`**：`house→home` 等别名 · `h5_symbol_id(prefix, slug)`
2. **`icon-brief.md`** 末尾追加 H5 Delivery Canon（禁止 Library/Import Code）
3. **`icon-sprite-manifest.json`** 输出解析后的 `symbolId` 列表
4. **`skill_adapt`** 只解析 `**Icon Name:**` 行，不读 Category

## 检查清单

- [ ] `skill.enrich` 产物含 H5 Delivery Canon 段
- [ ] manifest 中 `symbolId` 与 `本包代码组合.json` 的 `dartCodePrefix` 一致
- [ ] entry.htm 无 `phosphor` / `lucide` / `iconfont` 字符串
- [ ] `h5_bundle_gate` inline sprite symbol 数 ≥ 门槛

## 导航

- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-技能仓库全量接入-20260713]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
