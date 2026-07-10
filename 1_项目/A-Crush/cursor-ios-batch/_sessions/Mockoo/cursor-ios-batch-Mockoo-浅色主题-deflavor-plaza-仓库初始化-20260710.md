# Mockoo 浅色主题收尾 · deflavor · Plaza · 内购 · 仓库初始化

> 2026-07-10 · h5_swift_shell · 活跃批次 task.csv · 远程已推送

## 背景

Mockoo H5 + Swift WKWebView 壳进入 UI 收尾：浅色主题多轮视觉反馈、输入框去风味、Plaza 测试入口、键盘 accessory 灰条、Legal/内购页 polish，最后 `git init` + 拆分 7 次中文 commit 推送 CodeUp。

**仓库**：`https://codeup.aliyun.com/6366640f0cd435624679b545/linlin/Mockoo-Swift.git` · 分支 `main`

## 交付摘要

| 主题 | 路径 / 说明 |
|------|-------------|
| 浅色主题分层 | `h5/src/styles/global.css` · `h5/src/components/VitrineBg.vue` |
| 输入去风味 | `h5/src/services/deflavor.ts` · `.input-field` in `global.css` |
| Placeholder | `NewPersonView` · `SearchView` · `FeedbackView` · `LogDetailView` |
| DateField | emoji → `fa-calendar` |
| Plaza 入口 | `h5/src/composables/usePlazaGate.ts` · Settings 长按 Version 3s + 进度条 · `/plaza` → `PlazaView.vue` |
| 键盘 accessory | `ios/.../XucfwWebViewDeflavor.swift` — swizzle `WKContentView`/`WKCompositingView` `inputAccessoryView` → `nil`；`MockooApp.swift` install |
| Legal 双关闭 | `h5/src/components/LegalModal.vue` — 去底部 Close，保留 header ✕ 44×44 |
| 内购页 | `h5/src/views/ribbon/StoreView.vue` + `global.css` store 卡片类；对比度修 `store-balance__note` · `store-regular-card__label` |
| Git | 7 commit 中文 message；`h5/.gitignore` 忽略编译产物 `vite.config.js` |

## 浅色主题迭代结论

### 1. 偏暗 → 提亮

**现象**：浅色模式下整体发灰、卡片不够亮。

**修复**：卡片由纯半透明改为 **分层 tint + 轻微 glass**；提高 surface token 亮度。

### 2. 纹理过淡

**现象**：VitrineBg 网格/mesh 几乎不可见。

**修复**：提高 `--grid-line` 等纹理 token 与 `VitrineBg` 各层 opacity；放宽 mesh mask。

### 3. 过白无层次

**现象**：全 `#fff` 系，底/卡/按钮糊成一片。

**修复**：
- 页面底：**青绿珍珠** tint（如 `#e8f2f0`），非纯白
- 卡片/按钮：`--gradient-panel` 等半透明渐变，对齐深色主题分层逻辑
- glow/grid  opacity 与深色块对称调参

→ 跨项目提炼见 [[h5-dark-theme-pitfalls-20260710]] 浅色调参表。

## 输入框去风味

| 项 | 做法 |
|----|------|
| H5 | `type="search"` → `text` + `inputmode="search"`（`deflavor.ts`） |
| CSS | `.input-field` 统一 neutral 边框/底；`::placeholder` · autofill · 隐藏 search decoration |
| iOS | **须重编壳**，H5 热更无法去掉 prev/next/done 灰条 |

## Plaza 测试入口

- 路由：`/plaza` → `PlazaView.vue`
- 触发：Settings → Version 行 **长按 3s**，带进度条（`usePlazaGate.ts`）
- 先例：[[h5-shell-remote-url-plaza-20260709]]

## Git 提交记录（7）

1. `chore: 初始化仓库与 Git 忽略规则`
2. `feat(ios): 实现 Swift WKWebView 壳层与 Bridge`
3. `docs: 添加产品文档、合规协议与包登记信息`
4. `feat(h5): 添加 H5 工程配置与礼物资源构建脚本`
5. `assets(h5): 添加静态资源、Font Awesome 与种子图片`
6. `feat(h5): 实现 Mockoo Vue 应用与完整业务功能`
7. `chore(h5): 忽略编译生成的 vite.config.js`

## 仍待

- `PrefsView.vue` 本地未提交改动
- `npm run build:ios` 同步 H5 → `Mockoo.html` 后真机复验
- Bridge 相册/相机 · 真机 IAP · Final Gate 去风味审计
- People / Ribbon Hero 对齐 Match/Atlas（延续 [[cursor-ios-batch-Mockoo-底栏凹槽滑动TabBar-20260710]]）

## 关联领域文档

- [[h5-dark-theme-pitfalls-20260710]] — 浅色分层调参（Mockoo + Prepoo）
- [[h5-deflavor-interaction-pitfalls-20260707]] — WK accessory swizzle
- [[h5-shell-remote-url-plaza-20260709]] — Plaza 入口模式

## 导航

- [[索引-Mockoo]]
- [[MOC-cursor-ios-batch]]
