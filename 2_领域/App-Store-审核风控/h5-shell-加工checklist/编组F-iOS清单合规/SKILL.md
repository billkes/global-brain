---
name: check-h5-shell-ios-compliance-bundle
description: >-
  带壳 H5 产包后加工 **编组 F（一体）**：权限 · ATS · PrivacyInfo · 版本 · DEBUG · 敏感字符 · **Manual Signing**（Bundle ID + Provisioning Profile）。
  建议一次扫完、可一条 commit。触发词：「Info.plist」「ATS」「PrivacyInfo」「Manual Signing」「Provisioning Profile」「编组 F」。
---

# 编组 F · iOS 清单合规

> **本编组子项禁止拆成多次 commit。**
> 映射 A 面 / B 面同名项；无 B 面 diff 时查合并后 plist / pbxproj。

## 编组目标（一次扫完）

| 子项 | 要点 |
|------|------|
| 权限文案 | Bridge 能力 ↔ `NS*UsageDescription` |
| ATS HTTPS | Release 可加载 `h5EntryUrlProd` |
| PrivacyInfo | PrivacyInfo.xcprivacy 打入 target |
| 版本号 | MARKETING_VERSION 与批次一致 |
| DEBUG 角标 | 无 Flutter DEBUG 条 / 壳浮层 |
| 敏感字符 | Release 无 `[TEST]` / 内网 IP 泄漏 |
| Signing（Manual） | **禁止 Automatic**；Bundle ID + Provisioning Profile + Team ID 与登记一致 |

---

## 一键检测

```bash
# 权限
rg 'NS\w+UsageDescription' <工作区> --glob '**/Info.plist'
rg 'PERMISSION_' <工作区>/ios/Podfile 2>/dev/null
rg 'NSBonjourServices|_dartobservatory' <工作区> --glob '**/Info.plist'

# ATS
rg -A 5 'NSAppTransportSecurity' <工作区> --glob '**/Info.plist'
jq -r '.h5EntryUrlProd' <工作区>/本包登记信息.json

# PrivacyInfo
find <工作区> -name 'PrivacyInfo.xcprivacy' ! -path '*/build/*'
rg 'PrivacyInfo' <工作区> --glob '**/project.pbxproj'

# 版本
rg 'MARKETING_VERSION|CFBundleShortVersionString' <工作区> --glob '*.{pbxproj,plist,yml}'

# DEBUG
rg 'debugShowCheckedModeBanner' <工作区>/lib 2>/dev/null
rg 'DEBUG|debugBanner' <工作区> --glob '*.{dart,m,swift}'

# 敏感字符
rg '\[TEST\]|127\.0\.0\.1|192\.168\.|172\.(1[6-9]|2[0-9]|3[01])\.' <工作区> \
  --glob '*.{ts,vue,m,swift,plist,json}' --glob '!本包登记信息.json'

# Signing Manual（真机调试 / Plaza IAP 沙箱前必查）
rg 'CODE_SIGN_STYLE' <工作区> --glob '{project.yml,**/project.pbxproj}'
rg 'CODE_SIGN_STYLE = Automatic|CODE_SIGN_STYLE: Automatic' <工作区> --glob '{project.yml,**/project.pbxproj}' && echo FAIL_automatic
rg 'PROVISIONING_PROFILE_SPECIFIER' <工作区> --glob '{project.yml,**/project.pbxproj}'
rg 'DEVELOPMENT_TEAM\[sdk=iphoneos\*\]|PROVISIONING_PROFILE_SPECIFIER\[sdk=iphoneos\*\]' \
  <工作区> --glob '{project.yml,**/project.pbxproj}'
rg 'DEVELOPMENT_TEAM = ;' <工作区> --glob '**/project.pbxproj' && echo FAIL_broken_team
jq -r '.bundleId, .teamId, .provisioningProfile' <工作区>/本包登记信息.json
```

---

## 权限文案

| ❌ | ✅ |
|----|-----|
| Bridge 用相机/相册/麦克风但 plist 缺 key | 用途字符串含正确 App 名 |
| Flutter Debug Bonjour 残留 | 已移除 |
| **仅有 plist key、H5 无对应功能入口（20260721）** | **权限 ↔ Bridge ↔ UI 入口一一打通**（拍照/相册/麦克风能走完） |

### 权限必须接到功能（Palioy / Somaoo）

> 双包踩坑：声明了麦克风/拍照，但入口缺失、断点报错、或录完播不了。

| 必须 | 禁止 |
|------|------|
| Info.plist `NS*UsageDescription` 与 Bridge 能力一致 | 只补文案不接 UI |
| H5 有真实触发点（选图 / 拍照 / 录音）且能完成授权流 | 「三大权限」只写在文档 |
| 录音类：授权 → 录制 → **回放可听**（联编组 E） | 有录无播 / err -50 未修 |

