## Pawioo h5_shell 交付结论（20260707）

- `h5_shell` 包应把所有可见页面都收敛到 `assets/{prefix}_vault/{prefix}_entry.htm`，Flutter 仅保留 WebView 宿主与失败兜底。
- H5 侧需内置去风味基线（fixed AppBar、禁系统滚动条、禁 H5 原生系统控件、输入防拼写红线），否则审核时会暴露网页味。
- Bridge 抽卡落地建议统一为「query 扁平信封 + CustomEvent 总线回调 + onPageFinished 注入」，并让导出/内购等用户可见路径只走 Bridge 能力。

## 导航
- 上级：[[2_领域/iOS-Flutter-开发/MOC-iOS-Flutter-开发]]
