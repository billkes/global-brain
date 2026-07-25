# h5_monolith Welcome Canon — audit grep 陷阱（20260708）

`audit_h5_welcome_canon.py` 从 `entry.htm` 内联 JS 提取 `function renderWelcome()` 函数体做 grep，**不**看运行时 router 字符串。

## 必过字面量

| 检查 | 要求 |
|------|------|
| brand title | 类名含 `welcome-title` / `welcome-intro` / `c-{prefix}-welcome-title` |
| legal links | `renderWelcome` HTML **字面**含 `legal?doc=`（可放 `data-route="#/legal?doc=privacy"`） |
| trust | `welcome-trust` 区块或 ≥2 个 `<li>` |
| CTA | `welcome-go` 或 `disabled` 紧邻 `Agree`；`type="checkbox"` |

## 连带禁令

- 禁 `<select>`（deflavor + kit bare-tags）；改用 `c-{prefix}-list-row` + `data-action="pick-adapt"`。
- `entry.htm` 须在 legal script **前**内联 `{prefix}Native` stub（Flutter `onPageStarted` 注入会 early-return 覆盖）。

## Stoioo 验收

`audit_h5_welcome_canon` · `audit_h5_legal_bundled` · `audit_h5_deflavor_baseline` · `audit_h5_overlay_stack` — 全 PASS。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-stoioo-h5-monolith-implementer-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
