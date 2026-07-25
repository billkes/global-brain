# h5-shell-pipeline — Temioo H5 加工 UI 与 vault 配图修复（20260713）

> 工作区：`h5-shell-pipeline/output/Temioo-OC/Temioo/`  
> 对话范围：Temioo OC 产包后 H5 本地 dev 加工、UI 美化、默认 seed 配图展示、音频备注、导出修复。

## 背景

Temioo（`h5_oc_shell`）在 `npm run dev` 本地预览时，Wizard Step 4 带 `slideRefPath` 的 section 显示绿底「Preview unavailable」；终端报 `Dynamic require of "node:fs"`（`/assets/uhfnf_vault/*.jpg` 返回 500）。同会话还完成多项 H5 加工与流水线模板同步。

## 完成项

| 主题 | 结论 | 关键路径 |
|------|------|----------|
| plan.gate WARN | Temioo 复跑 soft count → 0 | `scripts/batch/pipeline_gates.py` 等 |
| 编组 E H5 去风味 | audit 0 项 | `h5_deflavor_audit.py` |
| 编组 I 默认首发数据 | 3 草稿 + 3 runs；seed 图走 vault 路径 | `defaultSeed.ts` · `copy-to-h5-site.mjs` |
| Wizard UI | Step 1–4 标签/hint/placeholder；Step 4 全宽 slide preview | `WizardView.vue` · `.logic.ts` |
| Run Review | RunDetail 美化 + voice memo UI | `RunDetailView.vue` |
| Live 录制 | `voicePath` on `SectionMark`；Native `startRecord`/`stopRecord`/`playAudio` | `LiveView.*` · `UhfnfHostController.m` |
| Rhythm Export | Canvas 节奏卡 + base64 写文件；dev 无 Bridge 降级 | `ExportView.logic.ts` · `lib/rhythmCard.ts` |
| Tab 底距 | `.page-shell` 底部 `--uhfnf-page-bottom-gap: 20px` | `global.css` |
| **vault 配图 dev 展示** | `/assets/uhfnf_vault/*.jpg` HTTP 200；Wizard 大图正常 | 见下节 |
| 流水线模板 | `vite.config.ts` 去 fs 中间件；`vaultAsset.ts` 子路径 URL；scaffold 自动 symlink | `data/static/templates/h5_vite/` · `h5_vite_scaffold.py` |

## vault 配图根因与修复（本次重点）

### 现象

- Wizard Step 4：有 `slideRefPath` 的 section 触发 `<img @error>` → 绿底「Preview unavailable」
- 终端：`Failed to resolve` / `Dynamic require of "node:fs"` 访问 `/assets/uhfnf_vault/seed_slide_*.jpg` 时 500
- seed 数据路径：`assets/uhfnf_vault/seed_slide_{cs101,pol220,bio105}.jpg`（`defaultSeed.ts`）

### 根因

1. **dev 静态服务**：`vite.config.ts` 自定义 `serveBundledAssets` 中间件用 `node:fs`；Vite 6 ESM 打包后触发 dynamic require，中间件失败 → `/assets/*` 500
2. **URL 拼接**（次要）：`new URL(rel, window.location.href)` 在 `h5_site/temioo/index.html` 子路径部署时需按 pathname 目录拼接

### 修复

| 层 | 做法 |
|----|------|
| dev / preview | 去掉 `serveBundledAssets`；`h5/public/assets/{prefix}_vault` → `../../assets/{prefix}_vault` 符号链接，走 Vite 原生 `public/` |
| 运行时 URL | `vaultAsset.ts` 新增 `pageBasePath()`，`origin + pageDir + assets/...` |
| 生产部署 | 不变：`npm run build:deploy` → `copy-to-h5-site.mjs` 复制 `h5/assets/{prefix}_vault/` → `h5_site/{slug}/assets/` |
| 流水线 | `ensure_public_vault_symlink()` 写入 `h5_vite_scaffold.py` |

### 验证（2026-07-13 21:18）

```bash
curl -sI http://localhost:5174/assets/uhfnf_vault/seed_slide_cs101.jpg   # 200
curl -sI http://localhost:5174/assets/uhfnf_vault/seed_slide_pol220.jpg  # 200
curl -sI http://localhost:5174/assets/uhfnf_vault/seed_slide_bio105.jpg # 200
```

本地 dev：**硬刷新**（Cmd+Shift+R）后 Wizard Step 4 选 CS101 / POL220 / BIO105 草稿可见大图。

## dev vs 模拟器

| 场景 | 读什么 | 配图要求 |
|------|--------|----------|
| `npm run dev` | `http://127.0.0.1:5174/` | `public/assets/uhfnf_vault` symlink 即可 |
| Xcode 模拟器 | `h5_site/temioo/index.html` | 须 `build:deploy`；`h5_site/temioo/assets/uhfnf_vault/` 已有 3 张 seed |
| 用户 pick 图 | `poses/pose_*.jpg` | Native `uhfnfasset://local/poses/...` |

## 未结 / 待真机

- AppIcon 1024 xcodebuild（编组 #1）— 历史项
- `dev.h5.gate` 软警告 3 条 — 不阻塞编组 E
- 冷启动 / 核心 Tab 真机走通 — 加工索引待勾选

## 关联加工索引

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/H5壳加工索引-20260713]] — 18 步 checklist + 编组 I/E
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-vite-bundled-vault配图dev服务-20260713]] — 流水线模板级 fix

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
