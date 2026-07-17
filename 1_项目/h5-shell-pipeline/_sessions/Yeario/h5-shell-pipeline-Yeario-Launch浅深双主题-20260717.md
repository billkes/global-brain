# Yeario — Launch 浅/深双主题

> 日期：2026-07-17  
> 包：`output/Yeario-Swift/Yeario`

## 问题

上一版 Launch 近纯黑，未跟视觉锁浅/深底；`GrxtLaunchStyleMp` 还写死奶油色，深色模式底色不对。

## 修复

| 项 | 内容 |
|----|------|
| Light Launch | `#F0FDFA` 薄荷奶油底 · 深青字/环 · 单橙点 · 小品牌块 |
| Dark Launch | `#042F2E` 深青绿（非纯黑）· 薄荷字/环 · 单橙点 |
| imageset | `launch_placeholder.png`（any+light）+ `launch_placeholder_dark.png`（dark） |
| LaunchStyle | `UIColor(named: "LaunchBackground")` 跟随 colorset |

尺寸均为 **1125×2436**；light ≈186KB · dark ≈203KB。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]]
- 前序：[[Yeario/h5-shell-pipeline-Yeario-Launch缩小与logo对齐-20260717]]
- 规范：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
