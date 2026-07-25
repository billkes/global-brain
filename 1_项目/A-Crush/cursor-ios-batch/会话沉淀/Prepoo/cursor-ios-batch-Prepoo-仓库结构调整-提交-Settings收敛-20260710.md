# Prepoo · 仓库结构调整 · 拆分提交推送 · Settings 收敛

> 日期：2026-07-10  
> 产出：`/Users/ios-dev/Desktop/Prepoo-Swift/`（h5_swift_shell）  
> 远程：`https://codeup.aliyun.com/6366640f0cd435624679b545/linlin/Prepoo-Swift.git`  
> 批次：`task.csv` → Prepoo（活跃）

## 背景

Prepoo 本地仓库误将 `.git` 放在 `Prepoo/` 子目录（与 Quiloo-Swift、Hathoo-OC 规范不一致）；后续完成拆分中文提交并推送；收敛 Settings 内审核/调试入口。

## 1. 仓库根目录修正

### 错误结构

```
Prepoo-Swift/
  └── Prepoo/          ← .git 在此，索引路径为 h5/、ios/ 根级
```

### 正确结构（对齐 Quiloo-Swift / Hathoo-OC）

```
Prepoo-Swift/          ← .git 在此
  ├── .gitignore
  ├── .cursorignore
  └── Prepoo/          ← 项目代码，索引路径 Prepoo/h5/、Prepoo/ios/ …
```

| 项 | 内容 |
|----|------|
| 移动 | `Prepoo/.git` → `Prepoo-Swift/.git` |
| 新增 | 根 `.cursorignore`（`../*-Swift/`、`../*-OC/`、`../_reports/`） |
| 调整 | 根 `.gitignore` 中 H5 路径改为 `Prepoo/h5/...` |
| 索引 | 全部 tracked 路径加 `Prepoo/` 前缀 |

## 2. 拆分提交并推送（hukess-commit · 中文）

| Commit | 说明 |
|--------|------|
| `031619b` | chore: 调整仓库根目录至 Prepoo-Swift，对齐批次 Swift/OC 项目结构 |
| `9259956` | docs: 更新 Prepoo 产品文档与主题代码布局 |
| `4992e6a` | feat(h5): 落地 Calm Desk 设计系统并重构清单、提醒与预算页面 |
| `e2b46ef` | feat(ios): 重构 WebView 壳层并扩展音频录制与去风味 Bridge |
| `612bcad` | chore: 新增 iOS 构建脚本 |

推送：`git push -u origin main` → 成功（远程新建 `main` 分支）。

## 3. H5 启动命令（完整路径）

```bash
cd /Users/ios-dev/Desktop/Prepoo-Swift/Prepoo/h5 && npm run dev
```

iOS 壳局域网调试：

```bash
cd /Users/ios-dev/Desktop/Prepoo-Swift/Prepoo/h5 && npm run dev:ios
```

## 4. 审核默认数据（方案 · 未实现）

用户要求主要模块各 3–5 条默认数据、图片穿插；图片主体为 20–26 岁欧洲女性、穿着正常。

| 模块 | 建议条数 | 图片字段 |
|------|----------|----------|
| ListItem | 5 | `image`（3 条） |
| InventoryItem | 4 | `image`（2 条） |
| Expense | 4 | `receiptImage`（2 条） |
| Reminder | 5 | — |
| PriceNote | 3 | — |

**实现落点**：`Prepoo/h5/src/data/mockDemo.ts` + `h5/src/assets/demo/`（Agent 生成图 → base64）。

**注意**：Settings「Load Demo Data」已移除（见 §5）；若要做审核预填，应改为 **首装空库自动 seed** 或 **Import JSON 预置包**，而非恢复 UI 按钮。

## 5. Settings 收敛（移除 Plaza + Mock 加载）

用户要求移除广场页入口与 Mock 数据加载按钮。

| 移除项 | 原入口 |
|--------|--------|
| Load Demo Data | Settings → Demo |
| Desk bridge tools | Settings → Colophon |
| Plaza 彩蛋 | 版本号长按 2s / 连点 5 次 |

| 保留项 | 说明 |
|--------|------|
| Export / Import / Clear | 区块标题改为 **Data** |
| Legal | User / Privacy Agreement |
| 版本号 | 静态文案 `Prepoo v1.0.0` |

**代码改动**：

- `h5/src/views/me/SettingsView.vue` — 删 Demo/Plaza UI 与相关逻辑
- `h5/src/router/index.ts` — 删 `/plaza` 路由
- `h5/src/main.ts` — 删 `window.__prepooLoadMockDemo`
- `h5/src/vite-env.d.ts` — 删对应 Window 类型

**未删文件**（无入口，可后续清理）：`PlazaView.vue`、`mockDemo.ts`、`loadMockDemo()`。

## 6. 与同日会话的关系

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-git保存启动图广场音频-20260710]] — 曾 **恢复** Plaza 入口；本会话 **移除** 用户可见入口（方向反转，以本会话为准）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Prepoo/cursor-ios-batch-Prepoo-h5-swift-glass-plaza-iap-20260710]] — Plaza/IAP 初版

## 验收

| 检查 | 期望 |
|------|------|
| 仓库结构 | `Prepoo-Swift/.git` 存在；`Prepoo/.git` 不存在 |
| `git ls-files` | 路径均以 `Prepoo/` 或根配置开头 |
| Settings | 无 Load Demo Data、无 Desk bridge tools |
| `#/plaza` | 不可达 |
| 远程 | `origin/main` 已推送 |

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
