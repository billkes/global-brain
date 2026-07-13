---
name: check-h5-shell-ios-compliance-bundle
description: >-
  带壳 H5 产包后加工 **编组 F（#10–15 一体）**：权限 · ATS · PrivacyInfo · 版本 · DEBUG · 敏感字符。
  建议一次扫完、可一条 commit。触发词：「Info.plist」「ATS」「PrivacyInfo」「编组 F」。
---

# 编组 F · iOS 清单合规（#10–15）

> **#11–15 含在本编组内，禁止拆成多次 commit。**
> 映射 A 面 / B 面同名项；无 B 面 diff 时查合并后 plist / pbxproj。

## 编组目标（一次扫完）

| 子项 | 原 # | 要点 |
|------|------|------|
| 权限文案 | 10 | Bridge 能力 ↔ `NS*UsageDescription` |
| ATS HTTPS | 11 | Release 可加载 `h5EntryUrlProd` |
| PrivacyInfo | 12 | PrivacyInfo.xcprivacy 打入 target |
| 版本号 | 13 | MARKETING_VERSION 与批次一致 |
| DEBUG 角标 | 14 | 无 Flutter DEBUG 条 / 壳浮层 |
| 敏感字符 | 15 | Release 无 `[TEST]` / 内网 IP 泄漏 |

---

## 一键检测

```bash
# #10 权限
rg 'NS\w+UsageDescription' <工作区> --glob '**/Info.plist'
rg 'PERMISSION_' <工作区>/ios/Podfile 2>/dev/null
rg 'NSBonjourServices|_dartobservatory' <工作区> --glob '**/Info.plist'

# #11 ATS
rg -A 5 'NSAppTransportSecurity' <工作区> --glob '**/Info.plist'
jq -r '.h5EntryUrlProd' <工作区>/本包登记信息.json

# #12 PrivacyInfo
find <工作区> -name 'PrivacyInfo.xcprivacy' ! -path '*/build/*'
rg 'PrivacyInfo' <工作区> --glob '**/project.pbxproj'

# #13 版本
rg 'MARKETING_VERSION|CFBundleShortVersionString' <工作区> --glob '*.{pbxproj,plist,yml}'

# #14 DEBUG
rg 'debugShowCheckedModeBanner' <工作区>/lib 2>/dev/null
rg 'DEBUG|debugBanner' <工作区> --glob '*.{dart,m,swift}'

# #15 敏感字符
rg '\[TEST\]|127\.0\.0\.1|192\.168\.|172\.(1[6-9]|2[0-9]|3[01])\.' <工作区> \
  --glob '*.{ts,vue,m,swift,plist,json}' --glob '!本包登记信息.json'
```

---

## #10 · 权限文案

| ❌ | ✅ |
|----|-----|
| Bridge 用相机/相册/麦克风但 plist 缺 key | 用途字符串含正确 App 名 |
| Flutter Debug Bonjour 残留 | 已移除 |

修复：补 `NS*UsageDescription`；Flutter 补 Podfile 宏 + `pod install`。  
深读：[[2_领域/App-Store-审核风控/a面研发checklist/02-Flutter权限运行时/SKILL]] · [[2_领域/App-Store-审核风控/b面合并checklist/01-权限配置/SKILL]]

---

## #11 · ATS / 生产 HTTPS

| ❌ | ✅ |
|----|-----|
| Release 无法加载登记 Prod URL | ATS 与生产 H5 域一致 |
| 无必要地 `NSAllowsArbitraryLoads` | 白名单或项目模板策略 |

修复：按 B 面 ATS 策略配置 exception domains。  
深读：[[2_领域/App-Store-审核风控/b面合并checklist/02-ATS配置/SKILL]]

---

## #12 · PrivacyInfo

| ❌ | ✅ |
|----|-----|
| 无 PrivacyInfo.xcprivacy | 已打入壳 target Resources |
| pbxproj 未引用 | 与 CSV「隐私文件」号一致 |

修复：`xcode_delivery.apply_privacy_manifest` 或拷贝 `data/static/assets/PrivacyInfo_vN.xcprivacy`。

---

## #13 · 版本号

| ❌ | ✅ |
|----|-----|
| MARKETING_VERSION 空或与批次不符 | 与 task.csv / 产包计划一致 |

修复：改 pbxproj / Info.plist / project.yml。

---

## #14 · DEBUG 角标

| ❌ | ✅ |
|----|-----|
| Flutter 右上角 DEBUG 条 | `debugShowCheckedModeBanner: false` |
| 壳硬编码 DEBUG overlay | 已移除 |

深读：[[2_领域/App-Store-审核风控/a面研发checklist/01-Flutter移除debug角标/SKILL]]

---

## #15 · 敏感字符 / 环境标记

| ❌ | ✅ |
|----|-----|
| Release 含 `[TEST]` | 无测试标记泄漏 |
| 生产 UI 暴露 Dev IP | 生产用 `h5EntryUrlProd` |
| 凭证硬编码 | 无 secret 泄漏 |

深读：[[2_领域/App-Store-审核风控/b面合并checklist/09-敏感字符/SKILL]] · [[2_领域/App-Store-审核风控/b面合并checklist/12-环境切换标记/SKILL]]

---

## 提交信息（整组一条）

```
fix(ios): iOS 清单合规 (#10–15)

权限文案 · ATS · PrivacyInfo · 版本号 · DEBUG 角标 · 敏感字符。
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
