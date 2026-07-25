# Prepoo · 去风味 · v1 占位补齐 · 业务语音备注

> 日期：2026-07-10  
> 工作区：`/Users/ios-dev/Desktop/Prepoo`  
> 触发：`/Prepoo/hukess-start` → 占位审计与 Phase 计划 → Phase 1–2 落地 → 业务音频设计 → `/Prepoo/hukess-end`

## 背景

单次长会话串联四条线：H5/iOS **去风味**验收修复、**占位页**梳理与砍补计划、**Phase 1–2** 单机闭环实现、**业务语音备注**合理接入（非 Plaza 测试）。

## 1. 去风味（hukess-start）

### 现象

- 输入框聚焦底部出现 WKWebView 系统 **prev/next/done** 灰条（Input Accessory）
- 滚动区露出 **系统滚动条风味**
- 输入框自带 web/系统外观

### 修复

| 层 | 文件 | 要点 |
|----|------|------|
| **H5** | `h5/src/styles/global.css` | 全局隐藏 scrollbar；非输入区禁 touch-callout；`appearance:none` |
| **H5** | `h5/src/services/deflavor.ts` | 全站 `spellcheck/autocorrect` off；聚焦滚入可见区 |
| **iOS** | `ios/Prepoo/Bridge/PrepooWebViewDeflavor.swift` | swizzle `WKContentView.inputAccessoryView`→nil；禁双击 zoom；隐藏 scroll indicator |
| **iOS** | `PrepooApp.swift` · `WebViewController.swift` | 启动 `install()`；`didFinish` 再 `apply()` |

**禁止**：`isTextInteractionEnabled=false`（阻断键盘输入，见 [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §4）。

**验证**：iOS Clean Build Run；聚焦任意 input 无 accessory 条、可键入。

## 2. 占位审计与砍补策略

### 原 🚧 空壳（8 页）

Categories · Inventory · Reuse · Compare · Price Notes · Budget Calendar · Remind Calendar · Prep Rituals

### 决策

| 动作 | 项 |
|------|-----|
| **删除** | Compare · Price Notes · Budget Calendar · Remind Calendar · Rituals（路由+vue） |
| **补齐** | Categories · Inventory · Reuse · JSON Import · 照片 · 孩子编辑删除 · Hub Today 可点 |
| **不做** | 系统推送 · JSON 外云同步 · Feedback 真发邮件 |

## 3. Phase 1–2 落地

### Phase 1

| 模块 | 实现 |
|------|------|
| **Import** | `storage.importAllData` + Settings Import JSON（confirm 后全量恢复含 wallet） |
| **照片** | `PhotoAttach.vue` → Add Item / Item Detail / Log Expense / Receipts |
| **Receipts** | 真图墙，expenses.`receiptImage` |
| **孩子** | `ChildProfileView` 编辑 + `deleteChild` 级联删关联数据 |
| **Hub** | Today's Due `router-link`（reminder / list item）；`useDueItems` 补 `listId` |
| **清理** | Remind chip 去掉 Calendar/Rituals |

### Phase 2

| 页面 | 实现 |
|------|------|
| **Categories** | `CategoryBoardView` 7 类卡片 + `CategoryItemsView` |
| **Inventory** | Owned 清单项 + Vault 独立增删（`inventory` store） |
| **Reuse** | 按 `reuseChoice` 筛选；Lists 首页 chip |

**构建**：`cd h5 && npm run build` ✓

## 4. 业务语音备注（非 Plaza）

### 设计原则

- **场景**：家长腾手记录到期事项 / 物资备注
- **可选**：保留文字 Notes，语音补充
- **本地**：`AudioNote` base64 存 IndexedDB，随 Export/Import
- **权限按需**：点 Record 才申请麦克风
- **不泛滥**：不接 Feedback / Budget / Hub

### 接入点

| 页面 | 能力 |
|------|------|
| `ReminderEditorView` | 新建时可录 |
| `ReminderDetailView` | 播放；无则「Add Voice Note」 |
| `ItemDetailView` | 物资条目录/播/删 |

### 新增

- `AudioAttach.vue`（录/停/播/重录/删，最长 **90s**）
- `utils/audio.ts` · 类型 `AudioNote` on `Reminder` / `ListItem`
- `Info.plist` · `legal.ts` 麦克风文案改为业务语音备注

### 音频能力分布

| 区域 | 用途 |
|------|------|
| **业务** | Remind + Lists Item（上文） |
| **Plaza** | `#/plaza` Bridge 诊断矩阵（不变） |

## 关键文件（本会话 touch）

```
Prepoo/h5/src/styles/global.css
Prepoo/h5/src/services/deflavor.ts
Prepoo/h5/src/services/storage.ts          # importAllData · deleteChild 级联
Prepoo/h5/src/components/PhotoAttach.vue
Prepoo/h5/src/components/AudioAttach.vue
Prepoo/h5/src/utils/audio.ts
Prepoo/h5/src/views/lists/CategoryBoardView.vue
Prepoo/h5/src/views/lists/CategoryItemsView.vue
Prepoo/h5/src/views/lists/InventoryView.vue
Prepoo/h5/src/views/lists/ReuseView.vue
Prepoo/h5/src/views/me/SettingsView.vue
Prepoo/h5/src/views/me/ChildProfileView.vue
Prepoo/h5/src/views/hub/HubView.vue
Prepoo/h5/src/views/remind/ReminderEditorView.vue
Prepoo/h5/src/views/remind/ReminderDetailView.vue
Prepoo/ios/Prepoo/Bridge/PrepooWebViewDeflavor.swift
Prepoo/ios/Prepoo/Info.plist
```

## 未做 / 后续

- [ ] Reminder **编辑已有记录**路由（仍仅 new + detail）
- [ ] `Prepoo Privacy Agreement.md` 独立 md 与 `legal.ts` 麦克风条文同步（当前仅改 legal.ts）
- [ ] PRODUCT.md §路由表与 §2.2「语音附件」表述更新
- [ ] 真机：Export→Import 含语音/图片闭环验收

## 关联

- [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]] §4 accessory
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] 滚动条
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-h5-swift-glass-plaza-iap-20260710]] Plaza/IAP 前序
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-Reminder详情页补充-20260710]] Remind 详情 UI 前序

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
