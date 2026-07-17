# Meowio — Welcome 进度条真机修复 · H5 部署 · CDN URL

> 日期：2026-07-17  
> 包：`output/Meowio-Swift/Meowio` · batch TEST-0714

## 背景

真机 Welcome 漫画页点 **Next** 时底部 `cat-run` 进度条「抽搐」，**Prev** 不明显。用户随后要求清理旧构建、打包 H5、WebView 切部署 URL。

## 一、进度条抽搐（根因与修复）

| 根因 | 说明 |
|------|------|
| 双重插值 | JS `setInterval(28ms)` + CSS `transition: width/left 0.05s` |
| 不同步 | fill 用 `width%`，猫用 `calc(% - 18px)`，子像素舍入不一致 |
| transform 冲突 | bob 动画改 `transform`，覆盖定位用 `translateY` |

| 修复 | 文件 |
|------|------|
| `requestAnimationFrame` + 420ms ease | `WelcomeView.logic.ts` |
| 猫 `left: runProgress%` + `translate(-50%, -58%)` | `WelcomeView.vue` |
| bob 移到内层 `.cat-run__cat-bob` | `WelcomeView.vue` + `game.css` |
| 去掉 fill/left 的 CSS transition | `game.css` |

## 二、H5 打包

```bash
rm -rf h5/dist h5_site/meowio h5/node_modules/.vite
cd h5 && npm run build:deploy
```

产物：`h5_site/meowio/index.html`（~680KB · gzip ~259KB）

## 三、WebView 切生产 URL

| 文件 | 值 |
|------|-----|
| `rzwd_shell_config_ky.swift` → `wbh5EntryUrlLw` | `https://test.darin.beauty/meowio/` |
| `本包登记信息.json` → `h5EntryUrl` | 同上 |
| `h5EntryUrlDev` | 仍保留 LAN（本地 Vite） |

**注意**：须先将 `h5_site/meowio/` 上传 CDN，否则真机离线重试。

## 四、同批其它改动（Settings）

- 移除 Settings **Bridge Plaza** 入口与版本号长按进 Plaza
- `seed_polaroid_calm_01.jpg` / `launch_placeholder.png` 体积压缩（git 提交）

## 验证

- 真机 Welcome：Next/Prev 进度条平滑
- 上传 CDN 后：壳重装 → 加载远程 monolith

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- Welcome 漫画总览：[[Meowio/h5-shell-pipeline-Meowio-iOS资源与Welcome漫画引导-20260717]]
- Launch/Native 资源：[[Meowio/h5-shell-pipeline-Meowio-H5商店Native启动资源-20260717]]
