# Stoioo：Sessions 列表美化 · AppBar 多 action · FAB（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · S08 Sessions Tab · `navigation/app_bar` · `feedback/skeleton`

## 1. Sessions 列表 catalog card（方案 A）

### 现象

Tab2 仍为 `list-row` + 绿点 + `5 players · 0/8`，右侧留白大，与 Scripts catalog card / Archive card 层级不一致。

### 修复

**`renderSessionCatalogCard(s)` + CSS `panel-card--session`**

| 区块 | 内容 |
|------|------|
| Kicker | `formatDateEnglish(createdAt)` |
| 标题行 | night title + chevron |
| Teaser | 关联剧本名 `getScript(ad.scriptId).title` |
| Progress | 4px 条 + `Checklist done/total` |
| Meta pills | players · scenes · `adaptRuntimeSec` 时长 |

**列表**：`renderSessions()` 改 forEach 卡片；去掉 item 间 `divider`。

**骨架屏**：`skeletonSessionRow` → `skeletonSessionCard`（kicker + title + teaser + progress + pill×2）；`min-height: 108px`。

---

## 2. AppBar 多 action 覆盖 bug

### 现象

Sessions 传 `settings:true` + `trailing`（新建 timer），有数据后 header 只剩 Settings（太阳），新建入口消失。空态仍有内容区 `Plan Your First Night`。

### 根因

`appBar()` 中 `settings` / `filter` 对 `right` **赋值覆盖**，非叠加：

```javascript
var right=o.trailing||'';
if(o.settings) right='...settings...';  // 覆盖 trailing
if(o.filter) right='...filter...';      // 再覆盖
```

Scripts / Archive 同理：`filter + settings` 仅显示 filter。

### 修复

- 右侧改为 `header__actions` 容器，顺序：**filter → trailing → settings**
- Sessions：timer（新建）+ settings 并存

---

## 3. Sessions FAB

### 时机

有 session 数据时，Tab 根页主操作「新建 Game Night」需常驻；空态仍用内容区 CTA，**不显示 FAB**。

### 实现

- `sessionFabHtml()` · class `c-rvszp-fab`
- 位置：`bottom: calc(20px + tabdock-h + safe-bottom)`，Tab dock 上方右侧
- 动作：`data-route="/sessions/new"` · icon `rvszp-mark-timer`
- 与 header timer 双入口（header 修复后 + FAB 增强发现性）

---

## 组件规范落盘

| 文件 | 变更 |
|------|------|
| `navigation/app_bar.md` | §多 action 叠加 · Sessions FAB |
| `feedback/skeleton.md` | Sessions 变体 `session-card` 替换 `run-row` |

## 反模式

- Tab 列表仅 `list-row` 一行 meta（S08 信息密度不足）
- `appBar` 多 flag 互斥覆盖 trailing/settings
- 有数据 Tab 根页无新建入口（仅空态 CTA）

## 验收

- Sessions 列表：日期 kicker + 进度条 + pills
- Header：timer + settings 同时可见
- 有数据：右下角 FAB；空态：无 FAB，有 Plan Your First Night

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Scripts列表item美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-Tab根页AppBar-solid底色-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Stoioo/cursor-ios-batch-Stoioo-NewGameNight表单美化-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
