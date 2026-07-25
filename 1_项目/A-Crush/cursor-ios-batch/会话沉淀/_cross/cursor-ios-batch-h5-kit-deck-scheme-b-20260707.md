# H5 Kit 十一维抽卡 + h5VaultPattern — 流水线落地

> 日期：20260707 · 跨项目 · `h5_shell` 纯血 H5 差异化

## 结论

1. **Flutter `状态管理` / `架构模式` 保留**，但仅约束壳（WebView + Bridge，≤5 dart）；H5 业务用独立抽卡列。
2. **Kit 8 维**（组件词根/CSS 命名法/DOM/JS/存储/动效）+ **H5 arch 3 维**（`h5StateModel` / `h5RouterPattern` / `h5ScreenPattern`）= **task.csv 11 列**，ledger sha 去重。
3. **`h5VaultPattern`** 由编程人设 dim-7 `assetLayout` 派生（非 CSV 架构模式）；日本人 → 通常 `h5_modular_full`。
4. **Pawioo 已重抽**（49 列 CSV）：Utility-first kit + `per-screen-scope` + `hash-router` + `functional-render`。

## 动机

- Pawioo 首跑：vault 单文件、H5 Gate 误报、P4 无 vault 图、跨包 kit 同源风险。
- 用户要求：**每包独立 H5 微组件库**（非换 prefix 的同骨架）；Flutter 四维对 H5 业务作用细微，需 H5 侧等价约束。

## 代码落点（A-Crush）

| 模块 | 路径 |
|------|------|
| 牌池 | `data/decks/h5-kit-deck.json` v2（11 维） |
| 兼容 | `data/decks/h5-kit-compat-matrix.json` v2 |
| 抽卡 | `scripts/batch/h5_kit_deck.py` |
| Schema | `scripts/batch/task_schema.py` → `H5_KIT_COLUMNS` |
| Gate | `scripts/batch/h5_bundle_gate.py`（kit + arch 软警告） |
| Vault 拓扑 | `scripts/batch/programming_layout.py` → `resolve_h5_vault_layout()` |
| Prompt | `prompts/flutter/phase_h5_kit_block.txt` |
| 文档 | `docs/H5去风味规范.md` §1.5–§1.10 · `docs/H5壳Flutter产品要求.md` §5.5 |

## Pawioo kit 抽卡快照

```
kitAtomSet: tap/type/mark/cell/bar/veil
kitCssMethodology: Utility-first
kitAtomGranularity: atomic-heavy-30
kitDomShape: label-span-inner
kitJsPattern: vanilla-delegation
kitJsNamespace: {Prefix}.ui.*
kitStorageAdapter: raw-localStorage
kitMotionApproach: no-motion
h5StateModel: per-screen-scope
h5RouterPattern: hash-router
h5ScreenPattern: functional-render
```

## 产包四阶段（h5_shell 速记）

1. **PM+UI+Plan** — 功能/视觉/审计/资源 + `kitDeckSelections`（11 列）
2. **Programmer** — Shell Agent → analyze → **H5 Implementer** → H5 Gate 软警告
3. **Auditor** — 跳过 Flutter TextField 类；推荐 kit/arch audit-extra
4. **Assets** — H5 vault PNG + 禁 AppIcon

重跑：`./run.sh --name Pawioo --skip-images`

## 兼容矩阵要点

- `Utility-first` → 必 `atomic-heavy-30`
- `tiny-reactive-proxy` → 必 `proxy-auto-persist`
- `observable-signals` → 禁 `raw-localStorage` 配对
- `functional-pipe` → 必 `functional-render` 屏架构
- `leading-icon-span` → atom set 须含 `mark`

## 测试

- `test_h5_kit_deck.py` · `test_h5_bundle_gate.py` · `test_programming_layout.py` — 37+ 项通过

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-h5-kit-deck-十一维-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-h5-shell-post-pawioo-fixes-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-shell-rerun-prep-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