```bash
rg 'NSCamera|NSPhoto|NSMicrophone|NSSpeech' <工作区> --glob '**/Info.plist'
rg 'pickImage|takePhoto|startRecord|requestPermission|PERMISSION_' <工作区>/h5/src --glob '*.{ts,vue}'
```

修复：补 `NS*UsageDescription`；Flutter 补 Podfile 宏 + `pod install`；H5 补齐对应入口并真机走通。  
深读：[[2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL]] · [[2_领域/App-Store-审核风控/b面合并checklist/01-权限配置/SKILL]]

---

## ATS / 生产 HTTPS

| ❌ | ✅ |
|----|-----|
| Release 无法加载登记 Prod URL | ATS 与生产 H5 域一致 |
| 无必要地 `NSAllowsArbitraryLoads` | 白名单或项目模板策略 |
| **Swift 壳缺 `NSAllowsLocalNetworking`（LAN Vite）** | OC/Swift dev 均放行局域网 HTTP |
| **Associated Domains 空数组或未绑 entitlements** | `{App}.entitlements` + `CODE_SIGN_ENTITLEMENTS` |

### 局域网 Vite 开发（Swift / OC，编组 B 联调）

```bash
rg 'NSAllowsLocalNetworking' <工作区> --glob '**/Info.plist'
rg 'CODE_SIGN_ENTITLEMENTS' <工作区>/project.yml
plutil -p <工作区>/{AppName}.entitlements | rg 'associated-domains|webcredentials'
rg 'scheduleShellReadyFallback' <工作区> --glob '*WebShellViewModel.swift'
```

| 必须 | 禁止 |
|------|------|
| `NSAllowsLocalNetworking` = true | 以为 Associated Domains 可写 `192.168.x.x` |
| `127.0.0.1` / `localhost` + **当前 LAN IP** exception | 仅 prod HTTPS exception、无 local |
| entitlements：`webcredentials:{prod}` · `applinks:{prod}` · `webcredentials:localhost` | Xcode 空 Associated Domains 块未写入 `{App}.entitlements` |
| Swift：`WebShellViewModel` 含 **shellReady fallback**（Vite 冷启动） | 仅 12s timeout、无 `didFinish` 兜底 |

修复：跑 `./run.sh h5-post <工作区> --sync-dev-url`；合并厂包 `WebShellViewModel` / `Info.plist` / `{App}.entitlements`。  
深读：[[2_领域/cursor-ios-batch-流水线/h5-shell-Vite冷启动offline-pitfalls-20260714]] · [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组B-H5入口与部署/SKILL]]

---

## ATS / 生产 HTTPS（Release）

---

## PrivacyInfo

| ❌ | ✅ |
|----|-----|
| 无 PrivacyInfo.xcprivacy | 已打入壳 target Resources |
| pbxproj 未引用 | 与 CSV「隐私文件」号一致 |

修复：`xcode_delivery.apply_privacy_manifest` 或拷贝 `data/static/assets/PrivacyInfo_vN.xcprivacy`。

---

## 版本号

| ❌ | ✅ |
|----|-----|
| MARKETING_VERSION 空或与批次不符 | 与 task.csv / 产包计划一致 |

修复：改 pbxproj / Info.plist / project.yml。

---

## DEBUG 角标

| ❌ | ✅ |
|----|-----|
| Flutter 右上角 DEBUG 条 | `debugShowCheckedModeBanner: false` |
| 壳硬编码 DEBUG overlay | 已移除 |

深读：[[2_领域/App-Store-审核风控/a面研发checklist/01-Flutter移除debug角标/SKILL]]

---

## 敏感字符 / 环境标记

| ❌ | ✅ |
|----|-----|
| Release 含 `[TEST]` | 无测试标记泄漏 |
| 生产 UI 暴露 Dev IP | 生产用 `h5EntryUrlProd` |
| 凭证硬编码 | 无 secret 泄漏 |

深读：[[2_领域/App-Store-审核风控/b面合并checklist/09-敏感字符/SKILL]] · [[2_领域/App-Store-审核风控/b面合并checklist/12-环境切换标记/SKILL]]

---

## Signing（Manual · 禁止 Automatic）

> **时机**：编组 G 模拟器编译通过后、**真机安装 / Plaza IAP 沙箱联调前**必查。  
> 编组 G 用 `CODE_SIGNING_ALLOWED=NO` 不验签名；本项补真机 **Manual** 签名链。  
> 流水线标准：`config.env` → `APPLE_TEAM_ID` + `XCODE_PROVISIONING_PROFILE`（默认 `duckeggkaifaProfile`）；`native.check` 会 gate。

### Xcode UI（人工，以截图为准）

打开 **Target → Signing & Capabilities**：

