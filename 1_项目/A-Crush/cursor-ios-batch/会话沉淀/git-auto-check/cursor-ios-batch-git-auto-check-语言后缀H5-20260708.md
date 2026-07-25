# git-auto-check · 语言后缀新增 H5

> 日期：2026-07-08  
> 工作区：`/Users/ios-dev/Desktop/Chrome插件/git-auto-check`  
> 分支：`main`  
> 项目：Codeup 批量建仓 Chrome 扩展（非 `task.csv` 活跃包，归档沉淀）

## 需求

语言后缀下拉框新增 **H5** 选项，与既有 Flutter / OC / Swift 并列；仓库名规则不变：`<名称>-<语言>`，如 `app1-H5`。

## 改动

| 文件 | 说明 |
|------|------|
| `popup.html` | 插件弹窗 `#lang` 下拉新增 `<option value="H5">H5</option>` |
| `content.js` | 页面注入面板 `#cbLang` 下拉同步新增 H5 |

两处选项需保持一致（弹窗注入配置 → content 面板渲染同一套枚举）。

## Git

| Commit | 说明 |
|--------|------|
| `8c0a529` | feat(popup): 语言后缀下拉框新增 H5 选项 |
| `53063a9` | feat(content): 页面注入面板语言后缀新增 H5 选项 |

- `/hukess-commit`：按 UI 入口拆成 2 次提交（中文 message）
- 推送：`main` → `git-auto-check/main`（`7e21838..53063a9`）

## 远程

- Codeup：`https://codeup.aliyun.com/6366640f0cd435624679b545/git-auto-check.git`

## 导航

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-git-auto-check]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
