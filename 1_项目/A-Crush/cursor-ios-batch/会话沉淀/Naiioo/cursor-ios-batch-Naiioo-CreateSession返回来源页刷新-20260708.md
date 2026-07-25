# Naiioo — Create Session 返回来源页并刷新（2026-07-08）

> 活跃包 · `h5_shell` · 前缀 `zsnar` · 路由 `#/ledger/new`

## 需求

New Session 页点击 **Create Session** 成功后：

1. 返回上一级页面（等同左上角 back），**不要**进入 `#/ledger/:sessionId` 详情
2. 返回后列表 / KPI / Insights 等须**重新渲染**，使新建 session 立即可见

## 原行为

`submitCreateSession` → `doCreate()` 末尾：

```js
router.navigate('#/ledger/' + session.id);
```

创建后强制进详情，且与产品预期「回到来源列表」不符。

## 修复演进

### 第一版：`history.back()`

与 `data-action="back"` 一致，可回到 Ledger / Insights / Compare 等来源页。

**问题**：仅 pop 历史栈时，部分 WebView 场景下 `hashchange` 不可靠，上一页 DOM 不重建，`store.sessions` 已写入但 UI 仍显示旧列表。

### 第二版：记录来源 hash + `router.navigate(replace)`

对齐同文件内 `submitSaveRef`（→ `#/inspiration`）与 `confirmDeleteSession`（→ `#/ledger`）的「显式导航 + replace」模式。

**进入 New Session 时**（`router.navigate`，目标 `/ledger/new` 且非 replace）：

```js
this._sessionNewReturn = location.hash || '#/ledger';
```

保留完整 hash（含 `?status=`、`compare?ids=` 等 query）。

**创建成功后**（`doCreate`）：

```js
var backHash = router._sessionNewReturn || '#/ledger';
router._sessionNewReturn = null;
router.navigate(backHash, true);
```

`location.replace` 变更 hash → 触发 `hashchange` → `router.dispatch()` → 从 `store.sessions` 全量重绘来源页。

## 改动文件

| 文件 | 改动 |
|------|------|
| `assets/zsnar_vault/zsnar_panels/zsnar_core.js` | `router._sessionNewReturn`；`navigate` 入栈记录；`doCreate` 返回来源页 |

## 验证

- Ledger → New Session → Create → 回到 Ledger 列表，新 session 出现
- Insights → Log visit → Create → Insights KPI / Recent Trail 计数更新
- Compare → Create first session → Create → 回到 Compare 页
- 带 filter query 的 Ledger（如 `?status=upcoming`）返回后 filter 状态保留且列表刷新

## 关联会话

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Naiioo/cursor-ios-batch-Naiioo-Ledger数据模型-NewSession与语音播放-20260708]] — New Session 页结构与双存储模型

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
