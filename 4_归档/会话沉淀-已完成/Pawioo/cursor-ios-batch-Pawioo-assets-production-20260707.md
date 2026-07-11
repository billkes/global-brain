# Pawioo assets production（2026-07-07）

- 本包为 H5 壳，`lib/` 无 `Image.asset` 活跃位图槽位时，Phase Assets 应按 `0/0` 处理，不强行补业务 PNG。
- 仅保留 WebView 入口 `assets/paaew_vault/paaew_entry.htm`，删除未被代码/seed 引用的 `assets/*_slot.txt` 占位文件。
- iOS 侧只需补齐 `AppIcon.appiconset` 的 `AppIcon.png`、`AppIcon-dark.png`、`AppIcon-tinted.png` 三张 1024 图；LaunchScreen 维持纯色背景即可。

## 导航
- 上级：[[00_meta/MOC-全局大脑]]
