---
name: check-h5-shell-deploy-bundle
description: >-
  带壳 H5 产包后加工 **编组 B（一体）**：h5EntryUrl **Native 硬编码单条**（禁运行时环境切换）。
  **默认开发**：探测用户 LAN IP + Vite 端口；**用户指定 URL** 时写部署地址。触发词：「h5EntryUrl」「硬编码 URL」「h5_site」「编组 B」「切 prod」。
---

# 编组 B · H5 入口与部署

> **本编组子项禁止拆开单独加工。**  
> 路径约定见主 [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL|SKILL]]。

## 编组目标（一次走完）

| 子项 | 产出 |
|------|------|
| h5EntryUrl 硬编码 | Native `*HostController.m` / `*ShellConfig.swift` **字面量单条 URL**；`bundleId=test.duckegg.ios`；登记 JSON 仅备忘 |
| h5_site 已构建 | `h5_site/{slug}/index.html` 存在且与 `h5SiteRoot` 一致 |

> **铁律**：壳加载 H5 的 URL **必须硬编码为单条字面量**，**禁止**在 Native 内按 DEBUG/Release、模拟器/真机、`h5EntryUrlDev`/`h5EntryUrlProd` 做**运行时**环境判断切换。  
> **写哪条 URL** 由本次加工意图决定（见下「开发 vs 部署」），不是写两套再在壳里切换。

---

## 开发 vs 部署（Agent 默认约定）

| 用户怎么说 | 模式 | 硬编码写什么 |
|------------|------|----------------|
| **未提 URL** / 「跑编组 B」「同步 dev」「本地调试」 | **开发（默认）** | `http://{本机 LAN IP}:{Vite 端口}/` |
| **明确给出 URL**（如 `https://test.darin.beauty/temioo/`、「切 prod」「部署好了」） | **部署** | 用户给的完整 HTTPS（或登记之 `h5EntryUrlProd`） |

**开发模式（默认）须做：**

1. **取本机局域网 IP**（真机/模拟器跨设备调试均用 LAN，**禁止**硬编码 `127.0.0.1` 当唯一地址）  
2. **确认 Vite 监听端口**（默认 **5174**；若被占用，看实际监听端口）  
3. 将 `http://{IP}:{port}/` **字面量写入** Native，并同步 `本包登记信息.json` / `register.json` 的 `h5EntryUrl`  
4. 提醒用户：`cd <工作区>/h5 && npm run dev` 须已启动，壳才能加载

**部署模式（用户指定 URL）须做：**

1. 将用户给的 URL **字面量写入** Native（完整路径，含 entry 若需要）  
2. 同步登记 JSON；`npm run build:deploy` 产出 `h5_site/`（用户自行上传 CDN 不在本步强制，但须提醒）  
3. **上传后真机冷启动验证**（编组 G · 非仅模拟器）：CDN monolith ~450KB 真机蜂窝常慢于 12s  
4. 确认 `WebShellViewModel` 含 **CDN-safe 加载**（`mainFrameDidFinish` · 30s/8s · 忽略 -999）— 见 [[2_领域/cursor-ios-batch-流水线/h5-shell-CDN真机Load-timeout-pitfalls-20260714]]

---

## h5EntryUrl 硬编码 + 测试包名

> 映射 B#4（**仅 H5 子域**）。勿把 `bundleId` 改成 `com.{app}`。  
> 深读：[[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]] · [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-真机首启网络与局域网调试-20260709]]

### URL 策略（硬性）

| 必须 | 禁止 |
|------|------|
| Native **单条字面量 URL**（OC `LoadRegister` / Swift `static let h5EntryUrl`） | `#if DEBUG` / `#else` 选不同 URL |
| **默认开发**：LAN IP + 实际 Vite 端口（见下「探测命令」） | 开发期硬编码 `127.0.0.1`（真机指向手机本机） |
| **用户指定**：按其给出的部署 URL 硬编码 | 运行时读 `h5EntryUrlDev` vs `h5EntryUrlProd` 分支 |
| `本包登记信息.json` / `register.json` 的 `h5EntryUrl` 与源码字面量**一致** | `TARGET_OS_SIMULATOR` / 真机·模拟器分支 |
| 全阶段 `bundleId` = **`test.duckegg.ios`** | plist `*WebURLDebug` / `*UseBundledH5` 等环境开关 |
| pbxproj · register · 本包登记信息 三处 bundleId 一致 | 用 B 面「包信息替换」改 Bundle Identifier |

