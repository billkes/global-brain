# 启动闪屏交接（shellReady）

## Must

- H5 splash（或首业务页）**双 `requestAnimationFrame` 后**再 `bridge.call('shellReady')`；原生收到后再撤 LaunchVeil。
- Bridge 通道在 **load HTML 之前**注册；entry 可内联 native stub。
- LaunchScreen · `UIWindow` 底色 · LaunchVeil · H5 `/splash` **同色同构**（同图或同构图氛围，不能只靠纯色块）。
- Launch / Veil 填充：优先 **`scaleAspectFill` + clips**；启动图真像素 **1125×2436**、imageset **@3x**。
- `didFinish` / `onPageFinished` **只**做 bridge 注入与超时 fallback，**不**当作「首屏已可见」。

## Never

- `setTimeout(boot, …)` 或固定 delay 当启动完成。
- 用 `onPageFinished` 立刻撤 veil / HUD。
- LaunchVeil 纯色块 vs H5 满屏品牌渐变（撤 veil 二次换色）。
- 系统 `UILaunchScreen` 的 `UIImageName` 当唯一满屏手段却与 Veil 缩放不一致（易 letterbox / 先大后小）。
- 只测热启动；漏 **删 App 重装首次冷启动**。

## Check

- 冷启动：Launch → Veil → H5 无黑/白/换色闪一下。
- 日志或断点：`shellReady` 在首屏合成后、veil 撤前到达。
