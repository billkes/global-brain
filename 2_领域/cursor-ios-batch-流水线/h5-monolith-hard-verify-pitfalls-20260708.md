# h5_shell：h5_monolith 硬校验与 modular 假设错位 — pitfalls（20260708）

> 从 Stoioo（#6）H5 Implementer 后硬 FAIL 提炼；适用于 `h5VaultPattern=h5_monolith` + `functional-render` 包。

## 现象

| 项 | 说明 |
|----|------|
| **表现** | H5 agent 完成、`rvszp_entry.htm` 含 Legal/Welcome/overlay，但 `verify_h5_legal_ui` / `verify_h5_overlay_stack` HARD FAIL：`missing vault *_render.js` |
| **登记** | `h5VaultPattern: h5_monolith` · `bundleEntryPath: assets/{prefix}_vault/{prefix}_entry.htm` |
| **磁盘** | 可能有 `{prefix}_panels/`（PNG、`legal_bundled.js`），但无 `{prefix}_render.js` / `{prefix}_core.js` |

## 根因

硬校验实现按 **Pawioo modular** 假设只读 `panels/*_render.js` + `*_core.js` + `*_baseline.css`，未回退 monolith 单文件内联 JS/CSS。

functional-render 常用 `if(path==='/legal')` 而非 `case '/legal':`，旧 overlay 路由正则也会漏检。

## 修复（流水线）

| 模块 | 要点 |
|------|------|
| `h5_legal_ui.py` | `resolve_vault_js_text()` · `resolve_vault_css_text()` · monolith 读 `bundleEntryPath` |
| `h5_overlay_stack.py` | monolith render/core 同源；扩展 `if(path===)` 路由检测 |
| `welcome_canon.py` | Welcome 审计同步用 vault resolver |

commit `3b01791`（20260708）。

## 与 h5_bundle_gate 的关系

- monolith 定义：vault 顶层 ideally 仅 `{prefix}_entry.htm`
- 若另有 `{prefix}_panels/`（资产/legal_bundled），`h5_bundle_gate` 可能软警告「monolith 但含多文件」——**不阻塞** Implementer 硬校验

## Agent 自检

- [ ] `h5VaultPattern` 与产物结构一致（monolith → 业务 JS 在 entry；modular_full → render/core 分文件）
- [ ] monolith 须在 entry 内联：`formatLegalBody` · `c-{prefix}-legal-*` · `OVERLAY_PATHS` · stacked dispatch
- [ ] 勿为通过校验强行拆 `*_render.js` 又与 monolith 登记矛盾

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[h5-overlay-router-stack-20260707]]
- [[h5-legal-modal-ui-kit-20260707]]
- [[h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-h5-monolith-verify与selection-compat-20260708]]
