# h5-shell · CDN 真机 Load timeout 与 -999 误报（20260714）

> 跨项目通用 · 来源：Rolioo-Swift 切 prod 后真机验证  
> 适用：`h5_swift_shell` / `h5_oc_shell` · Native 硬编码 **CDN prod URL** + Vite singlefile monolith

## 现象

| 日志 / UI | 含义 |
|-----------|------|
| `[App] Loading remote H5: https://test.darin.beauty/{slug}/` | 壳加载 CDN prod |
| `[App] Load timeout, showing retry` | **12s 内未收到 `shellReady`** → offline 重试页 |
| `NSURLErrorDomain error -999` | **请求被取消**（`stopLoading()` 副作用，**非根因**） |
| 模拟器正常 · 真机蜂窝失败 | CDN 可达（curl 200），但 **下载+解析 ~450KB monolith 慢** |

## 根因（按优先级）

1. **provisional timeout 与 `didFinish` 竞态**  
   - 旧逻辑：`loadTimeout=12s` 从 **load 开始**计时，与 `didFinish` 后 `shellReadyFallback=4s` **并行**  
   - `didFinish` 只代表 HTML 下完，**inline JS（Vue bundle）仍在执行**  
   - 真机蜂窝：下载 454KB + WKWebView 解析常 **>12s** → 超时先触发 → `stopLoading()` → **-999**

2. **CDN monolith 体积**  
   - `h5_site/{slug}/index.html` singlefile 常 **400–500KB**  
   - 模拟器/Wi‑Fi dev 快；**真机 4G/5G 冷启动**慢一个数量级

3. **`-999` 是误报**  
   - `showConnectionErrorState()` → `webView.stopLoading()` 取消进行中的导航  
   - 日志 `Navigation failed: … error -999` **不代表 CDN 挂了**

4. **`reloadIgnoringLocalCacheData`**  
   - 每次冷启动强制全量下载 monolith，加剧真机超时

## 修复（20260714 起 · 厂包模板 + gate）

| 项 | 做法 |
|----|------|
| `loadTimeout` | **30s**（仅 **provisional**：HTML 都下不来才 offline） |
| `shellReadyFallback` | **8s**（`didFinish` 后给 JS 启动时间） |
| `mainFrameDidFinish` | `didFinish` 时 **取消** provisional timeout，改靠 fallback / `shellReady` |
| `-999` | `isBenignNavigationCancel` 忽略 `NSURLErrorCancelled` |
| 缓存策略 | 远程 `useProtocolCachePolicy`（非 `reloadIgnoringLocalCacheData`） |

**模板路径**：`data/static/templates/swift_shell/…/WebShellViewModel.swift` · `WebViewController.swift`  
**Gate**：`scripts/batch/native_dev_network.py`

## 检测

```bash
cd h5-shell-pipeline
./run.sh h5-post output/{App}-Swift/{App}   # native_dev_network gate
rg 'mainFrameDidFinish|loadTimeout: TimeInterval = 30' <工作区> --glob '*WebShellViewModel.swift'
rg 'useProtocolCachePolicy|isBenignNavigationCancel' <工作区> --glob '*WebViewController.swift'
curl -sI "https://test.darin.beauty/{slug}/" | head -5   # 须 HTTP 200
wc -c <工作区>/h5_site/{slug}/index.html               # 关注 monolith 体积
```

## 加工修复（单包 · 编组 B 切 prod 后）

1. 合并最新 `WebShellViewModel` + `WebViewController`（上表五项）  
2. `npm run build:deploy` → 上传 `h5_site/{slug}/` 到 CDN  
3. Native 硬编码 prod URL（与 `本包登记信息.json` 一致）  
4. **Xcode 重编** → **真机冷启动**验证（非仅模拟器）  
5. 仍慢：考虑拆分 bundle / 提前 inline `shellReady`（Vue 启动前）

## 与 Vite dev timeout 的区别

| 场景 | 见 |
|------|-----|
| LAN `5174` 冷启动 / ATS | [[2_领域/cursor-ios-batch-流水线/h5-shell-Vite冷启动offline-pitfalls-20260714]] |
| CDN prod 真机 | **本文** |

## 导航

- 编组 B：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]]
- 编组 G 真机：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组G-xcodebuild编译/SKILL]]
- Rolioo 案例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Rolioo/会话-Rolioo-CDN真机Load-timeout-20260714]]
