---
name: check-h5-xcodebuild
description: >-
  带壳 H5 产包后加工 **编组 G**：macOS 上 xcodebuild 模拟器编译通过；与 native.check 一致。
  建议在编组 A–F 修复后再跑。
---

# 编组 G · xcodebuild 编译

> 映射 B#7 符号表旁 · 流水线 `native.check`。

## 检测

```bash
cd <工作区>
xcodebuild -project *.xcodeproj -scheme $(basename *.xcodeproj .xcodeproj) \
  -sdk iphonesimulator -destination 'generic/platform=iOS Simulator' \
  build CODE_SIGNING_ALLOWED=NO
```

判定：

- pbxproj parse error → ❌
- 编译 error → ❌
- exit 0 → ✅

Flutter 壳：

```bash
cd <工作区> && flutter analyze && flutter build ios --simulator --no-codesign
```

## 修复

按 xcodebuild 报错修源码/pbxproj；缺文件从模板 re-apply。

> **真机 Run / IAP 沙箱**：编组 G 仅验模拟器无签名编译；真机前须完成编组 F **Manual Signing**（**Automatic 关** · Bundle ID `test.duckegg.ios` · Profile `duckeggkaifaProfile` · Team **WanYing He**）。

## 提交信息

```
fix(ios): 修复 xcodebuild 模拟器编译
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
