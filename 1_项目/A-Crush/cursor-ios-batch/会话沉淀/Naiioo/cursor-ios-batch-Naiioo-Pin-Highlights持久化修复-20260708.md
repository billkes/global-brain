# Naiioo · Pin to Highlights 无反馈修复（2026-07-08）

> 日期：2026-07-08 · 包：Naiioo（h5_shell）· 产出：`output/Naiioo-H5` · 前序：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Inspiration安全区种子图与详情页-20260708]]

## 现象

Inspiration 收藏详情页（已 Save to Ledger）底部 **Pin to Highlights**：

- 点击无 Snackbar
- 按钮文案不变（仍显示 Pin）
- 不出现 **Pinned** chip
- 按钮与 footer 同色，视觉上像纯文本

## 根因

| 项 | 说明 |
|----|------|
| **持久化丢失** | `store.references` getter 每次 `loadKey` 从 localStorage 重新 `JSON.parse`；`togglePin` 旧写法 `ref = store.references.find(...)` 后直接 `ref.isPinned = true`，再 `store.references = store.references.slice()` 时 getter 再次读盘，**内存突变未写入** |
| **UI 读错字段** | 渲染用 `design.isPinned`（refs 里常为 false），而 pin 列表真相源已是 `stylePins_v1` |
| **无成功反馈** | 旧 `togglePin` 成功路径无 `showSnack`；失败除满 3 个外均 silent return |
| **样式** | `c-zsnar-btn--secondary` 与 `c-zsnar-footer-pinned` 同 `--zsnar-surface-variant`，边界不可见 |

## 修复

### 1. `togglePin` 写回模式

**文件**：`Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js`

```javascript
var refs = store.references.slice();
var ref = refs.find(function (r) { return r.id === id; });
// …改 ref.isPinned + stylePins…
store.stylePins = pins;
store.references = refs;  // 写回已 mutate 的 refs 副本
showSnack(nowPinned ? 'Pinned to Highlights.' : 'Removed from Highlights.');
router.dispatch();
```

### 2. 以 `stylePins` 为 pin 状态源

- 新增 `refIsPinned(refId)`：查 `style_pins_v1`
- `renderDesignDetail` / `designDetailMeta` 用 `refIsPinned(design.id)` 决定 chip、按钮文案、`aria-pressed`
- 按钮类名：`c-zsnar-btn--pin` / `c-zsnar-btn--pin-active`

### 3. 样式

**文件**：`Naiioo/assets/zsnar_vault/zsnar_baseline.css`

- `.c-zsnar-footer-pinned .c-zsnar-btn--pin`：surface + outline + neu shadow
- `.c-zsnar-btn--pin-active`：primary 填色
- Snackbar 与 footer 锚点：沿用 `--zsnar-snack-anchor`（见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Toast-above-footer隐藏位移-20260708]]）

## 涉及文件

```
Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js
Naiioo/assets/zsnar_vault/zsnar_baseline.css
```

## 验证

1. Inspiration → 已收藏款式详情 → 点 **Pin to Highlights**
2. Toast「Pinned to Highlights.」；按钮变 **Unpin**；Meta 出现 **Pinned** chip
3. 返回 Inspiration 顶栏 pinned strip 出现该款式（最多 3 个）
4. 再点 Unpin → Toast + 状态回退

## 跨包提示

凡 h5_shell monolith 使用 **load-on-get localStorage**（无内存缓存）的 store，**禁止** `find()` 后直接改对象再 `setter( getter().slice() )`；须 **slice → mutate 副本 → setter(副本)**。详见 [[h5-deflavor-interaction-pitfalls-20260707]] §12。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 前序：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Inspiration安全区种子图与详情页-20260708]]
- 关联：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Toast-above-footer隐藏位移-20260708]]
- 领域：[[h5-deflavor-interaction-pitfalls-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
