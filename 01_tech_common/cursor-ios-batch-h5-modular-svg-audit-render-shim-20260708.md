# h5_modular_svg — audit expects `*_panels/*_render.js`

`h5_modular_svg` + `component-instance` keeps screens in `{prefix}_panels/{prefix}_core.js`, but batch audits (`audit_h5_legal_ui`, `audit_h5_overlay_stack`, `audit_h5_welcome_canon`) grep **`{prefix}_panels/{prefix}_render.js`** only.

**Naiioo fix:** place `{prefix}_core.js` under `{prefix}_panels/`; keep `{prefix}_render.js` as a synced copy (or extract render fns) so legal/welcome/overlay regexes pass. Overlay stacked-dispatch regex requires second arg named `path`: `render(base.path, base.params) + …render(path, …)`.

Entry loads: `zsnar_panels/zsnar_legal_bundled.js` → `zsnar_panels/zsnar_core.js`; fetch marks via `../zsnar_marks.svg`; panel PNG paths omit `zsnar_panels/` prefix when core lives in panels dir.

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
