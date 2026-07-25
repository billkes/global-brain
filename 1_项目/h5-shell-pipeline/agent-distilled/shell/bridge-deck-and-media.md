# Bridge 牌面与媒体服务

## Must

- 实现 `本包登记信息.json` → `bridgeDeckSelections` **每一维**（call / callback / envelope / mediaServe / errorCode / injectTiming 等）；禁止默认回退单一 canonical 路径。
- H5 请求 shape 与抽中 `bridgeEnvelope` / `bridgeCallStyle` 一致；错误码风格跟抽中 `bridgeErrorCode`。
- 本地媒体：按 `mediaServe` 卡面提供可读路径（自定义 scheme / readFile base64 等）；**禁止**业务层依赖 `file://` 大图。
- Handler 名锁定 `{appSlug}Bridge`；与 H5 同名同 shape。

## Never

- 只实现「postMessage JSON」一种，而登记抽中了其它 call/callback 组合。
- 权限只改 Info.plist、不写 `project.yml`（xcodegen 冲掉）。
- 用代码 prefix 冒充 Bridge 通道名。

## Check

- 对照登记 `bridgeDeckSelections` 逐维有代码路径。
- Plaza（若 Inventory 有）：矩阵能力与 `bridgeCapabilities` 一致且可点通。
