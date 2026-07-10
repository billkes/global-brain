# H5 Shell 深色主题 pitfalls

> 跨包先例：**Mockoo**（首案）· **Prepoo**（2026-07-10）  
> 适用：Vue 3 + `global.css` token 体系的 h5_swift_shell / ChicVerse 系 H5

## 标准实现清单

| 步骤 | 做法 |
|------|------|
| 1. Composable | `useTheme.ts`：`applyThemePreference` · `setThemePreference` · `initTheme` · `watchSystemTheme` |
| 2. DOM 标记 | `document.documentElement.dataset.theme = 'light' \| 'dark'`（resolved，非 preference） |
| 3. CSS | 颜色 token 写在 `:root[data-theme='light']` 与 `:root[data-theme='dark']`；结构 token（radius/font）留在 `:root` |
| 4. `color-scheme` | 各主题块内设 `color-scheme: light/dark`，原生表单/滚动条跟随 |
| 5. `theme-color` meta | `syncThemeColor` 随 resolved 主题更新 |
| 6. 首屏防闪 | `index.html` 内联脚本：`matchMedia('(prefers-color-scheme: dark)')` 在 bundle 前设 `data-theme` |
| 7. 启动 | `main.ts` 最早调用 `initTheme()`；IDB 加载后 `applyActiveTheme` 覆盖用户偏好 |
| 8. 设置 UI | Settings → Appearance：Light / Dark / System 三 chip |
| 9. 持久化 | 写入 settings/prefs（如 `FamilySettings.theme`），导出 schema 加可选枚举 |
| 10. 硬编码清扫 | TabBar 背景、日历格、列表分隔线、`.remind-note` 等改 CSS 变量，禁 `rgba(15,23,42,…)` 写死 |

## 常见遗漏

| 现象 | 根因 | 修复 |
|------|------|------|
| 系统暗黑但 App 仍浅色 | 仅有 `:root` 浅色变量，无 `data-theme='dark'` 块 | 补深色 token 全集 |
| 切换后 TabBar/日历仍白 | scoped 或组件内写死 `#fff` / `rgba(255,…)` | 抽 `--tab-bar-bg` · `--cal-day-bg` 等 |
| 首屏闪白 | 等 Vue mount 才读 IDB 设主题 | `index.html` 内联 system 预判 |
| System 模式不跟系统变 | 未 `watchSystemTheme` | preference 为 `system` 时监听 `matchMedia` change |
| 导入旧备份丢主题 | `exportSchema` 未解析 `theme` | 可选字段 + `readEnum` |
| 装饰背景过亮 | `DeskBg` SVG/orb 透明度与浅色相同 | 深色模式降低 mesh/art opacity |
| 浅色整体偏灰/偏暗 | 卡片单层半透明 tint 不足 | 分层 pearl 底 + `--gradient-panel` 半透明渐变 + 轻 glass |
| 浅色调色后过白无层次 | 底/卡/按钮同 `#fff` 系 | 底用 tinted neutral（如 `#e8f2f0`）；卡片/按钮独立 gradient token |
| 浅色背景纹理不可见 | `VitrineBg`/mesh/grid opacity 过低 | 提高纹理 token 与各层 opacity；必要时放宽 mesh mask |

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
