# 原生 LaunchVeil 与启动色

## Must

- 四层同色：`LaunchScreen` · `UIWindow.backgroundColor` · LaunchVeil 图/HUD · H5 splash 底。
- Swift/OC：`shellReady` 前保留 Veil；`didFinish` 只注入 bridge + 超时 fallback。
- Veil 用与启动图同构的 `launch_placeholder`（或等价资产），**scaleAspectFill**；imageset **@3x**、**1125×2436**。
- `project.yml` / Info 写齐权限与 ATS 本地网络等键，避免 `xcodegen` 冲掉手改。
- Bridge handler 名与 H5 `{appSlug}Bridge` 一致；补齐广场依赖的 `getDeviceInfo` / `copyToClipboard` 等。

## Never

- 只改 storyboard 不改 Window / Veil 色（首帧闪异色）。
- Veil 纯色块、H5 splash 另套品牌渐变。
- `UILaunchScreen` `UIImageName` 居中等比与 Veil 裁切放大混用导致 Logo 跳动。
- 权限只改 Info.plist 不进 `project.yml`。

## Check

- 冷启动无黑/蓝/白闪；Veil 与 H5 splash 视觉连续。
- `xcodegen generate` 后权限键仍在。
