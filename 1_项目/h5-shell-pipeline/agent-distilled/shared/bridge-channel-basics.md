# Bridge 通道与广场页基础

## Must

- Handler 名 = `{appSlug}Bridge`；消息体 `{ id, action, payload }`；回调 `window.{appSlug}BridgeCallback`。
- H5 `bridge/index.ts` 与原生 handler **同名同 shape**；`isNativeShell()` 检 `__{appSlug}Native` 与 `messageHandlers.{appSlug}Bridge`。
- 广场矩阵按钮 = `本包登记信息.json` → `bridgeCapabilities`（含 `getDeviceInfo` / `copyToClipboard` 等依赖项）。
- Plaza 入口隐藏（长按版本等）；独立滚动容器，避免被 flex 压扁。
- Canvas 导出/分享：只喂 `data:` / `blob:` / `https:`；Native 路径先 `readFile`→base64，**失败勿**回退自定义 scheme 给 `drawImage`。

## Never

- 用工件 `prefix` 或旧模板名（如固定旧 native 全局）当唯一通道检测。
- 脚手架广场矩阵不随 `bridgeCapabilities` 扩项。
- `xcodegen` 后权限只手改 Info.plist、不写 `project.yml`（会被冲掉）。

## Check

- 真机：Settings 长按进 Plaza → 能力项与登记信息一致且可点通。
- Export/分享预览：缩略图来自可读 bitmap，非空白污染画布。
