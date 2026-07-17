# Peopio — Export 节奏卡分享与扣费顺序

## 结论

Export 页点「Share」报分享错误且**免费次数被误扣**。根因是 **先 `consumeExport()` 再分享** + **`shareText` 缺字段/分享成 .txt**。修复：**分享成功后再扣费** + Native 新增 **`shareImage`** 分享 PNG。

## 现象

| 现象 | 说明 |
|------|------|
| 分享失败 | Native 报 `Invalid share payload` 或用户看到 `.txt` 而非节奏卡图 |
| 额度误扣 | 分享失败/取消后 `free_remaining_v1` 仍减少 |

## 根因

1. `ExportView.doExport` 原逻辑：**先** `consumeExport()` **再** `shareRhythmSummary`
2. 早期 `shareText` 传 base64 缺 `filename` → Bridge 校验失败
3. 补 `filename` 后走文本分享 → 系统分享 `.txt`，非 PNG 预览

## 修复

| 层 | 落点 | 改动 |
|----|------|------|
| H5 流程 | `ExportView.vue` | `shareRhythmSummary` **成功后**再 `consumeExport()`；`walletTick` 刷新额度 |
| H5 渲染 | `exportCard.ts` | Canvas → `bridgeCall('shareImage', { base64, filename })` |
| H5 钱包 | `data.ts` | `consumeExport` 后 `bus.emit('wallet')`；备用 `refundExport()` |
| Native | `ow_web_bridge_handler_ja.swift` | 新增 `shareImage` → `UIActivityViewController` + `UIImage`；`shareText` 恢复纯文本 |

## 额度规则（未改）

- 每装 **2 次免费**（`FREE_TIER_COUNT=2`，key `free_remaining_v1`）
- 之后 **80 coins/次**

## 误扣恢复（调试）

```javascript
localStorage.setItem('free_remaining_v1', '2'); location.reload();
```

## 验证

- **须重编 iOS 包**：`shareImage` 为 Native 新增 action，H5 热更新不够
- 成功路径：分享 sheet 弹出 PNG → 返回 Runs → 额度 -1
- 取消/失败：额度不变

## 关联会话

- Runs/Hub 交互续跑：[[Peopio/h5-shell-pipeline-Peopio-Runs与Hub交互打磨-20260717]]

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
