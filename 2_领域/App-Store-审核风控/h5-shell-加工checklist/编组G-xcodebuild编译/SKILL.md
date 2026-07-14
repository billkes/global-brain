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

### 真机 Tab / 子页 / 层叠（编组 G 建议与 B 一并做）

> 模拟器通过 ≠ Tab/子页流畅。深读：[[2_领域/cursor-ios-batch-流水线/h5-wkwebview-perf-tab-modal-pitfalls-20260714]]

| 检查 | ❌ | ✅ |
|------|----|----|
| Tab Compare | 切 Tab 2s+ 无响应 | 第二次起近即时 |
| Setup 返回 | Hub 点不动 | 返回即可点 |
| 挑战选图 | Take Photo 在卡片下 | 菜单在最上层 |
| 音频 | 系统 `<audio controls>` | 自定义 `AudioPlayer` |
| ambient | 功能页仍 infinite blur 动画 | splash/welcome 外静化 |
| keep-alive | 无 App 级 TabLayout 缓存 | `App.vue` include TabLayout |

```bash
rg 'keep-alive|defineOptions.*TabLayout' <工作区>/h5/src
rg 'mode="out-in"' <工作区>/h5/src/layouts
rg '--dnmrl-z-media' <工作区>/h5/src/styles/global.css
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_perf_audit import collect_h5_perf_warnings
for w in collect_h5_perf_warnings(Path('<工作区>')): print(w)
"
```


## 提交信息

```
fix(ios): 修复 xcodebuild 模拟器编译
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
