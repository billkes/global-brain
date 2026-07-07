无新增结论

## 上下文

- 包：Temioo
- 检查：iron-2 dimension-boundary.mdc（2026-07-06）
- 结论：MobX `@observable` stores 仅位于锁定 controller 角色目录 `tciz_dock_strip/`，未新建 `stores/`/`mobx/` 等角色文件夹，未混用第二状态库；局部 `setState` 仅用于 splash/recording/webview 等 ephemeral UI，跨屏刷新走 Observer；`single_lane` 将 UI 放在 `tciz_lane/` 但不覆盖 MVC 不透明 stub 目录。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
