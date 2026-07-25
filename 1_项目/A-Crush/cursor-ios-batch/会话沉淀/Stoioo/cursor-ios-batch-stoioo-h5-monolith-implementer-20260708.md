# Stoioo h5_monolith — Implementer 落地要点（20260708）

## 产物结构

- `scripts/_gen_rvszp_entry.py` + `scripts/rvszp_app_bundle.py` → 生成 `assets/rvszp_vault/rvszp_entry.htm`（L0–L4 单文件）
- 业务 JS 命名空间：`RvszpKit.trigger.*` / `Kit.ui.render` functional-render
- 状态：`imperative-dom`（`uiState` + direct `router.dispatch()`）

## Legal sync 路径（monolith 也走 panels）

`sync_h5_legal_bundled.py` 默认写出 `assets/{prefix}_vault/{prefix}_panels/{prefix}_legal_bundled.js`。

entry 须 `<script src="rvszp_panels/rvszp_legal_bundled.js">` **在** app JS 之前；勿手写 `NS.ui.LEGAL`。

## 审计前置

`本包登记信息.json` 缺 `"packType": "h5_shell"` 时全部 h5 audit **SKIP**。

## Overlay stack（monolith 内联即可）

`OVERLAY_PATHS=['/legal','/filter']` + `dispatch`: `render(base)+render(overlay)`。  
`audit_h5_overlay_stack` 仍 grep `*_render.js` — monolith 包可能 WARN，逻辑在 entry 内即合规。

## 首包自检

- `audit_h5_legal_bundled` PASS
- `audit_h5_deflavor_baseline` PASS
- splash `afterMount` 双 rAF → `bridge.call('shellReady')`；entry 禁 `setTimeout(boot`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-stoioo-h5-shell-url-scheme-bridge-20260708]]
