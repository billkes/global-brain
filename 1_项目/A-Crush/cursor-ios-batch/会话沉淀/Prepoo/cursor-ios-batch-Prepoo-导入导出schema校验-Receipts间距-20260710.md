# Prepoo · 导入导出 schema 校验 · Receipts 间距修复

> 日期：2026-07-10  
> 工作区：`/Users/ios-dev/Desktop/Prepoo`  
> 触发：Settings 导入导出规则问答 → schema 校验实现 → Receipts 页间距修复 → `/Prepoo/hukess-end`

## 背景

用户在 **Settings** 截图下询问 Import/Export 规则与实现；追问是否有 schema 校验（原仅 `children`/`lists`/`items` 三数组粗检）；随后反馈 **Budget → Receipts** 页底部表单间距异常（按钮贴输入框、与空状态区过近）。

## 一、Settings 导入导出（问答结论）

### 实现定位

| 功能 | 作用 |
|------|------|
| Export JSON | IndexedDB 全量快照 → JSON，iOS 走 `shareText` 分享面板 |
| Import JSON | 全量覆盖本地数据（先清空再写入） |
| Clear All Data | 清空 IndexedDB + 删除 `SETUP_KEY` → 回 `/setup` |

### 改前规则（粗校验）

- 文件类型：`.json`
- 导入前 confirm：替换本机全部数据
- 校验：仅要求顶层 `children`、`lists`、`items` 为数组
- 导出含 `version: 1`、`exportedAt`；导入**不检查** version
- 导出**未包含**：`priceNotes`、`rituals`
- 图片 base64 随 item/expense 一并导出（无轻量导出选项）

### 关键文件（改前）

- `h5/src/views/me/SettingsView.vue` — UI 与 import/export 触发
- `h5/src/services/storage.ts` — `exportAllData` / `importAllData`

## 二、严格 schema 校验（已实现）

### 新增 `h5/src/utils/exportSchema.ts`

| 校验层 | 内容 |
|--------|------|
| 顶层 | `version === 1`；`exportedAt` 可选 ISO 字符串 |
| 结构 | `children`/`lists`/`items` 必填数组；其余 store 可选，缺省 `[]` |
| 字段 | 各实体必填字段、枚举、数字、布尔、日期 `YYYY-MM-DD`、`audioNote`/`wallet.usage` 嵌套 |
| 唯一性 | 各集合内 `id` 不重复 |
| 引用 | `activeChildId`、`item.listId`、`trip.itemIds`、`expense.itemId`、`reminder.linked*` 等外键必须存在 |

错误格式：`Invalid Prepoo backup: <路径> <原因>`

### 修改 `storage.ts`

- 导出使用 `EXPORT_VERSION` 常量
- 导入：`JSON.parse` 失败 → 单独报错；通过 `validateExportBundle()` 后才写 IndexedDB
- 移除原 `isExportBundle` 三数组粗检

### 设计决策

- **不引入 Zod 等依赖**：手写校验，与现有 TypeScript 类型对齐
- **旧备份**：`version !== 1` 或字段不全将被拒绝（预期行为；需 migration 可另开任务）

## 三、Receipts 页间距修复

### 现象

- 「Choose Photo / Take Photo」与「Receipt note」输入框**零间距**
- 「Attach receipt」与上方空状态卡片过近
- 双按钮未撑满整行，与全宽输入框不对齐

### 根因

1. PhotoAttach 与 input 之间**缺少 `form-label`**（其他页如 Log Expense 用 label 的 `margin-top: 16px` 撑间距）
2. `empty-state` 的 `margin-bottom` 与 `form-label` 的 `margin-top` **margin 塌陷**，实际仅 ~24px
3. `PhotoAttach` 按钮未 `flex: 1`

### 修复

**`ReceiptsView.vue`**

- 底部表单包入 `<section class="receipt-form">`，`border-top` + `padding-top: 24px` 与列表区分
- 「Attach receipt」改为 `section-title`；输入前补 `form-label`「Receipt note」
- 移除 scoped `.btn { margin-top: 16px }`，沿用全局 `btn--block` 24px

**`PhotoAttach.vue`（全局）**

- `.photo-attach__actions .btn { flex: 1; min-width: 0; }` 等宽铺满

## 关键文件

```
Prepoo/h5/src/utils/exportSchema.ts          # 新增
Prepoo/h5/src/services/storage.ts            # 导入导出接入校验
Prepoo/h5/src/views/budget/ReceiptsView.vue  # 间距
Prepoo/h5/src/components/PhotoAttach.vue     # 按钮等宽
```

## 未做

- [ ] 导出纳入 `priceNotes` / `rituals`
- [ ] 轻量导出（剥离 base64 图片）— `功能文档.md` 曾提及，仍未实现
- [ ] 旧版备份 migration 层
- [ ] 跨项目 H5 表单间距写入 `2_领域/` pitfalls（本包单次，暂留会话）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
