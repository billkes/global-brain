# Pawioo · 双击放大镜 native 层补齐

> 2026-07-07 · 用户确认已修复

## 现象

任意页面快速双击出现 iOS 文本放大镜（loupe），H5 CSS/JS 守卫无效。

## 根因

`PaaowWebViewDeflavor` 已 swizzle `WKWebView.init` 并禁用 scrollView 双击手势，但 **遗漏** `configuration.preferences.isTextInteractionEnabled = false`（iOS 14.5+）。WKWebView 原生文本交互仍会触发双击放大镜。

H5（`paaow_baseline.css`、`paaow_entry.htm`）与 Flutter `enableZoom(false)` 此前已就绪，不足以单独根治。

## 修复

**文件**：`Pawioo/ios/Runner/PaaowFlutterViewController.swift`

| 改动 | 说明 |
|------|------|
| swizzle 内 `isTextInteractionEnabled = false` | 关闭 WK 原生文本选区 / 放大镜 |
| `apply(to:)` 延迟二次 strip double-tap | WebKit 首帧布局后可能再挂载双击缩放手势 |

完整三层见 [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]。

## 验证

- Stop → 全量 Run（Swift 变更 Hot Reload 无效）
- 非输入区快速双击：无放大镜
- `input` / `textarea`：仍可编辑

## 关联会话

- 同主题设计稿：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览与去风味双击-20260707]]
- 去风味交互基线：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-H5去风味与交互修复-20260707]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-双击放大镜-pitfalls-20260707]]
- [[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
