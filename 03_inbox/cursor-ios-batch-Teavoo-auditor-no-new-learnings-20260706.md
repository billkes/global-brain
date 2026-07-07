无新增结论

## 上下文

- 包：Teavoo
- 检查：iron-1 architecture.mdc（2026-07-06）
- 结论：CSV Provider + 简单 MV 已对齐；`pubspec.yaml` 仅 `provider: ^6.1.2`；`FttezAppNotifier`/`FttezIapNotifier` 位于锁定 models 目录 `fttez_mint_vault/`；视图与 `MultiProvider` 位于 `fttez_flux_gate/`；`dual_hub` 下 `fttez_core`/`fttez_surface` 与 opaque 角色目录并存；局部 `setState` 仅用于 webview 进度、录音计时、表单 ephemeral UI，跨屏状态走 Provider。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
