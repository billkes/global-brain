# Letioo · global.css PostCSS @import 构建失败修复

> 2026-07-16 · batch TEST-0714 · `h5_swift_shell` · Letter Brew

## 现象

`npm run build` 失败：

```
[vite:css][postcss] @import must precede all other statements (besides @charset or empty @layer)
global.css:102  @import url('https://fonts.googleapis.com/css2?family=Space+Mono...&family=Syncopate...')
```

## 根因

1. **CSS 语法**：`@import` 写在 `/* THEME:pipeline */` 的 `:root` 块与字体变量之后；PostCSS 要求 `@import` 位于除 `@charset` / 空 `@layer` 外的**所有语句之前**。
2. **字体真源漂移**：`global.css` 导入 Space Mono / Syncopate（旧候选 typography），但 `--gcurc-font-display` 仍为 Calistoga；实际游戏风 pivot 已在 `game-ui.css` 顶部正确 `@import` Fredoka / Nunito，并与 `本包视觉锁.json` / `视觉蓝图.md` 一致。

## 修复

| 文件 | 改动 |
|------|------|
| `h5/src/styles/global.css` | 删除第 102 行错位 `@import`；`--gcurc-font-display/body` 改为 Fredoka / Nunito |

`game-ui.css` 保持不变（已在文件首行 `@import` Google Fonts）。

## 验证

```bash
cd output/Letioo-Swift/Letioo/h5 && npm run build
# ✓ built in ~800ms，dist/index.html 单文件产出正常
```

## 预防

- H5 字体 `@import` **只放一处**（推荐 `game-ui.css` 首行）；`global.css` 的 `THEME:pipeline` 块由流水线自动同步，勿在其后追加 `@import`。
- Agent 改字体时对齐 `本包视觉锁.json` → `googleFontsUrl`，避免三处（global / game-ui / 视觉锁）不一致。

## 同会话流水线提交（h5-shell-pipeline 仓库 · 6 commit）

| commit | 说明 |
|--------|------|
| `b18b116` | feat(batch): iOS 签名从本包登记信息自动同步 |
| `fb5713f` | feat(batch): build.agent 与 native.check 接入混淆与签名同步 |
| `afa4aeb` | fix(batch): settings 页 section 标记与预览锁对齐 |
| `f4c264d` | feat(templates): defaultSeed 提供演示排练种子数据 |
| `c41059e` | chore(task): 切换活跃批次至 Letioo 与 Meowio |
| `a5faf22` | chore(registry): 登记 TEST-0714 批次运行与 combo 台账 |

> 产出目录 `output/` 为 gitignore，CSS 修复仅落本地 Letioo 工作区。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 关联：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0714-LetiooMeowio产包收尾与门禁-20260716]]
- 视觉锁：[[1_项目/h5-shell-pipeline/_sessions/Meowio/h5-shell-pipeline-Meowio-preview.tabs游戏风与p8同步-20260716]]（同批 Fredoka/Nunito 游戏风 pivot）
