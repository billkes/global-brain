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
- 同页列表写入：`refreshPasscodeLedger` 等局部 patch（案例 → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Passcode页美化与Ledger局部刷新-20260708]]）
- 仅路由切换时才 full dispatch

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

**Portal 全屏内购关层**（与上表互补）：Coin Store 以 portal/overlay 打开时，购买成功须 `closePortal()` 后对**底层页** `router.dispatch()` 刷新余额 chip（Stoioo）；同类 `unlockSplit` 成功后亦须 dispatch。内联 Store 长页仍优先 `refreshView` 保 scrollTop（Pawioo §5）。

**案例（三包）**：
- Pawioo 内联 Store → `refreshView` → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页自动回顶修复-20260707]]
- Stoioo Portal 关层 + dispatch → [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-充值成功底层页金币刷新-20260708]]
- Naiioo Store 视觉重构（机制同 §6–§7）→ [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-内购弹层关闭与视觉重构-20260708]]

## 6. 内购 catalog loading 须用真实 DOM 动画

**现象**：进入 Coin Store 有遮罩但进度条/图标静止。

**根因**：
- CSS `::after` + `@keyframes` 在 WKWebView 动态 `appendChild` 后常不跑
- `queryProducts` 同帧返回，首帧未绘制即 `hideCatalogLoading`

**修复**：
1. loading 用 `<span class="…-bar-fill">` + coin SVG 旋转（非伪元素）
2. `showCatalogLoading` 后 **双 rAF** 再调 Bridge
3. 每次进入可重建 loading innerHTML

## 7. h5_shell 内购：商品业务在 H5，Native 不做 catalog 白名单

**现象**：H5 已改 `IAP_REGULAR[0].id`（如 `311400`），点击有 loading 但无 Apple 支付页，Snack 显示 Purchase failed。

**根因**：
- Dart 侧 `_maniczsCatalog` / `firstWhere` 在 StoreKit 之前拦截未知 `productId`（`INVALID_ARGUMENT / Unknown productId`）
- 误以为 H5 改 ID 须同步改 Flutter catalog；`h5_shell` 商品表应在 H5

**修复（Naiioo 模式，推荐 h5_shell 沿用）**：
1. **Dart**：删除本地商品白名单；`purchase` 只收 H5 传入的 `productId` + `coins`，走 StoreKit；成功返回 `coinsAdded`，余额由 H5 `localStorage` 管
2. **H5**：tile 加 `data-coins`；`bridgeCall('purchase', { productId, coins })`
3. **Connect**：测试 ID 须在 App Store Connect 存在（`NOT_FOUND` 才是 Store 层问题）

**反模式**：H5 改 `311400`、Dart 仍 `Manic00` 白名单 — 必挂于 Bridge 校验，与 Connect 无关。

**案例**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell内购商品ID与Native解耦-20260708]]

> 旧注：tool_flutter 包仍以 `iap-catalog.generated.md` + Dart catalog 双端对齐；**h5_shell 以 H5 为唯一商品源**。

## 8. skeletonOnce 同帧拼内容 + input→dispatch = 骨架常驻 + 搜索失焦

**现象**：
- Inspiration / Ledger 顶部 3 条 skeleton 与 chips、列表、空状态**同时显示**且 skeleton 不消失
- 重启后出现；用户输入搜索后 skeleton 消失（因二次 dispatch 副作用）
- 搜索框每输入一字失焦，只能单字输入

**根因**：
- `skeletonOnce(key)` 在同一次 `render()` 内写 `sessionStorage` 并返回 skeleton HTML，又与真实内容字符串 拼接
- 数据来自 `localStorage` 同步读取，无「就绪后替换」的第二次 dispatch
- `input` 每 keystroke 触发 `router.dispatch()` → `root.innerHTML` 重建 → 输入 DOM 销毁

**修复（h5_shell monolith 通用模式）**：
1. **两阶段 skeleton**：首次 render 仅 skeleton；`afterMount` 检测 `.c-zsnar-skeleton` 后 `setTimeout(dispatch, 850)` 渲染完整页
2. **搜索/输入**：debounce（≥200ms）+ `afterMount` 恢复 `focus()` / `setSelectionRange`；或局部 patch 列表 DOM，避免 full dispatch
3. kit 要求「数据就绪后替换」—— 若数据同步无等待，要么做短延迟二段渲染，要么省略 skeleton

