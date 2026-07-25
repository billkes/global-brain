# Pawioo · H5 去风味与交互修复（布局 / 弹窗 / 点击）

> 2026-07-07 · 活跃包 · `output/Pawioo-Flutter/Pawioo/`

## 背景

Simulator 验收中连续发现：Tools 列表文案错位、Filter 弹窗关不掉、Journal 空态图不居中、输入框聚焦出现 WK 原生键盘工具条、随后全局点击失效（eruda + touch 拦截）。

## 修复清单

| # | 现象 | 根因 | 修复 | 文件 |
|---|------|------|------|------|
| 1 | Tools / Settings 行标题与副标题同一行 | `<span>` 默认 inline，容器无纵向 flex | `.c-paaow-settings-row-text`、`.c-paaow-journal-entry-text` 加 `display:flex; flex-direction:column; gap:2px` | `paaow_baseline.css` |
| 2 | Filter logs 点 X 无反应 | 面板 `onclick stopPropagation` 阻断 `#paaow-root` 委托 | 移除 stopPropagation；backdrop 误触由 `overlayDismissBlocked` 拦截 | `paaow_render.js` |
| 3 | Journal 空态插图偏左/偏上 | 卡片无 flex 居中；body 重复 tab 底部 padding | 卡片 `align-items:center`；body 对称 padding | `paaow_baseline.css` |
| 4 | 聚焦输入框底部出现 prev/next/done 原生条 | WKWebView 默认 `inputAccessoryView` | `PaaowWebViewDeflavor.stripKeyboardAccessoryView()` swizzle `WKContentView` | `PaaowFlutterViewController.swift` · `AppDelegate.swift` |
| 5 | **全局点击失效** + Console `Script error` | ① `blockFastDoubleTap` 在 touchstart 更新 timestamp 后 touchend 必被 preventDefault → click 不合成；② 引用缺失的 `debug/eruda.js` | 仅连续两次 **touchend** ≤320ms 才 preventDefault；移除 eruda；去掉 `isTextInteractionEnabled=false` | `paaow_entry.htm` · `PaaowFlutterViewController.swift` |

## 关键代码片段

### 列表行文案（CSS 模式）

已有正确范例：`.c-paaow-home-entry-text`、`.c-paaow-household-chart-text` 带 `flex-direction:column`。凡 title+sub 用 `<span>` 的容器须同样处理。

### 弹窗关闭（H5 委托）

```javascript
// overlayDismissBlocked：点 panel 内非 close → 不 dismiss；点 backdrop → dismiss
if (action === 'filter-close') {
  if (overlayDismissBlocked(ev, '.c-paaow-filter-sheet', '.c-paaow-filter-close')) return;
  U.router.dismissOverlay('/journal/filter');
}
```

**禁止**在 veil-panel 上 stopPropagation — 会同时杀死 panel 内所有 `[data-action]` / `[data-route]` 点击。

### 防双击（H5 entry）

```javascript
var lastTouchEnd = 0;
function blockFastDoubleTap(ev) {
  if (ev.type !== 'touchend') return;
  if (allowTextEdit(ev.target)) return;
  var now = Date.now();
  if (now - lastTouchEnd <= 320) ev.preventDefault();
  lastTouchEnd = now;
}
document.addEventListener('touchend', blockFastDoubleTap, { capture: true, passive: false });
```

**禁止**在 touchstart + touchend 共用同一 timestamp — 单次点击的 touchend 必在 320ms 内。

### iOS 键盘 accessory（壳）

App 启动最早调用 `PaaowWebViewDeflavor.install()`；仅 strip accessory + 禁用 scrollView 双击 zoom。文本选择去风味仍靠 H5 `paaow_baseline.css` L0 reset。

## 验收

- [ ] Tools / Settings / Journal 列表 title 在上、sub 在下
- [ ] Filter sheet：X、Apply、Clear、chip 可点；点遮罩可关
- [ ] Journal 空态插图水平居中
- [ ] New Entry 聚焦数字框：无 prev/next/done 条（需 **rebuild iOS**）
- [ ] 全 App 点击正常；无 eruda 浮层

## 流水线反哺

跨包共性见 [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- [[MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
