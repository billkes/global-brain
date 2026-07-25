# Rolioo · CDN 真机 Load timeout（20260714）

## 现象

切 prod `https://test.darin.beauty/rolioo/` 后真机冷启动：

```
[Rolioo] Loading remote H5: https://test.darin.beauty/rolioo/
[Rolioo] Load timeout, showing retry
NSURLErrorDomain error -999
```

模拟器 / Mac curl 正常（CDN HTTP 200，454KB）。

## 根因

1. `loadTimeout=12s` 从 load 开始计时，真机蜂窝下载+解析 monolith 超时  
2. `didFinish` 后仍跑 provisional timeout，与 `shellReadyFallback=4s` 竞态  
3. 超时后 `stopLoading()` → **-999 误报**（非 CDN 不可达）

## 单包修复（Rolioo）

- `vsjq_web_shell_view_model_rr.swift`：30s provisional · 8s fallback · `mainFrameDidFinish`  
- `gxt_web_view_controller_pe.swift`：忽略 -999 · `useProtocolCachePolicy`

## 流水线沉淀

- 厂包模板 `swift_shell/WebShellViewModel` + `WebViewController` 同步  
- `native_dev_network.py` gate 新增五项检测  
- 领域文：[[2_领域/cursor-ios-batch-流水线/h5-shell-CDN真机Load-timeout-pitfalls-20260714]]

## 验证

1. Xcode 重编 → 真机冷启动（蜂窝/Wi‑Fi 各一次）  
2. `./run.sh h5-post output/Rolioo-Swift/Rolioo` gate 无 native_dev_network 告警

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Rolioo]]
- 领域：[[2_领域/cursor-ios-batch-流水线/h5-shell-CDN真机Load-timeout-pitfalls-20260714]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
