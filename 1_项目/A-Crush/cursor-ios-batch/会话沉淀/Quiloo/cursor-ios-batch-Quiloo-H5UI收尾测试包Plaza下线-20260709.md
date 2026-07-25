# Quiloo · H5 UI 收尾 · 测试包名 · Plaza 下线（20260709）

> 日期：2026-07-09  
> 产出：`output/Quiloo-Swift/Quiloo/` · `h5_swift_shell` · 已归档（已从 task.csv 移除）

## 背景

欢迎页 / 章轨 / P1–P5 场景特效已完成。本会话聚焦 **Review / Desk / Compose / Export** 真机验收暴露的 UI 与壳配置问题，并完成 Bridge 测试后的 **Plaza 永久下线**。

## 交付

### 1. Review 对比卡文案裁切

- **现象**：`#/review` 双折对比卡底部书体名（如 Xingshu）被 `overflow:hidden` 切掉
- **修复**（`pyquy_entry.htm`）：`.c-pyquy-slipItem--dual` 改 `overflow:visible`；fold 纵向 flex；`.c-pyquy-slipRub--dual` 全宽 1:1；`.c-pyquy-slipDualLabel` 两行 + `min-height`

### 2. 周柱形图遮挡文案

- **现象**：Stroke Desk / Weekly Ink Card 柱形盖住「Last 7 days」或柱底被裁
- **根因**：`.c-pyquy-weekChart-bars` 固定高度 + `align-items:flex-end`，分钟数在柱外上溢；`overflow:hidden` 裁切柱底
- **修复**：去掉 bars 固定高度；`.c-pyquy-weekBar-val` 绝对定位于柱顶；网格线用 CSS 变量对齐；导出卡 `overflow:visible`

### 3. New Sheet 向导（尤其 MINUTES 步）

- **现象 A**：下一步后多步内容叠在一起 → 改为 **只渲染当前 pane**（非 CSS 隐藏三 pane）
- **现象 B**：Back/Next 浮在表单上、note 输入被挡 → **根因** `.c-pyquy-stickyFoot` 写在 `.c-pyquy-stickyFoot--compose` 之后，`position:sticky` 覆盖 compose 底栏
- **修复**：`composeFoot` 固定底栏 + `composeScroll` 底部 padding；`styleLocked` 时同步 `store.composeStep=1`；确认后 `brushGate.is-sealed` 缩小圆环

### 4. 测试包名 + 首启网络（对齐 Hathoo OC）

| 项 | 值/动作 |
|----|---------|
| **bundleId** | `test.duckegg.ios`（pbxproj / `本包登记信息.json` / `demo_mock/manifest.json` / `register.json`） |
| **Network.framework** | 显式链接 |
| **ATS** | `192.168.11.74` / localhost 明文 HTTP 例外 |
| **首启网络** | 已有 `NWPathMonitor` + `DataNotAllowed` 重试；补 veil「Waiting for network…」/「Reconnecting…」；`entryURL` 读 `register.json` |
| **Plaza IAP** | `QuilooIAP.storekit` 含 `311400`；Plaza Test Purchase 用 SKU `311400` |

复测：删 App 重装 → 首启允许无线数据后自动进 H5，无需手点 Retry。

### 5. Bridge Plaza 永久隐藏（测试已通过）

- 移除 Settings **Ink bridge tools** 行
- 版本号改普通 `<p>`，删除 `bindPlazaUnlock`（长按/连点）
- `router.dispatch`：`#/plaza` → 重定向 `#/settings`
- `renderPlaza` 代码保留于 monolith（仅开发备查，用户不可达）

## 主要改动文件

| 文件 | 摘要 |
|------|------|
| `h5_site/pyquy_entry.htm` | 对比卡 / 柱图 / compose / Plaza 下线 |
| `Quiloo/PyquyRootController.swift` | veil 网络提示、path monitor 主线程 |
| `Quiloo/PyquyShellConfig.swift` | `register.json` 读 URL；`311400` |
| `Quiloo/Info.plist` | ATS + `app-callback` URL scheme |
| `Quiloo.xcodeproj/project.pbxproj` | bundleId、Network、register.json |
| `Quiloo/register.json` | 登记快照 |
| `Quiloo/QuilooIAP.storekit` | 沙箱 SKU |

## 发版前 checklist

1. `PyquyShellConfig.entryURL` / `register.json` → prod（`https://test.darin.beauty/quiloo/pyquy_entry.htm`）
2. 部署 `h5_site/` 至 prod
3. 多数改动 **未 commit**

## 交叉参考

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-真机首启网络与局域网调试-20260709]] — NWPathMonitor 模式源
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Hathoo/cursor-ios-batch-Hathoo-OC-测试包名与Plaza内购-20260709]] — `test.duckegg.ios` + `311400`
- [[2_领域/cursor-ios-batch-流水线/h5-shell-remote-url-plaza-20260709]]

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Quiloo]]
