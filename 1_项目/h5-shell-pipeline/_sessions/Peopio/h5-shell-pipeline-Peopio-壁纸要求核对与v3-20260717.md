# Peopio — 氛围壁纸要求核对与 v3 重生（2026-07-17）

> 触发：用户指出壁纸不满足要求，要求在第二大脑仔细核对。

## 第二大脑壁纸要求（汇总）

来源：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]] · [[Yeario/h5-shell-pipeline-Yeario-Agent壳配图与Native壁纸Seed-20260717]] · [[Seriyy/h5-shell-pipeline-Seriyy-H5对比度与滚动收尾-20260716]] · `ambient-canvas-brief.md`（Peopio）

| # | 要求 | 说明 |
|---|------|------|
| 1 | **1125×2436** 硬锁 | cover crop 至目标像素；禁拉伸缩像素 |
| 2 | Native 单份 | `assets/{混淆 raster}/…-stage-wallpaper-{light,dark}.*`；CDN 不含 |
| 3 | 体积 | JPEG **<300KB** 可接受（与 mime/`ambientWallpaper.ts` 一致）；PNG 亦可（Yeario） |
| 4 | Agent 生图 | 须 `GenerateImage`；禁 Pillow 程序化顶替生产 |
| 5 | **视觉锁底色** | light=`#F8FAFC`；dark=`#0B1220` |
| 6 | **motif 同构** | Peopio=`wizard_pipeline`：细水平阶线 + 边缘雾，非无关 SaaS 灰渐变 |
| 7 | **中心留白** | 大块 quiet center 给半透明卡片/文字；装饰只靠边 |
| 8 | **深色禁浅心** | 深色壁纸中心不可留浅色「纸面」（Seriyy：灰字压浅心不可读） |
| 9 | 无字无人 | 禁 wordmark / 人脸 / 档案卡实体（Launch 才有） |
| 10 | Bridge 加载 | `readFile`/`mediaServe`→blob；禁 CSS custom scheme |

对照合格样例：Yeario light（奶油底+轨道 motif+中心空）/ dark（深底+弱装饰）。

## v2 失败点

- 深色带亮带/金属鳍/风景，中心对比度差  
- 浅色底金阶条过粗，抢 UI  
- motif 不够 `wizard_pipeline`

## v3 已落盘

| 资源 | 尺寸 | 体积 |
|------|------|------|
| light | 1125×2436 | ≈229KB |
| dark | 1125×2436 | ≈249KB |

Canonical：`ios/Peopio/assets/bundled_vault_zq_xr/peopio-stage-wallpaper-*.jpg`

## v3→v4 根因（真机「不满足」）

| 问题 | 修复 |
|------|------|
| `global.css` ambient token 漂成 Yeario 橙/青绿 | 改回视觉锁海军/金 |
| 壁纸 `opacity:0.55`（Yeario 0.92）+ 厚 base 遮罩 | 升至 0.92；`data-beydd-wallpaper` 时压低 base/mesh/grid |
| 构图偏稀 / 深色风景 | light 水彩海军金雾；dark 抽象无风景 |

## v4 落盘

| 资源 | 尺寸 | 体积 |
|------|------|------|
| light | 1125×2436 | ≈295KB |
| dark | 1125×2436 | ≈234KB |

## 旁注（已修 · 2026-07-17 18:13）

`LaunchBackground.colorset`：light → `#F8FAFC`；dark / universal 默认仍 `#0B1220`。


## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 规范：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
- 易错：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]]
