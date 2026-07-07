# H5 壳 · WebView 安全区与内购页滚动 pitfalls

> 跨项目通用 · 来源 Pawioo `h5_shell` 真机验收 20260707

## 1. WKWebView 读不到 env(safe-area)

**现象**：底部 Tab、固定 footer、FAB 贴 home indicator；CSS 已写 `env(safe-area-inset-bottom)` 仍为 0。

**根因**：Flutter 全屏 WebView 内 `env()` 常不生效；不能只依赖 viewport-fit=cover。

**修复**：
1. Flutter `getDeviceInfo` / 页面加载后 JS 注入：用 `max(view.padding, view.viewPadding) / dpr`（**勿只用 padding**）
2. H5 `applySafeArea()` 写 `--{prefix}-safe-*` CSS 变量
3. 所有 fixed 底栏 / scroll-body padding-bottom 引用该变量

## 2. JS resize + inline 高度 = 滚动失效 + Console 风暴

**现象**：内购/长列表页无法滑动；Console 同一行日志每秒数十次（如 `fit h=817`）。

**根因**：
- `window.resize` 回调里反复设置 `scroll.style.height`
- Eruda / 键盘 / safe area 注入触发 resize → 无限循环
- inline 高度与 CSS `100dvh` / flex 冲突，破坏 overflow 滚动上下文

**修复**：
- **禁止**为滚动容器写 resize 定高 hack
- 统一 pattern：`.page--full { display:flex; flex-direction:column; overflow:hidden }` + 子 `.scroll-body { flex:1; min-height:0; overflow-y:auto }`
- 临时 debug 必须 **默认关闭**，且 `fit()` 内勿调用全量 layout dump

## 3. touch-action 特异性

**现象**：部分页 scroll-body 有 `overflow-y:auto` 但手势不滚。

**根因**：全局 `*, *:not(input) { touch-action: manipulation }` 特异性 ≥ 单 class `.scroll-body { pan-y }`。

**修复**：
- `touch-action: manipulation` 仅挂 `html, body`
- 滚动容器白名单显式 `touch-action: pan-y`（scroll-body / journal-wrap / store-body 等）

## 4. eruda 与 resize

Eruda 面板会触发 WebView resize；与 §2 叠加会放大定高循环。调试 store 滚动时优先关 eruda 或先移除 `bindStoreScroll` 类逻辑。

## 5. 异步数据刷新后 full dispatch = 滚动归零

**现象**：内购页可滚动，但用户下滑浏览时**自动跳回顶部**；或购买成功后突然回顶。

**根因**：
- `afterMount` 里异步 `loadCatalog()` 回调调用 `router.dispatch()`
- 购买成功回调同样 `dispatch()`
- `dispatch()` 执行 `root.innerHTML = render(...)`，销毁滚动容器并重置 `scrollTop`

**修复**：
- 异步数据就绪后**禁止**对当前页 full dispatch
- 实现 `store.refreshView()`：保存 scrollTop → 就地更新余额/价格 DOM → 恢复 scrollTop
- 仅路由切换时才 dispatch；同页数据刷新用局部 patch

**模式（可复制到其他 h5_shell 页）**：

```javascript
refreshView: function () {
  if (router.parse() !== '/store') return;
  var scroll = document.getElementById('store-scroll');
  var st = scroll ? scroll.scrollTop : 0;
  // patch balance + sku prices in place …
  if (scroll) scroll.scrollTop = st;
}
```

## 6. 内购 catalog loading 须用真实 DOM 动画

**现象**：进入 Coin Store 有遮罩但进度条/图标静止。

**根因**：
- CSS `::after` + `@keyframes` 在 WKWebView 动态 `appendChild` 后常不跑
- `queryProducts` 同帧返回，首帧未绘制即 `hideCatalogLoading`

**修复**：
1. loading 用 `<span class="…-bar-fill">` + coin SVG 旋转（非伪元素）
2. `showCatalogLoading` 后 **双 rAF** 再调 Bridge
3. 每次进入可重建 loading innerHTML

## 7. H5 / Flutter 商品 ID 须与 catalog 一致

**现象**：点击有 loading 但 Bridge 拒购 / StoreKit Missing SKU。

**根因**：H5 `IAP_REGULAR[0]` 与 `paaow_dock_*_credit.dart` / `iap-catalog.generated.md` 不一致（如 `311400` vs `Settle00`）。

**修复**：以 `iap-catalog.generated.md` + CSV 首码为唯一源；H5 与 Flutter catalog 同步改。

## Checklist（h5_shell 交付前）

| 项 | 检查 |
|----|------|
| safe-bottom | 真机 footer/FAB/Tab 距 home indicator ≥ 系统 inset |
| 长页滚动 | Store / Settings / 表单无 JS 定高 |
| debug | 无默认开启的 scroll debug；eruda 已移除 |
| touch | 滚动容器 `pan-y` 未被全局 manipulation 覆盖 |
| 异步刷新 | catalog/购买回调用 `refreshView`，勿 full dispatch |

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-H5美化与安全区与内购滚动-20260707]]
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-内购页自动回顶修复-20260707]]
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-内购页点击加载与差异化重构-20260707]]