| 检查 | ❌ | ✅ |
|------|----|----|
| Automatically manage signing | **勾选** | **取消勾选** |
| Bundle Identifier | 与批次不符 / 空 | **`test.duckegg.ios`**（测试阶段固定包名） |
| Provisioning Profile | Xcode Managed Profile / 空 | **`duckeggkaifaProfile`**（或登记 `provisioningProfile`） |
| Team | **None** / Unknown Name | **WanYing He**（Team ID **`995HYU84B7`**） |
| Signing Certificate | None / 报错 | **Apple Development: WanYing He (Q74TNW32HJ)** |

> **易错**：`Q74TNW32HJ` 是证书括号内个人 ID，**不是** pbxproj 的 `DEVELOPMENT_TEAM`；写错会报 `No profile for team 'Q74TNW32HJ'`（图一）。  
> 截图验收：**Automatic 关** · Profile = **duckeggkaifaProfile** · Team = **WanYing He** · 证书正常（图二）。

### 工程文件（源码 / 登记）

| 必须 | 禁止 |
|------|------|
| `project.yml` → `CODE_SIGN_STYLE: Manual` | `CODE_SIGN_STYLE: Automatic` |
| `PRODUCT_BUNDLE_IDENTIFIER` = 登记 `bundleId` | 包名与 `本包登记信息.json` 不一致 |
| `DEVELOPMENT_TEAM[sdk=iphoneos*]` = 登记 `teamId`（**995HYU84B7**） | 写 `Q74TNW32HJ`（证书 ID，非 Team） |
| `PROVISIONING_PROFILE_SPECIFIER[sdk=iphoneos*]` = 登记 `provisioningProfile` | 仅写 base 层或 Automatic |
| `DEVELOPMENT_TEAM = ""` · `PROVISIONING_PROFILE_SPECIFIER = ""`（base 留空，与 A-Crush 一致） | base 层写死错误 Team/Profile |
| `本包登记信息.json` 含 `bundleId` · `teamId` · `provisioningProfile` | 登记缺字段或与 pbxproj 不一致 |
| Swift：`xcodegen generate` 后 pbxproj 含 Manual + Profile | 仅改 yml 未 regenerate |

配置来源（优先级）：`XCODE_BUNDLE_ID` · `APPLE_TEAM_ID` · `XCODE_PROVISIONING_PROFILE` → `config.yaml` / 流水线 → `project.yml` / 登记 JSON。

### 检测

```bash
# 1) 禁止 Automatic
rg 'CODE_SIGN_STYLE = Automatic|CODE_SIGN_STYLE: Automatic' <工作区> \
  --glob '{project.yml,**/project.pbxproj}' && echo FAIL

# 2) 必须 Manual + iphoneos Profile/Team
rg 'CODE_SIGN_STYLE = Manual|CODE_SIGN_STYLE: Manual' <工作区> \
  --glob '{project.yml,**/project.pbxproj}'
rg 'DEVELOPMENT_TEAM\[sdk=iphoneos\*\]|PROVISIONING_PROFILE_SPECIFIER\[sdk=iphoneos\*\]' \
  <工作区> --glob '{project.yml,**/project.pbxproj}'

# 3) 禁止损坏 Team（base 层 DEVELOPMENT_TEAM = "" 为正常）
rg 'DEVELOPMENT_TEAM = ;' <工作区> --glob '**/project.pbxproj' && echo FAIL

# 4) 登记对齐
jq -e '.bundleId and .teamId and .provisioningProfile' <工作区>/本包登记信息.json

# 5) Xcode 人工：Automatic 关 · Profile = duckeggkaifaProfile · Team = WanYing He
```

### 修复

1. 确认 `config/config.env`：`APPLE_TEAM_ID=995HYU84B7`、`XCODE_PROVISIONING_PROFILE=duckeggkaifaProfile`、`XCODE_BUNDLE_ID=test.duckegg.ios`
2. 写入 `project.yml`：`CODE_SIGN_STYLE: Manual` · `DEVELOPMENT_TEAM: ""` · `"DEVELOPMENT_TEAM[sdk=iphoneos*]": 995HYU84B7` · Profile 同理仅 `[sdk=iphoneos*]`
3. 同步 `本包登记信息.json`：`bundleId` · `teamId` · `provisioningProfile`
4. Swift：`cd <工作区> && xcodegen generate`
5. 或跑 `./run.sh build-all` / 流水线 `native.check` 让 `apply_workspace_ios_signing` 兜底 patch pbxproj
6. Xcode：**取消 Automatic** → 选手动 Profile → 真机 Run 一次

---

## 提交信息（整组一条）

```
fix(ios): iOS 清单合规

权限文案 · ATS · PrivacyInfo · 版本号 · DEBUG 角标 · 敏感字符 · Manual Signing（Bundle ID + duckeggkaifaProfile + WanYing He）。
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
