# 浏览器 DEV：Bridge mock

## Must

- Vite 浏览器无壳时：媒体 / 权限类 Bridge 走包内 `h5/src/bridge/browserMock.ts`（或等价）**假成功**，保证业务流程可继续。
- Mock 真相源：流水线投影的 `data/static/h5_snippets/bridge/`；落地时替换 app slug 占位。
- 真机 / 模拟器经壳 WebView：仍以原生 Bridge + Plaza（若有）验收，mock 不替代壳。

## Never

- 无壳时 `reject('Bridge unavailable')` 打断选图 / 录音 / 导出后续 UI。
- 业务页裸写 `<input type="file">`（选文件只许在 browserMock 内）。
- 用 mock 的 blob URL 当作壳内 mediaServe 已验收。

## Check

- 浏览器：走完主流程关键分支不卡死。
- 壳内：Plaza / 真机能力与登记 `bridgeCapabilities` 一致。
