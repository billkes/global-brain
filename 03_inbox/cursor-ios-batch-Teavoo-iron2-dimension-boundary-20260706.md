无新增结论

## 上下文

- 包：Teavoo
- 检查：iron-2 dimension-boundary.mdc（2026-07-06）
- 结论：Provider `ChangeNotifier` 仅位于锁定 models 角色目录 `fttez_core/fttez_mint_vault/`，`MultiProvider` 引导于 `fttez_surface/fttez_flux_gate/`，未新建 `stores/`/`providers/` 等角色文件夹，未混用第二状态库；局部 `setState` 仅用于 splash 勾选、webview 进度、录音计时、表单步进、置顶条 reorder 模式等 ephemeral UI，跨屏刷新走 `context.watch`/`Consumer`/`context.read`；`dual_hub` 主题子目录 `fttez_steep_trace`/`fttez_voyage_leaf` 与 `fttez_skin` 皮肤桶不覆盖 `fttez_mint_vault`/`fttez_flux_gate` 两 opaque 角色目录。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Teavoo]]