**案例**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Skeleton骨架屏与搜索框修复-20260708]]

## 9. 多 Tab 共用 generic row skeleton = 批次视觉同质

**现象**：
- Tab1 / Tab2 首帧均为 `c-*-skeleton--row` × N、72px 横条、水平 gray shimmer
- 与邻包（Naiioo 等）骨架「三灰条」无法区分；与真页布局（search+chip+card / list-row+dot）不一致 → 850ms 后跳屏感明显

**根因**：
- 直接复用 kit 默认 `skeletonRows(n)` + 硬编码 shimmer 色（如 `#252d3a`）
- 未按 Screen Inventory 为**每个 Tab** 建独立 builder
- `本包视觉锁.json` 未登记 `skeletonSpec`

**修复（表达层 · 机制仍用 §8 两阶段）**：
1. **每 Tab 页级 builder**：如 Stoioo `skeletonScriptsPage()`（search+chip+panel-card）· `skeletonSessionsPage()`（dot+双行 row）
2. **CSS modifier + deck shimmer**：token 混入 `primary`；禁止跨包同色 gray 横条
3. **视觉锁**：`skeletonSpec.{scriptsVariant,sessionsVariant,shimmerMs,motion}`
4. **组件 canonical**：`data/static/component_kit/feedback/skeleton.md` §h5_shell 页级变体 · §参考实现 Stoioo（DOM/尺寸/builder 表）

**案例**：
- Naiioo：两 Tab 共用 row ×3（机制修复）→ [[cursor-ios-batch-Naiioo-Skeleton骨架屏与搜索框修复-20260708]]
- Stoioo：`hud-panel-catalog` / `scene-session-card`（原 `scene-run-row`）+ `bid-green-scan` → [[cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]] · [[cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]]

## 10. 子页 min-height 撑 body = 风味滚动条（footer-pinned / 长详情）

**现象**：
- Script Detail、Adapt Flow 等 **非 Tab 子页**右侧出现 iOS 系统纵向滚动条
- 丰富化后多卡片区 + `footer-pinned` 使 `main` 总高 > 100dvh

**根因**：
- `.c-{prefix}-page` 使用 `min-height:100dvh` 而非固定高内滚 → **body/WKWebView** 成为滚动容器
- `::-webkit-scrollbar{display:none}` 仅作用于 web 滚动条，**不**隐藏 WKWebView 原生指示条
- `wkwebview 3.17.0` 禁止 `setVerticalScrollBarEnabled`（靠 H5 baseline）

**修复**：
1. `html, body, #{prefix}-root`：`height:100dvh; overflow:hidden`
2. `.c-{prefix}-page`：`height:100dvh; overflow-y:auto; scrollbar-width:none` + 隐藏 webkit scrollbar
3. 子页补 `id="{prefix}-scroll-main"` 供 `bindScrollCollapse`；`--script-detail` / `--adapt` 等统一 footer 留白类
4. 横向 `entry-row`、overlay-sheet 同步隐藏 scrollbar

**案例**：
- Naiioo Tab 根页 → [[cursor-ios-batch-Naiioo-h5滚动条与固定栏对比度-20260708]]
- Stoioo S05 + Adapt → [[cursor-ios-batch-Stoioo-子页风味滚动条去风味-20260708]]

## 11. Tab 根页透明 header 叠滚动列表（对比度）

**现象**：Scripts / Sessions / Archive 滚动时标题与 filter 图标下方透出列表卡片，文字难读。

**根因**：`.c-*-header` 默认 `transparent`；Tab 根 `appBar` 未 `solid: true`；scroll→solid 仅绑 `#scroll-main` + `data-scroll="1"`。

**修复**：Tab 根页 `appBar({ solid: true })`（含 skeleton 首帧）。Sub 页继续 `solid` 或 collapse 监听。

**案例**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Tab根页AppBar-solid底色-20260708]] · `navigation/app_bar.md` §H5 Tab 根

## 12. H5 传 coins 当 Grant + 无持久 transactionId = 到账不可信 / 重启可双加

