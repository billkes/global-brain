# Peopio — AppIcon Agent 重生（2026-07-17）

> 包：`output/Peopio-Swift/Peopio` · batch TEST-0717

## 结论

用 Cursor **GenerateImage** 按 brief 重生 AppIcon；并按编组 A / 视觉锁重生双主题 ambient 壁纸。

- **AppIcon v1**：海军底 + 粗金 P + 厚阶条 → 弃用  
- **AppIcon v2（当前）**：海军底 + 精致金 P + 微光 + 细阶线  
- **Wallpaper v2（当前）**：light `#F8FAFC` 网格+蓝雾+金阶线；dark `#0B1220` 蓝金光晕+细阶线；无字无人

## 规格

| 资源 | 尺寸 | 体积 | Canonical |
|------|------|------|-----------|
| AppIcon v2 | 1024×1024 | ≈446KB | `AppIcon.appiconset/AppIcon.png` |
| Wallpaper light | **1125×2436** | ≈130KB JPEG | `bundled_vault_zq_xr/peopio-stage-wallpaper-light.jpg` |
| Wallpaper dark | **1125×2436** | ≈172KB JPEG | `bundled_vault_zq_xr/peopio-stage-wallpaper-dark.jpg` |

母版：`design_assets/boot-brand/` + `.cursor/.../assets/Peopio-wallpaper-*-v2.png`

## 注意

- 勿用 `pngquant --quality=70-90` 默认档压扁平 AppIcon  
- 壁纸须 JPEG **<300KB**、禁缩像素；9:16 母图 **cover crop** 至 1125×2436（禁拉伸）  
- Clean Build / 重装后 H5 ambient 才吃到新壁纸

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 规范：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 前序：[[Peopio/h5-shell-pipeline-Peopio-Agent生图与Native配图-20260717]]
