# Hathoo h5_monolith — resume 审计修复（20260709）

## 场景

批次 resume 时 Part 1–2 已齐（PM 文档 + Flutter shell analyze 0），Part 3 entry 存在但 `verify_h5_*` 未过。

## 必改三项

1. **Legal bundled** — 删 entry 内联 `NS.ui.LEGAL`；在 app JS 前加 `<script src="hrvo_panels/hrvo_legal_bundled.js">`；跑 `sync_h5_legal_bundled.py`。
2. **Overlay stack grep** — `verify_h5_overlay_stack` 要求 dispatch 字面量：`render(base.path, base.params) + … U.render(path, …)`；第二参变量名必须是 `path`（`overlay.path` 不匹配）。
3. **Welcome canon** — `c-hrvo-welcome-title` / `c-hrvo-welcome-intro` + `<ul class="c-hrvo-welcome-trust"><li>×≥2` + `c-hrvo-welcome-go` disabled Agree CTA。

## 路由陷阱（易漏）

`parsePath` 勿用 tab 根白名单把 drill-down 打回 `/splash`（如 `/paths/school/:id`）。应保留 `pathname`，仅 `/` → `/splash`。

## CSS 小项

`.c-hrvo-legal-card` 须 `display:flex; flex-direction:column` 过 `verify_h5_legal_ui`。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-stoioo-h5-monolith-implementer-20260708]]
- [[2_领域/cursor-ios-batch-流水线/h5-overlay-router-stack-20260707]]
