---
name: check-ats
description: >-
  B 面合包 check 第 2 步：确认 Info.plist 中 NSAppTransportSecurity > NSAllowsArbitraryLoads 配置为 YES。
  当用户提到「ATS 配置」「Allow Arbitrary Loads」「App Transport Security」时使用。
---

# 02 ATS 配置 (Allow Arbitrary Loads)

## 检测

```bash
rg -A 3 'NSAppTransportSecurity' <项目>/ios/Runner/Info.plist
```

应出现：

```xml
<key>NSAppTransportSecurity</key>
<dict>
    <key>NSAllowsArbitraryLoads</key>
    <true/>
</dict>
```

判定：

- 缺少 `NSAppTransportSecurity` 字典 → ❌
- 有字典但 `NSAllowsArbitraryLoads` 为 `false` / 缺失 → ❌
- `NSAllowsArbitraryLoads = true` → ✅

## 修复

在 `Info.plist` 的根 `<dict>` 中加入或修改：

```xml
<key>NSAppTransportSecurity</key>
<dict>
    <key>NSAllowsArbitraryLoads</key>
    <true/>
</dict>
```

## 提交信息

```
fix(ios): 开启 ATS Allow Arbitrary Loads

Info.plist NSAppTransportSecurity.NSAllowsArbitraryLoads = YES。
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
