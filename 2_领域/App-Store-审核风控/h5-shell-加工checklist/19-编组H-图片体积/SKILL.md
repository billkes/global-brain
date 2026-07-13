---
name: check-h5-shell-image-size
description: >-
  带壳 H5 产包后加工 **编组 H（#19）**：扫描 Native imageset/appiconset 与 h5/assets 栅格图，
  单张须 ≤300KB。**编组 A 真图写入后必跑**。检测后提示用户是否压缩。
---

# 19 图片资源大小检测 · 编组 H

> **编组 H**：须在 [[2_领域/App-Store-审核风控/h5-shell-加工checklist/01-编组A-启动品牌闪屏一体/SKILL|编组 A]] 真 AppIcon/Launch 写入后再跑；压图后复验编组 A Native 尺寸仍合规。

> 映射 A 面 #3 体积约束 · 流水线 `scripts/batch/image_compress.py`（`MAX_IMAGE_BYTES = 300 * 1024`）。  
> 对照：[[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]] App Icon / launch 体积 canon。

## 检测

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.image_compress import discover_workspace_images, MAX_IMAGE_BYTES, MAX_IMAGE_KB

ws = Path('<工作区>').resolve()
oversized = []
for p in discover_workspace_images(ws):
    n = p.stat().st_size
    if n > MAX_IMAGE_BYTES:
        oversized.append((p.relative_to(ws), n))

if not oversized:
    print(f'✅ 全部 ≤ {MAX_IMAGE_KB}KB')
else:
    print(f'❌ {len(oversized)} 张超限（>{MAX_IMAGE_KB}KB）:')
    for rel, n in sorted(oversized, key=lambda x: -x[1]):
        print(f'  {rel}  {n // 1024}KB')
"
```

扫描范围：

| 路径 | 说明 |
|------|------|
| `<工作区>/{AppName}/assets/img/**` | Native 安装包配图（OC/Swift mediaServe） |
| `<工作区>/h5/assets/**` | **仅 Flutter**；OC/Swift **禁止** `{prefix}_vault/` |
| `<工作区>/**/*.imageset/*` | Native Launch 等 |
| `<工作区>/**/*.appiconset/*` | App Icon |
| `<工作区>/**/assets/images/**` | Flutter 壳 raster（若有） |

排除：`node_modules/`、`h5_site/`、`build/`、`Pods/`、`DerivedData/`、`.git/`

判定：

- 无 raster 或全部 ≤ 300KB → ✅
- 任一 > 300KB → ❌

## 阶段 B 提示（AI 必做）

汇总 #19 为 ❌ 时，**除常规「请选编号修复」外**，追加一句：

> 「以下图片超过 300KB：[列表]。**一般由你本地压缩**（pngquant / ImageOptim / Squoosh 等）。需要我帮忙压缩吗？」

- 用户**未**明确说「帮我压缩」「你来压」「压缩一下」等 → **不自动压缩**，仅列入待修项
- 用户**明确**要求 Agent 压缩 → 进入下方「路径 B」

## 修复

### 路径 A（默认）：用户自行压缩

用户替换或压缩后，Agent 复跑检测直至 ✅。**不擅自改图。**

### 路径 B：用户要求 Agent 压缩

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -m batch.image_compress <工作区>
```

- 每张压至 **≤300KB**（Pillow 质量迭代 + 必要时缩放；macOS 无 Pillow 时回退 `sips`）
- 压完**必须**复跑本节「检测」；`still_over_limit` 非空 → 汇报路径，提示换更小源图或手动处理
- 改动 `h5/assets` 后：`cd <工作区>/h5 && npm run build:deploy`
- 改动 App Icon / Launch 后：确认编组 A（#1+#2）Native 真图尺寸仍合规且体积合规

**禁止**：为压体积换用其他 App 图标；未经用户确认批量覆盖设计稿。

## 提交信息

```
fix(assets): 压缩超限图片至 300KB 以内

压瘦 h5/assets 与 Native imageset 中超 300KB 的 PNG/JPEG/WebP；必要时 rebuild h5_site。
```

## 导航

- 上级：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 规范：[[2_领域/cursor-ios-batch-流水线/h5-shell-启动闪屏时序-pitfalls-20260707]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
