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

### CDN prod 真机冷启动（编组 B 切 prod 后必做）

> 模拟器通过 ≠ 真机通过。monolith ~450KB 在蜂窝网下常 **>12s** 才完成 JS 启动。  
> 深读：[[2_领域/cursor-ios-batch-流水线/h5-shell-CDN真机Load-timeout-pitfalls-20260714]]

| 检查 | ❌ | ✅ |
|------|----|----|
| 日志 | `Load timeout` + `error -999` | 正常进 H5 Splash / Hub |
| `WebShellViewModel` | `loadTimeout=12` · 无 `mainFrameDidFinish` | `30s` provisional · `didFinish` 取消 provisional · `8s` fallback |
| `WebViewController` | 未忽略 `-999` · `reloadIgnoringLocalCacheData` | `isBenignNavigationCancel` · `useProtocolCachePolicy` |
| CDN | curl 非 200 / 未上传 | `curl -sI https://test.darin.beauty/{slug}/` → 200 |

```bash
curl -sI "https://test.darin.beauty/{slug}/" | head -5
./run.sh h5-post <工作区>   # native_dev_network gate
rg 'mainFrameDidFinish|loadTimeout: TimeInterval = 30' <工作区> --glob '*WebShellViewModel.swift'
```

### 真机 Tab / 子页 / 层叠 → **见编组 K**

> ⚠️ 完整真机路径、静态检测、修复包：**[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组K-WKWebView真机性能/SKILL]]**  
> 事故报告：**[[2_领域/App-Store-审核风控/h5-shell-事故报告-Rolioo-WKWebView性能-20260714]]**

编组 G 仅保留 xcodebuild；真机性能 **不可** 用模拟器 Tab 流畅代替编组 K 勾选。


## 提交信息

```
fix(ios): 修复 xcodebuild 模拟器编译
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