### 开发 URL 探测（默认，用户未指定部署地址时）

```bash
# 1) 本机 LAN IP（macOS 常用 en0；流水线与 h5-post 同源逻辑）
ipconfig getifaddr en0
# 或流水线：
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "from batch.h5_site_paths import detect_lan_ip, h5_dev_entry_url; print(detect_lan_ip()); print(h5_dev_entry_url())"

# 2) Vite 端口：默认 5174；若 dev 已跑，看实际监听
rg 'port:\s*\d+' <工作区>/h5/vite.config.ts
lsof -iTCP -sTCP:LISTEN -P 2>/dev/null | rg 'node|vite|:517[0-9]' || true
# npm run dev 启动后终端会打印 Network: http://192.168.x.x:5174/ — 以该行为准

# 3) 一键同步登记 + Native 硬编码 + ATS（开发 URL）
./run.sh h5-post <工作区> --sync-dev-url
# ⚠️ 勿用 --fix 覆盖编组 A 真图；仅换 IP/ATS 时只用 --sync-dev-url
```

| 项 | 默认 | 端口被占用时 |
|----|------|----------------|
| 端口 | `5174`（`vite.config.ts` / `H5_VITE_DEV_PORT`） | 以 `lsof` / `npm run dev` Network 行实际端口为准 |
| URL 形态 | `http://{LAN_IP}:{port}/` | 同上，**勿**猜端口 |
| LAN IP | **en0 Wi‑Fi**（`detect_lan_ip` 优先 `ipconfig getifaddr en0`） | 禁止 Docker `172.16–172.31` 误同步 |
| ATS | `NSAllowsLocalNetworking` + 当前 LAN IP exception | `./run.sh h5-post … --sync-dev-url` 自动写 Info.plist |
| Associated Domains | **不能写 LAN IP**；见编组 F | prod 域 + `webcredentials:localhost` |

> 冷启动 **Load timeout / 热更新就好**：[[2_领域/cursor-ios-batch-流水线/h5-shell-Vite冷启动offline-pitfalls-20260714]]（Vite dev）  
> **CDN prod 真机 timeout / -999**：[[2_领域/cursor-ios-batch-流水线/h5-shell-CDN真机Load-timeout-pitfalls-20260714]]

**OC 正例 · 开发（默认）**：

```objc
- (void)temLoadRegister {
    self.temEntryUrl = @"http://192.168.11.74:5174/";
}
```

**OC 正例 · 部署（用户指定）**：

```objc
- (void)temLoadRegister {
    self.temEntryUrl = @"https://test.darin.beauty/temioo/";
}
```

**Swift 正例 · 开发**：

```swift
static let h5EntryUrl = "http://192.168.11.74:5174/"
```

**Swift 正例 · 部署**：

```swift
static let h5EntryUrl = "https://test.darin.beauty/temioo/"
```

**反例**（一律 ❌）：

```objc
#if DEBUG
    self.entryUrl = reg[@"h5EntryUrlDev"];
#else
    self.entryUrl = reg[@"h5EntryUrlProd"];
#endif
```

```swift
#if targetEnvironment(simulator)
    return h5EntryUrlDev
#else
    return h5EntryUrlProd
#endif
```

### 检测

```bash
jq '{h5EntryUrl,h5EntryUrlProd,h5EntryUrlDev,h5SiteRoot,appSlug,bundleId}' <工作区>/本包登记信息.json
jq '{h5EntryUrl,h5EntryUrlProd,h5EntryUrlDev,bundleId}' <工作区>/*/register.json 2>/dev/null
rg 'PRODUCT_BUNDLE_IDENTIFIER' <工作区> --glob '**/project.pbxproj'

# 硬编码 URL（须有字面量赋值）
rg 'EntryUrl\s*=\s*@"https?://|static let h5EntryUrl\s*=\s*"https?://' <工作区> --glob '*.{m,swift}'

# 环境判断（须无命中）
rg '#if\s+DEBUG|#if\s+targetEnvironment\(simulator\)|TARGET_OS_SIMULATOR' <工作区> --glob '*.{m,swift}' | rg -i 'entry|h5|url|web' || true
rg 'h5EntryUrlDev|h5EntryUrlProd|WebURLDebug|UseBundledH5' <工作区> --glob '*.{m,swift,plist}'
rg 'isDebug|configuration.*debug|ProcessInfo.*environment' <工作区> --glob '*.{m,swift}' | rg -i 'entry|h5|url' || true
```

