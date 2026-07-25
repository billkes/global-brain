# Hathoo H5 entry JS 语法错误致空白屏（20260709）

> 包：Hathoo · `h5_flutter_shell` · `assets/hrvo_vault/hrvo_entry.htm`

## 现象

- App WebView 或浏览器直开 `hrvo_entry.htm`：仅深蓝渐变背景（`.u-hrvo-root`），无 Splash / Welcome / Tab
- 刷新无效；与 Flutter 壳预热空白（纯色 `#0B1020`）不同——后者无顶部 radial-gradient 光晕

## 根因

内联 JS 字符串拼接引号错误，整段 IIFE **解析失败**，`boot()` → `U.router.dispatch()` 从未执行，`#hrvo-root` 保持空 div。

| 行 | 错误 | 修复 |
|----|------|------|
| 478 | `"</button></div>' +` 双引号后多余 `'` | `"</button></div>" +` |
| 580 | 单引号串内 `class='c-hrvo-type-sub'` | `class=\"c-hrvo-type-sub\"` |
| 630 | 同上 | 同上 |

验证：`node --check <(sed -n '204,1011p' hrvo_entry.htm)` 应无 SyntaxError。

## 浏览器直开开发

- **勿** `file://` 双击；在 vault 目录 `python3 -m http.server 8765`
- 修语法后 pathname 为 `/hrvo_entry.htm`，`parsePath` 原逻辑不会落 `/splash`
- 已加：`p.endsWith("hrvo_entry.htm") → /splash`（仅影响浏览器直开，App `flutter-asset://` 不受影响）

## 修复提交

- 文件：`Hathoo/assets/hrvo_vault/hrvo_entry.htm`（4 处：3 引号 + parsePath）
- App 验收须 **full rebuild**（vault 改动不进 Hot Reload）

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-hathoo-h5-resume-audit-fixes-20260709]] — parsePath 勿白名单打回 drill-down
- [[2_领域/cursor-ios-batch-流水线/h5-monolith-hard-verify-pitfalls-20260708]] — monolith 内联 JS 自检

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Hathoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
