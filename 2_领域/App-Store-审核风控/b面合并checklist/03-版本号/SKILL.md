---
name: check-version
description: >-
  B 面合包 check 第 3 步：确认 iOS 上架版本号是 1.1.0。
  重点检查 <合并>/ios/Runner/Info.plist 的 CFBundleShortVersionString 是否被改为字面量 1.1.0
  （而非 $(FLUTTER_BUILD_NAME) / $(MARKETING_VERSION) 占位），pubspec.yaml 可不强制改。
  当用户提到「版本号 check」「CFBundleShortVersionString」「1.1.0」时使用。
---

# 03 版本号 (1.1.0)

> 路径约定见主 `SKILL.md`。

## 检测

```bash
rg -A 1 'CFBundleShortVersionString' <合并>/ios/Runner/Info.plist
```

期望：

```xml
<key>CFBundleShortVersionString</key>
<string>1.1.0</string>
```

判定：

| 实际值 | 结果 |
|--------|------|
| `<string>1.1.0</string>` | ✅ |
| `<string>$(FLUTTER_BUILD_NAME)</string>` | ❌（受 pubspec 控制，会漂移） |
| `<string>$(MARKETING_VERSION)</string>` | ⚠️ 需进一步看 `project.pbxproj` 中 MARKETING_VERSION 是否=1.1.0 |
| 其他 | ❌ |

**备查**（可选，pubspec 与 MARKETING_VERSION 仅作对照）：

```bash
rg '^version:' <合并>/pubspec.yaml
rg 'MARKETING_VERSION' <合并>/ios/Runner.xcodeproj/project.pbxproj
```

## 修复

把 `<合并>/ios/Runner/Info.plist` 中：

```xml
<key>CFBundleShortVersionString</key>
<string>$(FLUTTER_BUILD_NAME)</string>
```

改为：

```xml
<key>CFBundleShortVersionString</key>
<string>1.1.0</string>
```

> 走 `MARKETING_VERSION` 的工程：在 `project.pbxproj` 中将 Debug/Release 两份 `MARKETING_VERSION = ...;` 都改成 `1.1.0`，保持 Info.plist 用 `$(MARKETING_VERSION)` 占位即可。

## 提交信息

```
chore(version): 上架版本号锁定为 1.1.0

Info.plist CFBundleShortVersionString 改为字面量 1.1.0，避免 pubspec 漂移。
```

## 导航
- 上级：[[2_领域/App-Store-审核风控/b面合并checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
