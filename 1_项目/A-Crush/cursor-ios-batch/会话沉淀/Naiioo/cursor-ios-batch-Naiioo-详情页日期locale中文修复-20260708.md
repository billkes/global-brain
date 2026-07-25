# Naiioo · 详情页 Saved 日期 locale 中文修复

> 日期：2026-07-08 · 包：Naiioo（h5_shell）· 产出：`output/Naiioo-H5`

## 现象

S05 款式详情页 Saved 行在中文系统 locale 下显示 `Saved 2026年7月8日 · Private ledger`，项目要求 UI 不得出现中文。

## 根因

| 项 | 说明 |
|----|------|
| 非 API | `savedAt` 为本地 `Date.now()` 时间戳，非服务端返回 |
| 非刻意中文 | `"Saved"` / `"Private ledger"` 为硬编码英文 |
| locale 泄漏 | `formatSavedDate()` 使用 `toLocaleDateString(undefined, { month: 'short', day: 'numeric', year: 'numeric' })`，`undefined` 跟随设备 locale |
| Bridge locale 未参与 | Dart `getDeviceInfo` 虽传 `Platform.localeName`，H5 仅消费 `mediaBaseUrl` / `safeArea` |

## 全量扫描结论

`assets/`、`lib/`、`ios/` 运行时源码（dart/js/htm/css/plist/swift）及协议 MD **无硬编码中文**。

其余日期展示已安全：

- 筛选器：`YYYY-MM-DD` ISO
- 月标题 / 导出卡：硬编码 `January`…`December`
- 日期选择器：数字 + ISO

**唯一 locale 风险点**即 `formatSavedDate()`。

## 修复

`formatSavedDate()` 改为硬编码英文短月格式，输出如 `Jul 8, 2026`：

```javascript
function formatSavedDate(ts) {
  if (!ts) return '';
  try {
    var d = new Date(ts);
    if (isNaN(d.getTime())) return '';
    var months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    return months[d.getMonth()] + ' ' + d.getDate() + ', ' + d.getFullYear();
  } catch (e) {
    return '';
  }
}
```

## 改动文件

| 文件 | 说明 |
|------|------|
| `Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_core.js` | 运行时加载（`zsnar_entry.htm`） |
| `Naiioo/assets/zsnar_vault/zsnar_panels/zsnar_render.js` | 同步保持一致 |

修复后 `assets/` + `lib/` 内无 `toLocaleDateString` / `toLocaleString` 调用。

## 验收

- 中文 locale 模拟器打开已保存款式详情 → `Saved Jul 8, 2026 · Private ledger`
- 全 App UI 无「年月日」等中文字符

## 后续注意

h5_shell 包禁止对 UI 可见日期使用 `toLocale*(undefined, …)`；统一硬编码英文或显式 `'en-US'`（推荐硬编码，与月标题数组一致）。

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
