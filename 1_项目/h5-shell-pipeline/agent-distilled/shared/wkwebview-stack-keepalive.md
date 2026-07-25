# WKWebView：Tab keep-alive 与层叠

## Must

- Tab 内 `keep-alive`（建议 `:max="3"`）；根级保留 `TabLayout`，避免进子页卸载整棵 Tab 树。
- 去掉 Tab 切换 `mode="out-in"`（先拆大网格再挂载会导致真机卡死）。
- 功能页减弱全局 ambient（多路 blur + 无限动画）；Dock 优先实色，慎用持续 `backdrop-filter`。
- `:root` 定义 z 阶梯：**media ≥ 200 > event ≥ 140 > sheet ≥ 130**（拍照/相册 sheet 不得被 event veil 挡住）。
- Teleport 弹层：`onDeactivated` 关闭 picker / photo sheet / 其它 live overlay。

## Never

- 子页路由挂在 `TabLayout` 外导致返回 Hub 全量重挂、按钮失灵。
- 未定义 z 阶梯却叠多层 modal。
- 真机只靠模拟器手感验收 Tab 切换。

## Check

- 真机：Tab1↔Tab2 连续切换不发烫卡死；进子页返回 Hub 可点。
- 挑战/表单内打开拍照菜单：菜单在最前。