**现象**：
- Bridge 成功回调里 `coinsAdded` 直接等于 H5 `bridgeCall` 传入的 `coins` 或 H5 用 `res.coinsAdded || data-coins` 回退
- Dart 侧 `_rvSettledTxZp` 仅内存 `Set`，App 重启后 StoreKit replay 或重复回调可能 **二次加币**
- `rv_scene_sku` / `iap-catalog` 已生成但 purchase 路径未 `findSku(productId)`

**根因**：
- 混淆 §7「H5 为 productId 源」与「H5 为发币数量源」
- 功能文档要求 `transactionId` ledger 幂等，但未落盘

**修复（Stoioo 模式 · 推荐有 Dart SKU 表的 h5_shell）**：
1. **Dart**：`purchase` 只收 `productId`；`coinsAdded = findSku(productId).grant`；未知 SKU → `E108`
2. **Dart**：Documents `iap_settled_tx_v1.json`（或等价）持久化 `purchaseID`；已结算返回 `coinsAdded: 0` + `transactionId`
3. **H5**：展示仍用 `IAP_REG`/`data-coins`；入账 **仅** `parseInt(res.coinsAdded)`；禁 `\|\| grant` 回退
4. **H5（可选）**：`localStorage iap_settled_tx_v1` 与 Bridge 返回 `transactionId` 二次防重

**与 §7 分工**：§7 禁 Dart **错误 productId 白名单**挡 StoreKit；§12 禁 **信任 H5 发币数**与 **无持久 dedupe**。

**案例**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-IAP查表发币与交易幂等-20260708]]

## 13. AppBar 多 action 单变量覆盖 = trailing/settings 只显其一

**现象**：
- H5 `appBar({ settings:true, trailing:'...' })` 或 `{ filter, settings }` 仅显示最后一个赋值的按钮
- Tab 有数据后「新建」入口消失（Sessions）；Scripts 仅 filter 无 settings

**根因**：`right` 字符串被 `if(settings)` / `if(filter)` 覆盖，非容器叠加。

**修复**：
- 右侧 `header__actions` 数组 join：filter → trailing → settings
- Tab 根主操作（如 Sessions 新建）有数据时用 **FAB**；**禁** trailing timer 与 FAB 同路由重复（空态用内容区 CTA）

**案例**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]] · 去重 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions新建入口去重-FAB单入口-20260708]]

## 14. pickImage 无 busy 锁 = 连点多次 Bridge / 重复 attach

**现象**：Reference / Save Look 等选图按钮可连点，Native picker 叠开或重复写 path。

**根因**：H5 仅 `bridgeCall('pickImage')` 无 in-flight 标志；按钮未 disabled。

**修复（Stoioo · 可复用 h5_shell）**：
1. `refPickBusy`（或 `pickPhotoBusy`）+ handler 入口 `if (busy) return`
2. `setPickBusy(true, 'Opening camera…')`：`disabled` + `aria-busy` + `showBarrier`
3. `.finally()` 清 busy；取消码 Stoioo **`E101`** 静默
4. action sheet 选 camera/gallery，勿单路径 gallery

**与 Naiioo**：机制同 `pickPhotoBusy`；UI 须包级差异化（Stoioo overlay-sheet，非 zsnar media-picker）。

**案例**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ReferenceCard美化与拍照防二次点击-20260708]] · Naiioo [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Skeleton骨架屏与搜索框修复-20260708]]

## 15. h5_oc_shell · WKWebView 自动 inset 导致 Tab 悬浮（20260709）

**现象**：真机 H5 底部 Tab `position:fixed; bottom:0` 却距屏幕底 ~50–80px 空白；像「原生 TabBar 占位」，但壳层无 `UITabBar`。

**根因**：
- `UIScrollViewContentInsetAdjustmentAutomatic` 把 safe area 加进 `contentInset`
- fixed 元素锚在「已上移」的 layout viewport，而非物理屏幕底
- 仅依赖 `env(safe-area-inset-bottom)` 在 WKWebView 常不可靠；未 `getDeviceInfo` → `applySafeArea`

**修复（Hathoo OC 验证）**：
1. OC：`scroll.contentInsetAdjustmentBehavior = Never`；`contentInset` / `scrollIndicatorInsets` 归零
2. H5：`applySafeArea()` 写 `--safe-*`；boot + `shellReady` + native `didFinishNavigation` 注入
3. Tab 自身 `padding-bottom: var(--safe-bottom)` 负责 home indicator，**勿**再叠 WebView 自动 inset

