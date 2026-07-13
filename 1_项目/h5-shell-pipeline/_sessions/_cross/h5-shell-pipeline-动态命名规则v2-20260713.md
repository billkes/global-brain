# h5-shell-pipeline — 动态命名规则 v2（2026-07-13）

## 背景

h5-shell-pipeline 命名混淆原实现（对齐 A-Crush）在 `lock.dimensions` 时预生成整包复用缀 key（`variableMiddleInsert`、`classSuffix`、`leftRandom` 等），差异化不足且与「per-identifier」契约冲突。

## 决策

### 主推四条（替换 german_persona 旧四条）

| CSV 名 | ruleKey | 缀位 | lengthRange |
|--------|---------|------|-------------|
| 辅音核心策略 | `consonant_core` | 前缀 | 2–4 |
| 倒序声母策略 | `reverse_initials` | 后缀 | 2–3 |
| 单声母三随机策略 | `single_initial_triple` | 中缀 | 2–5 |
| 双随机镜像策略 | `mirror_random` | 前后缀 | 左/右 2–3 |

### 核心契约（v2）

1. **meta 只存种子**：`ruleKey`、`packageSeed`（dartCodePrefix）、`affix`、`lengthRange`、`joinStyles`；禁止存可复用缀 key。
2. **dynamic key**：`derive_key(rule, package_seed, entity, semantic, role)` → SHA256 派生，长度在 range 内变化。
3. **joinStyle**：camel / pascal / snake / compact / dot / hyphen，按 entity 选取。
4. **入口**：`transform_identifier()` — Agent / scaffold / asset_naming 统一调用。

### 变量示例（`packageSeed=eybuf`）

```
前缀 consonant_core       : maxNum → lgmaxNum
后缀 reverse_initials     : maxNum → maxNumtmb
中缀 single_initial_triple: maxNum → maxeuwNum
镜像 mirror_random        : maxNum → mlmaxnumwrr
```

## 落地文件（h5-shell-pipeline）

- `scripts/batch/naming.py` — 重写
- `scripts/batch/csv_naming.py` — meta v2
- `docs/命名混淆规则.md` — 新建
- `scripts/batch/tests/test_naming_dynamic.py` — 12 tests

## 后续

- 已有产出包需重跑 `lock.dimensions` 刷新 `namingRuleMeta`
- Buildioo 当前 CSV 仍为「双随机首段策略」，可按批次换主推四条之一

## 导航

- [[../索引-流水线]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-动态命名规则v2-pitfalls-20260713]]
