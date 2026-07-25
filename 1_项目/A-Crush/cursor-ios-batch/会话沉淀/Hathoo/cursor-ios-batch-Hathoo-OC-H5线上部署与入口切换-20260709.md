# Hathoo OC · H5 线上部署与壳入口切换

> 日期：2026-07-09  
> 产出：`output/Hathoo-OC/Hathoo/` · `h5EntryUrl` 切 prod  
> 批次：`task.csv` → Hathoo（已归档 · h5_oc_shell）

## 背景

用户将 `h5_site/` 部署至 `https://test.darin.beauty/hathoo/hahv_entry.htm`，要求替换壳加载 URL。

## 部署约定

| 项 | 值 |
|----|-----|
| 线上 entry | `https://test.darin.beauty/hathoo/hahv_entry.htm` |
| 上传方式 | `h5_site/` **内容** → 服务器 `/hathoo/` 根（非嵌套 `h5_site/` 目录） |
| 必传文件 | `hahv_entry.htm` · `hahv_legal_bundled.js` |

## 壳侧替换

| 文件 | 变更 |
|------|------|
| `本包登记信息.json` | `h5EntryUrl` / `h5EntryUrlProd` → 完整 entry URL |
| `Hathoo/register.json` | 同上（打进 App 包） |
| `HahvHostController.m` | fallback 同步 prod entry |

**保留**：`h5EntryUrlDev` 仍为局域网 `192.168.11.74:8080/hahv_entry.htm`（本地静态服调试）。

## 验收

1. 浏览器打开 prod entry → Splash / Welcome
2. **Stop → 全量 Run** 重装 App → 不再请求 LAN IP
3. Settings 长按版本号 3s → Plaza Bridge 可用

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
