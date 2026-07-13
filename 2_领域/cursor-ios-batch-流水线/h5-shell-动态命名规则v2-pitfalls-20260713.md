# h5-shell 动态命名规则 v2 — pitfalls（2026-07-13）

## 现象

- Agent 把 `variableMiddleInsert` 当整包固定中缀，所有 local 同名缀（如 `maxfmtNum` / `minfmtNum`）。
- 四条规则全做成中缀，忽略前缀/后缀/镜像结构差异。
- 缀长度写死 3 字母，join 只用 `_`。

## 根因

旧 `naming.py` 在 `_resolve_insert` 从 meta 读静态 token；`csv_naming.py` 产包时写入 `variableMiddleInsert` / `classSuffix` / `leftRandom`。

## 修复（v2 契约）

| 项 | 做法 |
|----|------|
| 缀 key | `derive_key()` 按 semantic+entity 现场算，meta 不存 |
| 四缀位 | prefix / suffix / infix / mirror 由 `RULE_PROFILES[ruleKey].affix` 决定 |
| 变长 | `length = min + digest[0] % (max-min+1)` |
| 拼接 | `joinStyles` per entity：camel/pascal/snake/compact/dot/hyphen |

## 易错

1. **勿在 prompt 里列出固定 insertToken** — 应指向 `transform_identifier`。
2. **dartCodePrefix 是 packageSeed**，不是每个标识符的前缀（除 prefix 型规则动态段外）。
3. **legacy meta** 含 `variableMiddleInsert` 时 v2 代码应忽略，以 `packageSeed` + ruleKey 重算。

## 参考实现

- `h5-shell-pipeline/scripts/batch/naming.py`
- `h5-shell-pipeline/docs/命名混淆规则.md`

## 导航

- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-动态命名规则v2-20260713]]
- [[MOC-cursor-ios-batch-流水线]]
