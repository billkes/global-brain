无新增结论

## 上下文

- 包：Mockoo
- 检查：iron-2 dimension-boundary.mdc（2026-07-06）
- 结论：`flutter_bloc` 单栈 Cubit 仅位于锁定 presenter 角色目录 `sofrp_spark_slot/sofrp_bay/`，未新建 `bloc/`/`cubits/` 等角色文件夹，未混用第二状态库；`shell_bay` 的 `sofrp_bay/` 与 `sofrp_shell/` 皮肤桶不覆盖 VIPER 五 opaque 目录；局部 `setState` 仅用于 dialog/flip/webview/photo 等 ephemeral UI，跨屏刷新走 Bloc。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Mockoo]]
