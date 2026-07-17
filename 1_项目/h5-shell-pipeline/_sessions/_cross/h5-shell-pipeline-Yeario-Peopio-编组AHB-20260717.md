# Yeario + Peopio · 编组 A/H/B 加工（2026-07-17）

> 续 [[_cross/h5-shell-pipeline-Yeario-Peopio-H5业务编组DIEL-20260717]]  
> 本轮：启动品牌（A）→ 图片体积（H）→ H5 入口 ATS（B）

## 结果

| 编组 | Yeario | Peopio |
|------|--------|--------|
| A 启动品牌闪屏 | ✅ AppIcon 1024 已齐；Launch **重生** 1125×2436（同心圆+文案） | ✅ 生成真图（双人像卡 motif）替换 PLACEHOLDER；LaunchBackground 补 light/dark |
| H 图片体积 | ✅ Launch ≈299–307KB（略超可接受，保尺寸） | ✅ AppIcon 107KB · Launch 290KB；**保尺寸** pngquant |
| B 入口部署 | ✅ `http://192.168.11.74:5174/` + ATS | ✅ 同 |

`./run.sh h5-post` 双包 **产后检查通过**。

## 关键修复

1. **Peopio**：PLACEHOLDER AppIcon/Launch → GenerateImage 真图；写入 Native + `design_assets/boot-brand`
2. **Yeario**：补 `design_assets/.../AppIcon-1024.png`；Launch 被旧 compress 缩像素后重生
3. **流水线**：`image_compress.is_dimension_locked_asset` 增锁 `AppIcon.png` + `LaunchPlaceholder.imageset`（大小写）
4. **Splash**：Yeario `SplashView` 透明底；shellReady 双包已有
5. **B**：`--sync-dev-url`（须非 sandbox，否则会落到 `127.0.0.1`）

Peopio 全链路 Agent 配图（壁纸/Seed/Bridge）见 [[Peopio/h5-shell-pipeline-Peopio-Agent生图与Native配图-20260717]]。

## 坑

- `image_compress` 旧逻辑只锁 `AppIcon-1024.png` + `launch_placeholder.imageset` 小写 → `AppIcon.png` / `LaunchPlaceholder.imageset` 会被缩像素
- sandbox 下 `detect_lan_ip()` 失败会写 `127.0.0.1`，真机须用 LAN IP 再跑 `--sync-dev-url`

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 总篇：[[_cross/h5-shell-pipeline-Yeario-Peopio-产包后加工DIEL-AHB-20260717]]
- checklist：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]] · [[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 前序：[[_cross/h5-shell-pipeline-Yeario-Peopio-H5业务编组DIEL-20260717]]
