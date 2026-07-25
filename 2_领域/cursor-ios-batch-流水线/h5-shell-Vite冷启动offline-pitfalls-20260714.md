# h5-shell · Vite 冷启动 Load timeout 与局域网调试（20260714）

> 跨项目通用 · 来源：Teavoo-Swift 加工  
> 适用：`h5_swift_shell` / `h5_oc_shell` · Native 硬编码 LAN + Vite dev

## 现象

| 日志 / UI | 含义 |
|-----------|------|
| `[App] Loading remote H5: http://192.168.x.x:5174/` | 壳加载 Vite dev |
| `[App] Load timeout, showing retry` | **12–25s 内未收到 `shellReady`** → offline 重试页 |
| **热更新 / Try again 后正常** | 非永久断网，多为 **冷启动竞态** 或 **ATS/首屏慢** |

WebKit 噪音（可忽略）：`Failed to resolve host network app id…` · `Unable to hide query parameters…`

## 根因（按优先级）

1. **`WebShellViewModel` 缺 `shellReady` fallback**  
   Vite 冷启动：HTML `didFinish` 很快，Vue/模块编译慢 → 旧壳死等 `shellReady` → timeout。  
   **厂包模板已含** `scheduleShellReadyFallback()`（`didFinish` 后 4s 撤 Veil）；旧产包未同步会复现。

2. **`Info.plist` 缺 ATS 局域网放行**  
   Swift 厂包模板曾无 `NSAllowsLocalNetworking`；OC 模板有。无 ATS 时 HTTP LAN 请求不稳定。

3. **`detect_lan_ip` 误用 Docker 172.x**  
   UDP 路由 trick 可能返回 `172.19.0.1`；应用 **en0 Wi‑Fi IP**（`ipconfig getifaddr en0`）。

4. **Associated Domains ≠ 局域网 HTTP**  
   不能写 `192.168.x.x`；本地 Vite 靠 **ATS**，Associated Domains 填 **prod 域 + localhost**（密码/深链备忘）。

5. **Vite 未跑 / IP 过期**  
   `npm run dev` 须常驻；换网后 `./run.sh h5-post <工作区> --sync-dev-url`（**勿加 `--fix`**，避免覆盖编组 A 真图）。

6. **Agent / sandbox 内 `--sync-dev-url` 落到 `127.0.0.1`**（20260717）  
   沙箱无法读 en0 → `detect_lan_ip()` 为 `None` → 回退 localhost；**真机调试无效**。须 **全网络/非 sandbox** 重跑 `--sync-dev-url`，确认 Native 与登记 JSON 为 `http://192.168.x.x:5174/`。

## 流水线修复（20260714 起）

| 项 | 路径 |
|----|------|
| `shellReady` fallback + 25s timeout | `swift_shell` → `*WebShellViewModel.swift` |
| **CDN-safe 加载**（`mainFrameDidFinish` · 30s/8s · 忽略 -999 · HTTP 缓存） | 同上 + `*WebViewController.swift` · gate `native_dev_network.py` |
| Veil `scaleAspectFill` | `*WebViewController.swift` |
| ATS + entitlements 模板 | `swift_shell` → `Info.plist` · `{AppName}.entitlements` · `project.yml` |
| `detect_lan_ip` 优先 en0 | `scripts/batch/h5_site_paths.py` |
| 产后 gate | `scripts/batch/native_dev_network.py` |
| 同步 dev URL + ATS | `./run.sh h5-post <工作区> --sync-dev-url`（无需 `--fix`） |

## 检测

```bash
cd h5-shell-pipeline
./run.sh h5-post output/{App}-Swift/{App}   # 含 native_dev_network gate
rg 'scheduleShellReadyFallback|shellReady fallback' <工作区> --glob '*WebShellViewModel.swift'
rg 'NSAllowsLocalNetworking' <工作区> --glob '**/Info.plist'
rg 'scaleAspectFill|scaleToFill' <工作区> --glob '*WebViewController.swift'
```

## 加工修复（单包）

1. 合并最新 `WebShellViewModel`（含 fallback）  
2. `Info.plist`：`NSAllowsLocalNetworking` + 当前 LAN IP exception  
3. `{App}.entitlements`：`webcredentials/applinks:{prod}` + `webcredentials:localhost`  
4. `./run.sh h5-post <工作区> --sync-dev-url`  
5. `cd h5 && npm run dev` → Clean Build 冷启动验证

## 与 CDN prod timeout 的区别

| 场景 | 见 |
|------|-----|
| **本文** · LAN `5174` 冷启动 / ATS | Vite dev |
| CDN prod 真机 · monolith 慢 · -999 误报 | [[h5-shell-CDN真机Load-timeout-pitfalls-20260714]] |

## 导航

- 编组 B：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]]
- 编组 F：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组F-iOS清单合规/SKILL]]
- 编组 A：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 案例：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Teavoo/h5-shell-pipeline-加工索引-20260714]]