**参考**：Quiloo `PyquyRootController` · 会话 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-Sketch持久化与真机Tab安全区-20260709]]

## 16. h5_swift_shell · 曲线凹槽 TabBar 实现 pitfalls（20260710 · Mockoo）

**现象**：
- 底栏「未实现」：fixed Tab 在 `app-shell { overflow: hidden }` 内被裁切
- 激活凸起「突兀」：白条 + 渐变圆垫片 + 强阴影 FAB 三层硬贴

**根因**：
- WKWebView / flex 壳内 fixed 锚点不可靠；应跟 Prepoo 一样 flex 末子项
- 圆形 `div` 模拟凹槽无法与条体 G2 连续；视觉与 `VitrineBg` 色差层叠

**修复（Mockoo 验证）**：
1. TabBar **`flex-shrink: 0`**，`padding-top` 预留 FAB；`page-scroll` 用 `--tab-height`
2. **动态 SVG path**：顶边 cubic 上拱（透明凹槽），`filter: drop-shadow` 仅挂 SVG
3. **GSAP** 同步动画 Tab 中心 x → 更新 `path d` + FAB `left`（`power3.inOut` ~0.5s）
4. 四 Tab 等宽；激活项 icon 在 FAB，条内仅 label；FAB 56px + 轻阴影 + 4px 白边

**案例**：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-底栏凹槽滑动TabBar-20260710]]

## Checklist（h5_shell 交付前）

| 项 | 检查 |
|----|------|
| safe-bottom | 真机 footer/FAB/Tab 距 home indicator ≥ 系统 inset |
| OC inset | `h5_oc_shell` 须 `contentInsetAdjustmentBehavior = Never`，禁 Automatic 双抬（§15） |
| 长页滚动 | Store / Settings / 表单无 JS 定高 |
| debug | 无默认开启的 scroll debug；eruda 已移除 |
| touch | 滚动容器 `pan-y` 未被全局 manipulation 覆盖 |
| 异步刷新 | catalog/购买回调用 `refreshView`，勿 full dispatch |
| 双行 footer | `--session-detail` + `keyboard-pad` 须合并规则 ≥200px，禁 80px 覆盖（案例 → [[cursor-ios-batch-Stoioo-SessionDetail录音交互与底部padding-20260708]]） |
| skeleton | 首屏 skeleton 不与真实内容同帧；850ms 内自动替换或省略 |
| skeleton 差异化 | 每 Tab 独立页级 builder；禁 generic row 跨 Tab；视觉锁 `skeletonSpec` |
| Tab 根 AppBar | Scripts/Sessions/Archive 等须 `solid: true`；禁透明 header 叠内滚列表 |
| AppBar actions | filter/trailing/settings 须叠加；禁单变量覆盖 |
| Tab 根主操作 | 有数据 FAB 或 header action 二选一；禁同路由双入口 |
| pickImage | busy 锁 + barrier；camera/gallery sheet；E101 取消静默 |
| 搜索 input | 勿每 keystroke full dispatch；debounce 或局部更新 + 焦点恢复 |
| 滚动条 | body 禁滚；`.c-*-page` 内滚 + 隐藏 scrollbar；子页/Tab 页均查 |
| 曲线 TabBar | flex 末子项；禁 fixed+overflow:hidden；凹槽用动态 SVG path + GSAP（§16） |
| IAP Grant | Dart SKU 查表发币；禁 H5 `\|\| grant`；持久 `transactionId` dedupe |

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-h5-shell内购商品ID与Native解耦-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Skeleton骨架屏与搜索框修复-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Welcome美化与Tab骨架屏差异化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-IAP查表发币与交易幂等-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions列表美化与AppBar-FAB-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-ReferenceCard美化与拍照防二次点击-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Sessions新建入口去重-FAB单入口-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-SessionDetail录音交互与底部padding-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-子页风味滚动条去风味-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-H5美化与安全区与内购滚动-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页自动回顶修复-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页点击加载与差异化重构-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-Sketch持久化与真机Tab安全区-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Mockoo/cursor-ios-batch-Mockoo-底栏凹槽滑动TabBar-20260710]]
