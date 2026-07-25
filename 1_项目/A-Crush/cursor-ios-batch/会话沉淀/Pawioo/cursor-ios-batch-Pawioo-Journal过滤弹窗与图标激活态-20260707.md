# Pawioo Journal 过滤弹窗按钮 + 图标激活态（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 产出路径 | `output/Pawioo-Flutter/Pawioo/assets/paaow_vault/` |
| 触发 | ① Filter logs 底部「Clear all / Apply filter」高度不一致；② 有过滤参数时 Journal 顶栏 filter 图标无激活态 |
| 结论 | 删除 footer 内 apply 按钮遗留 `margin-top` 并统一高度；`journalBarActions(filterActive)` 传递激活 class |

## 1. Filter logs 底部按钮大小不一致 ✅

### 现象

弹窗 footer 两按钮并排时，「Clear all」更高，「Apply filter」更矮且偏下。

### 根因

`.c-paaow-filter-apply { margin-top: var(--paaow-space-md); }` 为 footer 引入前遗留样式；footer 已改为 grid 双列，该 margin 只作用于 Apply，破坏对齐。

### 修复

**文件**：`paaow_baseline.css`

- 删除 `.c-paaow-filter-apply` 的 `margin-top`
- `.c-paaow-filter-footer` 增加 `align-items: stretch`
- footer 内按钮统一 `height: 48px; min-height: 48px; margin: 0`

## 2. 有过滤参数时 filter 图标无激活态 ✅

### 现象

Journal 页应用 `filterPet` / `filterPhase` 后，列表区有「Filtered」badge，但顶栏 filter 图标仍为默认灰色轮廓。

### 根因

`renderJournal` 已计算 `filterActive`，但 `journalBarActions()` 未接收该状态，`U.appBar` 的 action 始终无 modifier class。

### 修复

**文件**：`paaow_panels/paaow_render.js`

```javascript
function journalBarActions(filterActive) {
  return [
    {
      key: 'filter',
      html: mark('paaow-mark-filter'),
      className: filterActive ? 'u-paaow-bar-action--filter-on' : ''
    },
    { key: 'settings', html: mark('paaow-mark-settings') }
  ];
}
// renderJournal: journalBarActions(filterActive)
```

**文件**：`paaow_baseline.css`

```css
.u-paaow-bar-action--filter-on {
  border-radius: var(--paaow-radius-md);
  background: color-mix(in srgb, var(--paaow-primary) 14%, var(--paaow-surface-variant));
  color: var(--paaow-primary);
}
```

风格与 filter sheet 内 `.c-paaow-filter-header-icon` 一致。

## 3. 关联逻辑（未改）

- 过滤参数经 URL query 传递：`#/journal?filterPet=…&filterPhase=…`
- `apply-filter` / `clear-filter` 在 `paaow_render.js` `U.handleAction` 内 navigate
- `filterActive = !!(filterPet || filterPhase || filterCategory)`

## 4. 验证

- 打开 Filter logs → 底部两按钮等高对齐
- Apply 过滤后 → 顶栏 filter 图标橙色底 + 主题色；Clear all 后恢复默认

## 5. 可复用模式（单包，未提纯）

| 场景 | 做法 |
|------|------|
| appBar action 激活态 | `journalBarActions(active)` → action 对象带 `className`；`NS.ui.appBar` 已支持 `a.className` |
| sheet footer 双按钮 | 避免单列时代的 `margin-top` 遗留；footer grid 内统一 `height` + `margin: 0` |

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
