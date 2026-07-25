# Naiioo · WKWebView 键盘 accessory 去风味

> 2026-07-08 · 活跃包 · `output/Naiioo-H5/Naiioo/`

## 背景

Simulator 验收 Save Reference 页：聚焦 TITLE 输入框时，键盘上方出现 iOS 原生 prev/next/done 灰条（Input Accessory View）。用户追问其他页面输入框是否也有此问题。

## 现象

- 聚焦 H5 `<input>` / `<textarea>` 时，底部额外出现系统导航工具条（↑ ↓ ✓）
- 非 H5 UI，为 WKWebView 默认 form navigation accessory

## 根因

| 层 | 说明 |
|----|------|
| iOS 壳 | Naiioo Runner 未实现 `*WebViewDeflavor`，WKWebView 保留默认 `WKContentView.inputAccessoryView` |
| 范围 | **全 App 所有输入框**，非单页问题 |

## 全包输入框清单

| 页面 | 路由 | 控件 ID |
|------|------|---------|
| Inspiration 搜索 | `#/inspiration` | `zsnar-inspiration-search` |
| Save Reference 标题 | `#/inspiration/:id/save` | `zsnar-save-title` |
| New Session 备注 | `#/ledger/new` | `zsnar-session-notes` |

Salon / Slot / Shade 为 wheel picker，不触发键盘。

## 修复

### iOS 壳（主修复）

**新建** `ios/Runner/ZsnarWebViewDeflavor.swift`：

| 项 | 做法 |
|----|------|
| accessory strip | `class_replaceMethod` → `WKContentView.inputAccessoryView` 返回 `nil` |
| 晚加载兜底 | `WKWebView.init` swizzle 内再次 `stripKeyboardAccessoryView()` + 遍历子视图 `*ContentView*` 类名 patch |
| 双击 zoom | 禁用 scrollView 内 `numberOfTapsRequired == 2` 手势；swizzle `addGestureRecognizer` |
| **禁止** | `isTextInteractionEnabled = false`（阻断 input 键盘） |

**AppDelegate.swift**：`didFinishLaunchingWithOptions` 最早行调用 `ZsnarWebViewDeflavor.install()`。

**project.pbxproj**：注册新 Swift 源文件。

### H5 附带（键盘滚入可见区）

**zsnar_core.js**：`bindKeyboardAvoid()` 触发范围扩展为 `/inspiration`（原仅 `/ledger/new` 与 `/save`）。

## 验证

```bash
cd Naiioo && flutter build ios --simulator --no-codesign
# ✓ Built build/ios/iphonesimulator/Runner.app
```

- [ ] Stop → 全量 Run（Swift 变更 Hot Reload 无效）
- [ ] 上述 3 处输入框聚焦：键盘正常、无 prev/next/done 条
- [ ] 输入仍可键入（未设 `isTextInteractionEnabled=false`）

## 关联

- 跨包共性：[[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §4
- 双击放大镜：[[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]
- kit：`data/static/component_kit/shell/webview_host.md`

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
