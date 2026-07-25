# H5：弹层 z 与 Tab 保活

## Must

- `TabLayout` `defineOptions({ name: 'TabLayout' })` + 根 `keep-alive` include；Tab 内 keep-alive，禁 `out-in`。
- Hub / 大网格页：`onActivated` 轻量 `refresh()`，避免返回后点击无响应。
- 全局 z：`media` > `event` > `sheet`；拍照/相册/权限说明不得被挑战 veil 挡住。
- 隐藏原生 `<audio controls>`；用品牌播放条（去风味）。
- 路由离开或 Tab `onDeactivated`：关掉 picker / sheet / toast 级 live overlay。

## Never

- 子页卸载整棵 Tab 树后再全量挂载 Hub。
- 未设 z 变量、靠偶然叠层顺序。
- 系统音频控件直接露在业务 UI 上。

## Check

- 真机 Tab 连切 + 子页往返：无卡死、Hub 可点。
- 弹层内 Snap：菜单在最前且可关干净。
