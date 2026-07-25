# Hathoo · 真机首启网络权限 + 局域网 H5 调试

> 日期：2026-07-09  
> 产出：`output/Hathoo-OC/Hathoo/Hathoo/HahvHostController.m` · `register.json` · `Info.plist`  
> 批次：`task.csv` → Hathoo（已归档 · h5_oc_shell）· **已验收通过**

## 背景

真机首次启动弹出「是否允许使用无线数据/网络」时，壳已在 `viewDidLoad` 执行 `loadRequest`；用户点允许前请求失败，旧逻辑只出 Retry、不自动重载。

## 根因

| 项 | 说明 |
|----|------|
| **时序** | 系统网络授权弹窗阻塞期间，`WKWebView` `didFailProvisionalNavigation`（`NSURLErrorDataNotAllowed` 等） |
| **旧行为** | 失败即 `hahvShowRetryPanel`，无 `NWPathMonitor` / 回前台重试 |
| **真机 dev URL** | `127.0.0.1` 指向手机本机，非 Mac 静态服；须写 Mac 局域网 IP |
| **URL 策略** | 用户要求**不做真机/模拟器分支**；发版前手动改 `h5EntryUrl` 为 prod |

## 修复

### 1. 首启网络自动重试（保留）

- `NWPathMonitor`：未就绪显示 `Waiting for network…`，暂缓 `loadRequest`
- 瞬时错误（`DataNotAllowed` / 断网 / 超时）自动重试 ≤4 次
- `UIApplicationDidBecomeActive`：用户点完系统弹窗后自动再拉
- 忽略 `NSURLErrorCancelled` / WebKit 102
- 链接 `Network.framework`

### 2. URL 只读 `h5EntryUrl`（按用户要求收敛）

- 删除 `TARGET_OS_SIMULATOR` · `h5EntryUrlProd/Dev` 分支 · `hahvIsLoopbackURL`
- `hahvLoadRegister` 仅读 `register.json` → `h5EntryUrl`
- fallback 与登记同步

### 3. 真机局域网调试（本机 Mac mini）

| 项 | 值 |
|----|-----|
| Mac `en0` | `192.168.11.74`（`ipconfig getifaddr en0`） |
| **当前 `h5EntryUrl`** | `http://192.168.11.74:8080/hahv_entry.htm` |
| 静态服 | `cd h5_site && python3 -m http.server 8080 --bind 0.0.0.0` |
| ATS | `Info.plist` 增加 `192.168.11.74` 明文 HTTP 例外（另有 `NSAllowsLocalNetworking`） |

### 4. 发版 checklist

1. 部署 `h5_site/` → `https://test.darin.beauty/hathoo/`
2. `register.json` + `本包登记信息.json` 的 `h5EntryUrl` 改为 prod
3. 删 App 冷启动验证首启网络弹窗后可自动进入

## 验收

- 用户确认：**已解决**
- 真机：首启允许网络后无需手点 Retry 即可加载
- Safari 预检：`http://192.168.11.74:8080/hahv_entry.htm` 可达

## 未改

- H5 业务逻辑
- prod URL 部署（`h5EntryUrlProd` 仍为备忘，壳不读）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC本地调试蓝屏与双击去风味-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
