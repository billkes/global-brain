# Pawioo H5 底部 Tab 历史栈修复 + Gate（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 触发 | 纯血 H5 底部 Tab（Reference / Journal / Household）反复切换后，系统返回或左上角 `<` 需逐 Tab 回退 |
| 结论 | Tab 切换改 `replaceState`；Tab 根页去掉 `back`；`h5_bundle_gate` 新增软校验；已分别提交 A-Crush / Pawioo-Flutter |

## 现象

- 底部 Tab 每切一次，`location.hash = ...` 向浏览器历史 **push** 一条。
- Tab 根页（Reference / Journal / Household）误设 `back: true`，返回键走 `history.back()`，体验像「页面一层层叠上去」。

## 根因

```javascript
// 修复前：默认 push
navigate: function (hash, replace) {
  if (replace) history.replaceState(...);
  else location.hash = hash;  // ← Tab 也走这里
}
```

Tab 按钮经 `data-route` → `handleRoute` → `navigate(route)`，未传 `replace: true`。

## 修复（Pawioo H5）

| 层 | 改动 |
|----|------|
| `paaow_core.js` | `TAB_ROOTS` + `isTabRoot()`；`tabBar` 按钮改 `data-action="tab"` + `data-tab-route`；`navigate` 对 Tab 根默认 `replaceState` |
| `paaow_render.js` | `handleAction('tab')` → `navigate(route, true)`；Tab 根 render 去掉 `back: true`；Reference 筛选 chip 同样 replace |
| 行为 | Tab 切换不堆栈；详情/编辑仍 push + `history.back()` |

**关键 commit（Pawioo-Flutter）**：`b169d2c` fix(Pawioo/h5): Home 乱码/tabBar/hub 布局与 splash shellReady

## 流水线 Gate（A-Crush）

新增 `_verify_tab_nav_replace`（`h5_bundle_gate.py`）软警告：

- tabBar 仍用 `data-route="#/reference|journal|household"` → 告警
- 未见 `isTabRoot` / `TAB_ROOTS` + `replaceState` 组合 → 告警
- Tab 根 render 带 `tabBar` 且 `appBar(..., back: true)` → 告警

**注意**：初版正则 `data-route="#/journal"` 会误匹配 `{ route: '#/journal' }` 配置对象，已改为 `data-route="(?:#/…)"` 非捕获组。

**关键 commit（A-Crush）**：`501ab71` feat(batch): H5 bundle gate 补齐 onerror/tabBar/fallback/modular 校验

## 关联提交

| 仓库 | Commit | 说明 |
|------|--------|------|
| Pawioo-Flutter | `d6bee80` | docs: 产品差异化方案.md |
| A-Crush | （同批） | gate 单测 `test_tab_nav_replace_*` ×2 |

## 验证

- 模拟器连点 Reference ↔ Journal ↔ Household ≥10 次 → 返回应直接退出/上一级，非逐 Tab 回退。
- `verify_h5_bundle_soft(Pawioo)` Tab 相关 warns 为 none。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-hash-router-tab-nav-pitfalls-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
