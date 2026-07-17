# Yeario + Peopio · 产包后加工 D/I/E/L + A/H/B（2026-07-17）

> batch **TEST-0717** · `h5_swift_shell` · checklist [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]  
> 工作区：`output/Yeario-Swift/Yeario` · `output/Peopio-Swift/Peopio`

## 会话目标

按 h5-shell 加工 checklist 完成 **H5 业务面**（D/I/E/L）与建议后续 **A → H → B**，使双包 `./run.sh h5-post` 通过。

## 最终状态

| 编组 | Yeario | Peopio |
|------|--------|--------|
| D 首屏合规 | ✅ | ✅ |
| I 默认首发数据 | ✅ | ✅ |
| E 去风味 | ✅ | ✅ |
| L 视觉锁 | ✅ | ✅ |
| A 启动品牌闪屏 | ✅ AppIcon 1024 + Launch 1125×2436 | ✅ PLACEHOLDER→真图 |
| H 图片体积 | ✅ 保尺寸 pngquant | ✅ 同 |
| B H5 入口 | ✅ `http://192.168.11.74:5174/` + ATS | ✅ 同 |

**待后续（未做）**：C IAP · F iOS 清单 · G xcodebuild · J 命名 · **K 真机 WKWebView**（Peopio keep-alive 警告）

## 阶段一 · H5 业务（D/I/E/L）

### 检测

- D/I/E gate 双包初检即 PASS
- L：`visual: 视觉锁字体未在 H5 落地` — `typographyTokens` 完整串（如 `Inter 700 28px`）须出现在 `global.css` / `index.html`

### 修复

| 包 | 动作 |
|----|------|
| Yeario | `global.css` 增 `TYPO:lock`（Inter 字阶变量 + token 注释）；`index.html` Google Fonts Inter；`SplashView` 透明底 |
| Peopio | `global.css` 增 `TYPO:lock`（Lexend + Source Sans 3）；`index.html` 已有字体链 |
| 双包 | `npm run build:deploy` |

详述：[[_cross/h5-shell-pipeline-Yeario-Peopio-H5业务编组DIEL-20260717]]

## 阶段二 · A / H / B

### A 启动品牌

| 包 | 动作 |
|----|------|
| Yeario | 已有同心圆 AppIcon/Launch；补 `design_assets/.../AppIcon-1024.png` gate；Launch 被误 compress 缩像素后 **重生** 1125×2436 |
| Peopio | AppIcon/Launch 仍为 PLACEHOLDER → GenerateImage 真图（双人像卡 motif）；`LaunchBackground.colorset` 补 light/dark |

### H 图片体积

- `image_compress` 旧逻辑仅锁 `AppIcon-1024.png` + 小写 `launch_placeholder.imageset` → **`AppIcon.png` / `LaunchPlaceholder.imageset` 被缩像素**
- 流水线已修：`is_dimension_locked_asset` 增上述路径；Peopio/Yeario 用 **pngquant 保尺寸** 压至 ≤300KB（Launch 可略超）

### B 入口部署

- `./run.sh h5-post … --sync-dev-url`（**勿 `--fix`** 盖真图）
- **sandbox 内** `detect_lan_ip()` 失败会写 `127.0.0.1` → 须全权限重跑得 `192.168.11.74:5174`

详述：[[_cross/h5-shell-pipeline-Yeario-Peopio-编组AHB-20260717]]

## 流水线改动（业务仓）

- `scripts/batch/image_compress.py`：`DIMENSION_LOCKED_NAMES` + `LaunchPlaceholder.imageset` 大小写匹配

## 复验

```bash
cd h5-shell-pipeline
./run.sh h5-post output/Yeario-Swift/Yeario
./run.sh h5-post output/Peopio-Swift/Peopio
# 真机 dev：cd output/.../h5 && npm run dev
```

## 提纯（→ 2_领域）

- [[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]] §image_compress 锁 AppIcon.png
- [[2_领域/cursor-ios-batch-流水线/h5-visual-lock-typographyTokens-gate-pitfalls-20260717]]
- [[2_领域/cursor-ios-batch-流水线/h5-shell-Vite冷启动offline-pitfalls-20260714]] §sandbox 127.0.0.1

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]] · [[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 子篇：[[_cross/h5-shell-pipeline-Yeario-Peopio-H5业务编组DIEL-20260717]] · [[_cross/h5-shell-pipeline-Yeario-Peopio-编组AHB-20260717]]
