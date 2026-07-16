# h5_swift_shell — Bridge 协议与广场页对齐 pitfalls

> 触发：Letioo + Meowio（TEST-0714）产包完成后对照 Seriyy/Dawnii 补齐壳侧 · 2026-07-16

## 现象

1. 真机 Bridge 全失败或 `getDeviceInfo` 广场报错，但 iOS handler 文件已存在
2. 广场页按钮少于 `本包登记信息.json` → `bridgeCapabilities`
3. `xcodegen` 后 Info.plist 权限被冲掉
4. `isNativeShell()` / `vaultAsset` 在壳内不生效

## 根因

| # | 根因 |
|---|------|
| 1 | **H5 `bridge/index.ts` 与原生不一致**：handler 名须 `{appSlug}Bridge`（如 `meowioBridge`），消息体 `{ id, action, payload }`，回调 `window.{appSlug}BridgeCallback`；禁用工件 `prefix`（如 `nwmkh`）或 Teavoo 式 `callbackId` 扁平 body |
| 2 | iOS handler 常缺 `getDeviceInfo` / `copyToClipboard`（H5 `bootstrapSafeArea` 与 Plaza QA 依赖） |
| 3 | 广场 `PlazaView.logic.ts` 仍为脚手架矩阵，未按 `bridgeCapabilities` 扩 `takePhoto`/录音/`getProducts`/`ensureSeedAssets` 等 |
| 4 | `project.yml` 的 `info.properties` 未写权限键时，`xcodegen generate` 会覆盖手改 Info.plist |
| 5 | `vaultAsset.isNativeShell()` 复制模板后未改 handler 名，仍检 `__teavooNative` 或 kit prefix |

## 修复（检查清单）

### iOS

- [ ] handler 注册名 = `{appSlug}Bridge`；`sendSuccess` 调 `window.{appSlug}BridgeCallback`
- [ ] 补 `getDeviceInfo`、`copyToClipboard`；`saveImage` + `saveImageToPhotos` 别名
- [ ] `project.yml`：`ITSAppUsesNonExemptEncryption`、相机/相册/麦克风、`NSAppTransportSecurity.NSAllowsLocalNetworking`
- [ ] `PrivacyInfo.xcprivacy`、`{App}.entitlements`、`{nativeSeedBundleDir}/.gitkeep`
- [ ] `xcodegen generate` → `xcodebuild`

### H5

- [ ] `bridge/index.ts` 对齐 Letioo/Seriyy 模式 + `timeoutMs`
- [ ] `PlazaView.logic.ts` 矩阵 = `bridgeCapabilities` + 结构化日志
- [ ] `PlazaView.vue` 独立滚动（`flex` + `overflow-y: auto`）
- [ ] `vaultAsset.isNativeShell()` 检 `__{appSlug}Native` 与 `messageHandlers.{appSlug}Bridge`

### 验权

- Settings 长按版本 3s → `#/plaza` → 逐项点通；IAP 广场 SKU 固定 `311400`

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 会话案例：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-LetiooMeowio-Bridge广场页对齐-20260716]]
- 规范：[[docs/H5壳广场页规范]]（h5-shell-pipeline 仓）
