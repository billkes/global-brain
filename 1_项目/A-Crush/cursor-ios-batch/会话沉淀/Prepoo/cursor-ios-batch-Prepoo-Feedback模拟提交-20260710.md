# Prepoo · Feedback 模拟提交

> 日期：2026-07-10  
> 工作区：`/Users/ios-dev/Desktop/Prepoo`  
> 路由：`/app/me/feedback` · `FeedbackView.vue`  
> 触发：`/Prepoo/hukess-start` → 去邮箱 · 假请求 → `/Prepoo/hukess-end`

## 背景

用户截图反馈 **Me → Feedback** 页仍提供 **Email (optional)** 输入框；提交行为与 `PRODUCT.md` / 功能文档「模拟提交、不上传数据」不一致——原生侧曾走 `MFMailComposeViewController`。

## 需求

1. 页面**不提供邮箱**字段  
2. 提交时走**假请求**（加载态 + 延迟后成功），不真发邮件、不传服务器  

## 交付摘要

### 1. H5 页面（`FeedbackView.vue`）

| 改前 | 改后 |
|------|------|
| Description + Email (optional) + Submit | 仅 Description + Submit |
| 仅 `isNativeApp()` 时调 bridge | **始终**调 `sendFeedback` |
| 无统一加载反馈 | `Sending...` → 成功文案 |

成功文案保持：`Thanks! Your feedback was recorded locally (simulated).`

### 2. Bridge（`h5/src/services/bridge.ts`）

`sendFeedback` 分支：

- **Native**：仍走 `callNative('sendFeedback')`（Plaza 验桥可用）  
- **Web**：`setTimeout(600ms)` 后返回 `{ success: true }`  

### 3. iOS 原生（`WebBridgeHandler.swift`）

`handleSendFeedback` 改为：

- 校验 payload 为 `[String: Any]`  
- `asyncAfter(0.6s)` 后 `sendSuccess(["success": true])`  
- **移除** `FeedbackMailComposer` 调用与 `mailComposer` 属性  

`FeedbackMailComposer.swift` 文件保留于工程，当前无引用。

### 4. Plaza 测试页

`PlazaView.vue` 的 Send Feedback 用例去掉 `email` 字段，与页面一致。

## 关键文件

```
Prepoo/h5/src/views/me/FeedbackView.vue
Prepoo/h5/src/services/bridge.ts
Prepoo/h5/src/views/PlazaView.vue
Prepoo/ios/Prepoo/Bridge/WebBridgeHandler.swift
```

## 设计决策

- **与隐私/协议对齐**：`legal.ts` · `Prepoo Privacy Agreement.md` 已声明 feedback 为 simulated flow  
- **保留 `FeedbackPayload.email?`**：类型可选字段不动，避免破坏其他桥接调用方  
- **600ms 延迟**：Web / iOS 统一体感，避免「瞬成功」不像请求  

## 未做

- [ ] 删除或归档未使用的 `FeedbackMailComposer.swift`（当前仅去引用，未删文件）  
- [ ] Feedback 可选截图（`PRODUCT.md` 提及；本页 v1 仍无附件 UI）  

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
