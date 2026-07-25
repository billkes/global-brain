# h5_shell WKWebView 双击放大镜 pitfalls（20260707）

> 来源：Pawioo 任意页快速双击出现 iOS 文本放大镜；H5 仅 CSS/JS 无效。

## 现象

- 非输入区快速双击出现放大镜 / 文本选区 UI
- 或双击触发页面缩放

## 根因

| 层 | 说明 |
|----|------|
| H5 不足 | `-webkit-touch-callout: none` + viewport `user-scalable=no` 无法完全阻止 WKWebView 原生文本交互 |
| WK 默认 | `preferences.isTextInteractionEnabled == true`（iOS 14.5+） |
| Flutter 默认 | `webview_flutter` iOS 端 `_zoomEnabled = true`，需显式 `enableZoom(false)` |
| 手势 | `WKWebView.scrollView` 子视图内 UITapGestureRecognizer（2 tap）触发 smart zoom |

## 必须做法（h5_shell 全包）

### H5（《H5去风味规范.md》§1–§2）

- `{prefix}_baseline.css`：`touch-action: manipulation`；滚动区 `pan-y`
- `{prefix}_entry.htm` head 内联守卫：`contextmenu` / `selectstart` / `touchstart`+`touchend` 320ms 双击拦截 / `dblclick` / `gesturestart`；**输入框除外**

### iOS Runner（壳侧，非 CSS 注入）

- 启动时 swizzle `WKWebView.init(frame:configuration:)`：
  - **禁止** `configuration.preferences.isTextInteractionEnabled = false`（iOS 14.5+）——会阻断 input/textarea 键盘输入，仅留聚焦环（Pawioo 20260707 回归实测）
  - 递归禁用 scrollView 内 `numberOfTapsRequired == 2` 手势
- 可与现有 keyboard accessory strip（`WKContentView.inputAccessoryView`）同文件 `*WebViewDeflavor`

**h5_oc_shell 最小实现（无 swizzle）**：`HostController` 内 `scrollView.minimumZoomScale`/`maximumZoomScale`=1、`bouncesZoom=NO`，`hahvStripDoubleTapGestures:` 递归禁双击手势，`didFinishNavigation` + `dispatch_async` 再 strip 一次。案例：Hathoo `HahvHostController.m`（20260709）· [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC本地调试蓝屏与双击去风味-20260709]]

### Flutter 壳

- `WebViewController` 创建后、**load 前**：`await controller.enableZoom(false)`

## 实施陷阱

- **Swift 访问级**：swizzle `UIView.addGestureRecognizer` 的 extension 若调用 `*WebViewDeflavor` 内 helper，该 helper 不可标 `private`（仅 enum/extension 内可见）→ 用 **`fileprivate`** 或 `internal`；否则 `'xxx' is inaccessible due to 'private' protection level`（Pawioo 20260707）
- **互斥**：`isTextInteractionEnabled = false` 与 H5 表单输入 **不可兼得**；设 false 后须接受输入不可用，或改回 false 并依赖 H5 CSS + 禁 double-tap（见 [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]]）
- `*WebViewDeflavor` 只做了 accessory strip、未禁 double-tap 手势 → 放大镜仍可能出现；补手势 strip + H5 entry 守卫
- WebKit 可能在首帧后才挂载 double-tap 手势 → `apply(to:)` 建议 `DispatchQueue.main.async` 再 strip 一次

## 反模式

- 仅改 H5 polish.css 就认为双击放大镜已解决
- H5 `blockFastDoubleTap` 同时绑 **touchstart**（同次 tap 的 touchend 必被 preventDefault → 全局 click 失效，见 [[h5-deflavor-interaction-pitfalls-20260707]] §3）
- 只 Hot Reload H5 assets，未全量 Run 验证 Swift 变更
- 对全局 `input` 也禁 touch-callout（规范要求输入框保留 `auto`）

## Export 栅格化（同会话附带）

- SVG blob + 内嵌整帧 PNG → WKWebView 可能永不回调；应 **分层 canvas**（frame Image + 无 `<image>` 的 content SVG）
- bridge 传图优先 JPEG；加超时与即时 snack

## 导航

- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览与去风味双击-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-双击放大镜native补齐-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Swift-deflavor编译修复-20260707]]
