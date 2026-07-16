# Letioo + Meowio — Bridge 壳侧补齐与广场页对齐

> 日期：2026-07-16 · batch TEST-0714 · 对照 Seriyy / Dawnii / Rolioo 完整产包

## 背景

Letioo、Meowio 双包 H5 + Swift 壳已跑完流水线，但 iOS Bridge 与 H5 广场页相对同批完整包（Seriyy、Dawnii）仍有缺口。本次按同一套做法逐项补齐并验收编译。

## 对照结论（补齐前）

| 缺口 | Letioo | Meowio |
|------|--------|--------|
| iOS `getDeviceInfo` / `copyToClipboard` | 缺 | 缺 |
| Info.plist 权限 + ATS | 缺 | 缺 |
| `PrivacyInfo.xcprivacy` | 缺 | 缺 |
| `{App}.entitlements` associated domains | 缺 | 缺 |
| Seed bundle 目录 scaffold | `fsgn_seed_bundle_ll` 空 | `brm_seed_bundle_jw` 空 |
| H5 `bridge/index.ts` 协议 | 已对齐 `letiooBridge` | **错误**：`nwmkh` handler + `callbackId` 扁平 body |
| 广场页能力矩阵 vs `bridgeCapabilities` | 缺录音/IAP/seed 等 | 同左 |
| 广场 Raw 日志 | 仅 JSON | 同左 |
| `vaultAsset.isNativeShell()` | 误检 teavoo/gcurc | 误检 teavoo/nwmkh |

## Letioo 修复摘要

### iOS（`ms_bridge_shell_pe/`）

- `rf_web_bridge_handler_lg.swift`：补 `getDeviceInfo`、`copyToClipboard`、`saveImageToPhotos` 别名
- `project.yml` → Info.plist：相机/相册/麦克风/语音识别、ATS、`ITSAppUsesNonExemptEncryption`
- 新增 `PrivacyInfo.xcprivacy`、`Letioo.entitlements`（`test.darin.beauty`）、`fsgn_seed_bundle_ll/.gitkeep`
- `xcodegen generate` + `xcodebuild` 通过

### H5

- `bridge/index.ts`：`timeoutMs`、`bridgeCallWithTimeout`
- `PlazaView.logic.ts`：按 `bridgeCapabilities` 扩矩阵（`ensureSeedAssets`、`startRecording`、`stopRecording`、`getProducts` 等）；结构化日志 `[HH:MM:SS] action · OK|ERR|CANCEL`；分 action 超时
- `PlazaView.vue`：独立滚动容器（对齐 Seriyy）
- `vaultAsset.ts`：`isNativeShell()` 改检 `letiooBridge` / `__meowioNative` 同类模式
- `npm run build` 通过

## Meowio 修复摘要

### iOS（`uhql_bridge_shell_jr/`）

- `rh_web_bridge_handler_vs.swift`：补 `getDeviceInfo`、`copyToClipboard`（其余 readFile/IAP 等已有）
- `project.yml` → Info.plist：权限文案（美国人风格英文）
- 新增 `PrivacyInfo.xcprivacy`、`Meowio.entitlements`、`brm_seed_bundle_jw/.gitkeep`
- `xcodebuild` 通过

### H5（关键）

- **`bridge/index.ts` 整文件重写**：handler `meowioBridge`，消息 `{ id, action, payload }`，回调 `meowioBridgeCallback`（原先与原生完全不匹配，真机 Bridge 全挂）
- 广场页与 Letioo 同套：`PlazaView.logic.ts` / `PlazaView.vue` / `vaultAsset.ts`
- `npm run build` 通过

## 广场页验权入口（两包共有）

- 路由 `#/plaza`
- Settings 长按版本号 3s → Plaza
- Dev 入口带 `H5_PLAZA_DEV_ENTRANCE_*` 标记
- IAP 广场测购固定 SKU `311400`（非 catalog）

## 产包路径

- `output/Letioo-Swift/Letioo/`
- `output/Meowio-Swift/Meowio/`

## 后续建议

1. 产包后真机进 Plaza 逐项点通（尤其 Meowio 修协议后须重验）
2. `dev.h5.build` 部署 `h5_site/` 后再切 `h5EntryUrlProd` 复验
3. 编组 C IAP 壳侧 checklist 可对照 `getProducts` / `restorePurchases` 广场结果

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]] · [[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- 共性 pitfalls：[[2_领域/cursor-ios-batch-流水线/h5-swift-bridge协议与广场页对齐-pitfalls-20260716]]
