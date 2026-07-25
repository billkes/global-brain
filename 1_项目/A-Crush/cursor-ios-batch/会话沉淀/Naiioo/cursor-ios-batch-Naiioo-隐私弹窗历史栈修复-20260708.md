# Naiioo — 隐私弹窗历史栈污染修复（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar`

## 现象

用户在子页点返回时，意外再次出现 Privacy Agreement / Legal 弹层，体验上像「隐私弹窗是一个页面」。

## 根因

`zsnar_core.js` 中 `parseRouteFromHash()` 为解析目标 hash，**临时写入 `location.hash` 再还原**：

```js
location.hash = hash.replace(/^#/, '');
var r = parseRoute();
location.hash = old.replace(/^#/, '');
```

每次 `router.navigate('#/legal?doc=privacy')` 会在浏览器历史栈插入 1～2 条幽灵 `#/legal` 记录。后续 `history.back()` 可能落到这些残留条目，`dispatch` 再次渲染 Legal overlay。

叠加因素：Legal / Filter 关闭走 `history.back()`，依赖历史栈干净；污染后关闭与返回行为均不可靠。

## 修复

| 项 | 做法 |
|----|------|
| 纯解析 hash | `parseRoute(sourceHash)` 支持入参，不再写 `location.hash` |
| 记录来源 | 打开 overlay 时 `_overlayBase.hash = location.hash` |
| 关闭 overlay | 新增 `closeOverlay()` + `routeToHash()`，用 `replace` 回来源页 |
| 动作替换 | `legal-close` / `filter-close` / `filter-apply` / `filter-reset` 改调 `closeOverlay()` |

## 涉及文件

- `Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js`

## 验收

1. Settings → Privacy Agreement → 关闭 → 回 Settings，无残留弹层
2. 子页连续返回 → 不应再弹出 Legal
3. Welcome → 查看协议 → 关闭 → 回 Welcome
4. 若 WebView 仍带旧历史栈，需杀进程重开后再测

## 关联规范

- Overlay 叠加渲染：`h5-overlay-router-stack-20260707.md`（audit-5d）
- Legal Modal kit：`h5-legal-modal-ui-kit-20260707.md`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
