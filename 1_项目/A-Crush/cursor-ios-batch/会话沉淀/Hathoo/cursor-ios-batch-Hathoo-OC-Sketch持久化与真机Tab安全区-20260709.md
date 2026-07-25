# Hathoo OC · Sketch Save 持久化 + 真机 Tab 安全区

> 日期：2026-07-09  
> 产出：`output/Hathoo-OC/Hathoo/h5_site/hahv_entry.htm` · `Hathoo/HahvHostController.m` · `Hathoo/HahvLaneVault.m`  
> 批次：`task.csv` → Hathoo（已归档 · h5_oc_shell）

## 背景

续跑 hukess 精修：Save marks 无 loading / 重进 marks 丢失；真机底部 H5 Tab 悬浮（像原生 TabBar 占位）；用户确认 Save 是否进相册。

## 1. Save marks · Loading

**现象**：点击 Save 等待久，无进行中反馈。

**修复**（`hahv_entry.htm`）：
- `showBarrier('Saving marks…')` + 按钮 `Saving marks…` + spinner
- `setSketchSaveBusy()` 禁用 Camera/Gallery/画布
- `requestAnimationFrame` 后再 `toDataURL`，避免 UI 卡死
- 15s 超时提示

## 2. Save marks · 重进丢失

**现象**：提示 Saved，再进 Sketch marks 不见。

**根因**：
| 项 | 说明 |
|----|------|
| Canvas 污染 | `hahvasset://` 参考图绘制后 `toDataURL` 失败或只存空 preview |
| 假成功 | `writeFile` 失败仍 `persistSketchRecord` 且 `previewPath` 为空 |
| 静默降级 | preview 加载失败回退无标注参考图 |

**修复**：
- `HahvLaneVault.m`：`Access-Control-Allow-Origin: *`（NSHTTPURLResponse）
- `drawSketchPhoto/Preview`：`img.crossOrigin = 'anonymous'`
- `saveSketchMarks`：`try/catch toDataURL`；仅 `writeFile` 成功才 persist
- `restoreSketchCanvas`：优先 `previewPath` + `pose.sketchPreviewPath`；失败 snack

**产品语义**：Save marks **不进系统相册**，仅 `Documents/sketches/` + localStorage；进相册走 Export / Plaza `saveImageToAlbum`。

## 3. 真机 Tab 悬浮

**现象**：真机 H5 Tab 距屏幕底一大段空白（非 UITabBar，壳无原生 Tab）。

**根因**：WKWebView 默认 `contentInsetAdjustmentBehavior = Automatic` 把 home indicator 计入 scroll inset；H5 `position:fixed; bottom:0` 相对已上移内容区；且未 `applySafeArea` 注入 `--safe-bottom`。

**修复**（对齐 Quiloo/Pawioo pitfalls）：

**OC** `HahvHostController.m`：
```objc
scroll.contentInsetAdjustmentBehavior = UIScrollViewContentInsetAdjustmentNever;
scroll.contentInset = UIEdgeInsetsZero;
scroll.scrollIndicatorInsets = UIEdgeInsetsZero;
```
- `hahvPushSafeAreaInsets`：`didFinishNavigation` + `viewSafeAreaInsetsDidChange` 注入 CSS 变量

**H5** `hahv_entry.htm`：
- `applySafeArea()` / `syncSafeArea()` via `getDeviceInfo`
- `boot()` + splash `shellReady` 后同步（120ms 二次补刷）

## 验收

| 项 | 动作 |
|----|------|
| Sketch | 标注 → Save → 退出再进，marks 仍在 |
| Tab | 真机 Tab 贴底，home indicator 上方留距，无中间白缝 |
| 重编 | OC 改动须 Stop → 全量 Run |

## 未改

- Save marks 导出相册（非需求）
- canonical `scripts/demo_mock/import_demo.py`（包内 h5 扩展版）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]] §15
- [[2_领域/cursor-ios-batch-流水线/h5-export-frame-canvas-pitfalls-20260707]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-demo-mock灌数-20260709]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
