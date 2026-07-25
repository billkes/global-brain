# cursor-ios-batch · H5 调试工具 eruda 落盘（2026-07-07）

## 背景

纯血 H5（InAppWebView 本地 asset）真机调试缺少 Chrome DevTools，需引入 [eruda](https://eruda.liriliri.io/) v3.4.3 作为**临时**移动端调试面板。

触发场景：Pawioo（`h5_shell`）排查 `paaew_entry.htm` 时；交付物归属 **cursor-ios-batch 仓库**，非单包 output。

## 结论

| 项 | 路径 |
|---|---|
| 源文件 | `cursor-ios-batch/data/static/debug/eruda.js`（488 KB） |
| 使用规范 | `cursor-ios-batch/docs/调试工具-eruda使用规范.md` |
| 文档索引 | 已写入 `docs/文档索引.md` §四 |

**原则**：测试时拷入目标 H5 工程 → 入口 HTML 插两行 `<script>` → 调完删除引用与 `debug/` 目录；仓库源文件保留，禁止随提审发布。

## 过程要点

1. 初版方案过复杂（hostname / Flutter 注入 `__PAAEW_ENV__` / 动态加载三路 OR）— 用户要求简化为「拷贝 + 规范 + 调完移除」。
2. 首次误落 `output/Pawioo-Flutter/.../assets/paaew_vault/debug/` — 已纠正并清理。
3. 正确落点：`data/static/`，与 `iap-products.json`、`templates/` 等同层静态资产。

## 启用（目标 H5 工程）

```bash
mkdir -p output/<包名>/assets/<vault>/debug
cp data/static/debug/eruda.js output/<包名>/assets/<vault>/debug/eruda.js
```

入口 HTML（业务 `<script>` 之前）：

```html
<script src="./debug/eruda.js"></script>
<script>eruda.init();</script>
```

## 移除（调完必做）

1. 删入口 HTML 中上述两行。
2. `rm -rf output/<包名>/assets/<vault>/debug`

## 踩坑

- InAppWebView 加载本地 asset **无 hostname**，不可用 `location.hostname` 判环境；本方案不做环境门禁，靠人工插删脚本。
- 勿静态长期引用：488 KB 会进 Release 包且面板可被用户看到。
- `data/static/debug/eruda.js` 为仓库 canonical 源，output 内副本为临时拷贝。

## 关联包

- Pawioo（`h5_shell`，已归档）— H5 入口示例 `assets/paaow_vault/paaow_entry.htm`

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- [[2_领域/cursor-ios-batch-流水线/h5-eruda-临时调试面板-20260707]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
