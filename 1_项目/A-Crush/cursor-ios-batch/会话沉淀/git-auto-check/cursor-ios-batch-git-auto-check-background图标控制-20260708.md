# git-auto-check · background 图标按页面启用

> 日期：2026-07-08  
> 工作区：`/Users/ios-dev/Desktop/Chrome插件/git-auto-check`  
> 分支：`main`  
> 项目：Codeup 批量建仓 Chrome 扩展（归档包）

## 背景

用户反馈 `background.js` Service Worker 报错；清理扩展错误并重新加载后恢复正常。顺带将图标启用逻辑从 per-tab `enable/disable` 改为 MV3 官方 `declarativeContent` 方案。

## 问题与结论

| 现象 | 结论 |
|------|------|
| Service Worker 控制台历史报错 | 旧错误残留；`chrome://extensions` 清错 + 重载扩展即可，非当前代码必现 |
| per-tab `chrome.action.enable/disable` | Chromium 已知视觉/状态问题；改用 `ShowAction` 更稳 |
| 全局 `chrome.action.disable()` + `ShowAction` | 二者冲突，Codeup 页图标仍灰；**应去掉全局 disable** |
| 规则对象含 `id` 字段 | `declarativeContent` Rule 不支持，会导致 `addRules` 失败 |

## 最终实现

**manifest.json**

- 新增权限：`declarativeContent`

**background.js**

- `PageStateMatcher`：`hostEquals: codeup.aliyun.com` + `schemes: ['https']`
- `ShowAction`：匹配页启用图标，非匹配页自动变灰
- `setupDeclarativeContent()`：Promise 包装 `removeRules` → `addRules`，检查 `chrome.runtime.lastError`
- 标题：`onUpdated` / `onActivated` 按 `pendingUrl || url` 更新 tooltip
- 容错：`Promise.allSettled`、`setTitle` try/catch、标签关闭 catch

## Git（本地，未推送）

| Commit | 说明 |
|--------|------|
| `dd2f75a` | chore(manifest): 新增 declarativeContent 权限 |
| `b99a822` | fix(background): 使用 declarativeContent 按页面控制扩展图标 |

## 关联会话

- 同包 H5 后缀：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/git-auto-check/cursor-ios-batch-git-auto-check-语言后缀H5-20260708]]

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-git-auto-check]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
