# Yeario + Peopio · H5 业务编组 D/I/E/L（2026-07-17）

> 产包后加工 · checklist 编组 **D / I / E / L**（H5 业务面）  
> 工作区：`output/Yeario-Swift/Yeario` · `output/Peopio-Swift/Peopio`

## 检测汇总

| 编组 | Yeario | Peopio |
|------|--------|--------|
| D 首屏合规（Legal + 禁 demo CTA） | ✅ | ✅ |
| I 默认首发数据 | ✅（seed 图在 `ye_seed_bundle_uv` / `xpdc_photos_seed_xi`） | ✅（人物档案无配图字段） |
| E 去风味 | ✅ | ✅（另有 keep-alive 警告 → 编组 K） |
| L 视觉锁 | ❌→✅ | ❌→✅ |

## 本轮修复（编组 L）

**根因**：`typographyTokens` 值为完整串（如 `Inter 700 28px`），gate 要求该串出现在 `h5/src/styles/global.css` 或 `h5/index.html`；Peopio 虽已加载 Lexend，但未写入 token 字面量；Yeario 误用 Calistoga / Space Mono，与锁（全 Inter）不一致。

**修复**：

- Yeario：`global.css` 增加 `TYPO:lock` 块（Inter 字阶 CSS 变量 + token 注释）；`index.html` 引入 Google Fonts Inter
- Peopio：`global.css` 增加 `TYPO:lock` 块（Lexend + Source Sans 3 字阶）
- 双包 `npm run build:deploy`；`collect_h5_visual_lock_violations` 无 `visual:`

## 未纳入本轮（已由 A/H/B 消化）

| 项 | 状态 |
|----|------|
| Yeario AppIcon `design_assets/.../AppIcon-1024.png` | ✅ 已补 |
| 双包 ATS / LAN dev URL | ✅ `--sync-dev-url` |
| Peopio Tab keep-alive 警告 | ⏳ 编组 K |

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 总篇：[[_cross/h5-shell-pipeline-Yeario-Peopio-产包后加工DIEL-AHB-20260717]]
- checklist：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Yeario]] · [[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
- 续篇：[[_cross/h5-shell-pipeline-Yeario-Peopio-编组AHB-20260717]]
