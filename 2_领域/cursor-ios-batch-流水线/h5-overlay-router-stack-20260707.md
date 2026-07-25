# h5 overlay 遮罩不透明 · 路由栈 + audit-5d

> 2026-07-07 · 自 Pawioo 修复反哺流水线

## 现象

Legal / Filter bottom sheet 遮罩呈 **整块不透明灰屏**，CSS `rgba` token 本身正确。

## 根因

`hash-router` 的 `dispatch` 对 overlay 路由（`#/legal`、`#/journal/filter`）做 **整页替换**：

```js
root.innerHTML = render(overlayPath); // 底层页被销毁
```

scrim 只能叠在 `body` 背景上，视觉上等同不透明。

## 修复模式

1. `OVERLAY_PATHS` + `isOverlayPath`
2. `navigate` 记录 `_overlayBase`
3. `dispatch`：`render(base) + render(overlay)`
4. `afterMount({ stackedBase | stackedOverlay })` 跳过重复 DOM 绑定
5. 确认框 / IAP → `document.body` portal（不变）

## 流水线落地

| 产物 | 路径 |
|------|------|
| 规范 | `A-Crush/cursor-ios-batch/docs/H5壳Overlay路由规范.md` |
| Kit | `data/static/h5_overlay_router_kit/` |
| Verify | `scripts/batch/h5_overlay_stack.py` |
| Audit | `scripts/a_side/audit_h5_overlay_stack.py`（audit-5d） |
| Prompt | `phase_h5_implementer.txt` · `phase_h5_kit_block.txt` |
| Gate | H5 Implementer HARD FAIL · `h5_bundle_gate` soft warn · Phase 6 blocking |
| 自检 | `H5壳Flutter交付自检清单.md` §2 |
| 规则 | `h5-vault-compliance.mdc` 生成体 §Overlay 路由 |

## 参考实现

Pawioo：`paaow_core.js` router · `paaow_render.js` renderLegal/renderFilter

Naiioo 20260708：`parseRoute(sourceHash)` 纯解析 + `closeOverlay()` 替代 Legal/Filter 的 `history.back()` → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-隐私弹窗历史栈修复-20260708]]

Quiloo 20260709：**Welcome 开 Legal 时底层仍抖** — stacked 模式虽 `render(base)+render(overlay)`，但 `innerHTML` 仍销毁重建 welcome → `u-pyquy-enter` + scroll/墨滴 remount。**修复**：base 为 `/welcome` 且 `#pyquy-welcome-scroll` 仍在时，仅 mount `[data-pyquy-overlay]`；关闭 `#/welcome` 时只 remove overlay。`.is-overlay-open` 锁 scroll。→ [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Quiloo/cursor-ios-batch-Quiloo-welcome-ink-legal-overlay-20260709]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]] §9
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