| 检查 | ❌ | ✅ |
|------|----|----|
| Native URL | 无字面量 / 运行时分支选 Dev·Prod | `LoadRegister` 或 `ShellConfig` 单条 `https?://…` |
| 环境判断 | `#if DEBUG` / 模拟器分支 / 读 Dev·Prod 键切换 | 无 URL 相关环境分支 |
| 登记对齐 | 源码 URL ≠ `本包登记信息.json` 的 `h5EntryUrl` | 两处一致 |
| 开发默认 | 用户未指定部署 URL，却仍写 prod / 仅 `127.0.0.1` | LAN IP + 实际 Vite 端口（`npm run dev` 可达） |
| 部署指定 | 用户给了 prod URL，Native 仍为 LAN dev | 字面量 = 用户给定 / `h5EntryUrlProd` |
| bundleId | ≠ test.duckegg.ios | 三处均为测试包名 |

### 修复

**路径 A · 开发（默认，用户未指定 URL）**

```bash
cd h5-shell-pipeline
./run.sh h5-post <工作区> --sync-dev-url   # LAN IP + ATS + ShellConfig；勿 --fix 覆盖编组 A 真图
cd <工作区>/h5 && npm run dev   # 须启动；端口冲突时以终端 Network URL 为准，再 --sync-dev-url
```

**路径 B · 部署（用户明确给出 URL）**

1. 删 Native 中所有 URL 环境分支（`#if DEBUG`、`h5EntryUrlDev`/`Prod` 选择、`TARGET_OS_SIMULATOR` 等）
2. OC：`*LoadRegister` → `self.*EntryUrl = @"<用户给的 URL>"`
3. Swift：`*ShellConfig.swift` → `static let h5EntryUrl = "<用户给的 URL>"`
4. 同步 `本包登记信息.json` / `register.json` 的 `h5EntryUrl`（与字面量一致）；`h5EntryUrlProd` 写入同一 prod 备忘；`h5EntryUrlDev` **仅备忘，壳不读**
5. `cd <工作区>/h5 && npm run build:deploy`（部署产物供上传）

**共用**

- **不同步** bundleId 为正式包名；任一处非测试包名 → 改回 `test.duckegg.ios`

---

## h5_site 已构建

### 检测

```bash
jq -r '.h5SiteRoot, .bundleEntryPath, .appSlug' <工作区>/本包登记信息.json
ls <工作区>/h5_site/**/index.html
# monolith 单文件；OC/Swift 禁止 h5_site 携带 vault 栅格
test ! -d <工作区>/h5_site/{slug}/assets
wc -c <工作区>/h5_site/{slug}/index.html
```

| 检查 | ❌ | ✅ |
|------|----|----|
| 部署产物 | 无 index.html | `h5_site/{slug}/index.html` 存在（**仅 monolith**） |
| h5_site 冗余栅格 | `h5_site/**/assets/{prefix}_vault/` 存在 | **禁止**；配图在 Native 包 |
| 源码 only | 未 build:deploy | gate 已通过 |

### 修复

```bash
cd <工作区>/h5
npm ci   # 或 npm install
npm run build:deploy
# 或流水线一步（含 legal/theme 同步）：
# cd h5-shell-pipeline && PYTHONPATH=scripts python3 -c "
# from pathlib import Path; from batch.h5_vite_build import run_h5_vite_build
# ok, issues = run_h5_vite_build(Path('output/{App}-OC/{App}')); print(ok, issues)
# "
```

---

## 提交信息（整组一条）

```
fix(deploy): H5 入口硬编码 URL 与 h5_site 部署对齐

- Native 单条硬编码 h5EntryUrl（开发：LAN IP + Vite 端口 / 部署：用户指定 prod URL）
- 移除 DEBUG/Dev·Prod 运行时环境分支；登记与字面量一致；bundleId=test.duckegg.ios
- npm run build:deploy → h5_site/{slug}/index.html
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 参考：[[2_领域/App-Store-审核风控/b面合并checklist/04-生产域名/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
