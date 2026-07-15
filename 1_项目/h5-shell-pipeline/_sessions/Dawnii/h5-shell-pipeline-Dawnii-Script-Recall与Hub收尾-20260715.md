# h5-shell-pipeline — Dawnii Script/Recall · Hub 收尾 · Launch 资产（2026-07-15）

> 包：`output/Dawnii-Swift/Dawnii/` · `h5_swift_shell` · TEST-0714 · Dawn00  
> 会话延续：[[Dawnii/h5-shell-pipeline-Dawnii-H5打磨与立方体Replay-20260715]] · [[Dawnii/h5-shell-pipeline-Dawnii-Native氛围壁纸与CDN-20260715]]

## 背景

H5 打磨与 Native 壁纸/CDN 部署后，继续联调 Hub **Today 时间线**、**Script 锁计划 / Skip 回 Recall**、**多步 Recall 聊天**、Seed 资源接入、QA 入口清理，以及 **Launch 占位真图** 与生产部署验收。

## 完成项

| 主题 | 要点 |
|------|------|
| 全局 UI | 按钮交互态、Legal 弹层滚动锁、Settings 内边距、AccentColor、TabBar/TopBar 统一 |
| Today 时间线 | 去掉 View 按钮、全量列表、仅图标 badge、修复 timeline dot 裁切；dock 固定在 TabBar 上方 |
| Recall | 入口改右上角；`RecallSheet` 多步聊天（选 gap 时长 → 标签/时间 → 可选证据图） |
| Script 模式 | 上午无计划时 Script lane；`scriptSheetOpen` 与 **已锁定 script 日** 分离 |
| Lock vs Skip | Lock 写入 5 个 pending block + `recallSnapshot`；Skip 经 `skipScriptPlan` 恢复 snapshot |
| QA 清理 | 移除 Try Script、Settings Demo、Plaza Demo & QA 区块与版本长按入口 |
| Seed 编组 I | `dzvv_seed_bundle_sy` 实拍图 + demo 语音；`EvidenceThumb`、Detail 缩略图、`warmSeedAssets` |
| Launch | AI 闪屏 v2（玻璃卡片 + 立方体 logo + 文案 + ~45% 进度条）→ **1125×2436 JPEG** ~282KB |
| CDN | `useBundledH5 = false` → `https://test.darin.beauty/dawnii/`；`copy-to-h5-site.mjs` 产出 index + baseline.css |

## 踩坑（包内）

### 1. Lock 与 Skip 看起来一样

| 现象 | 根因 |
|------|------|
| 点 Lock / Skip 时间线无差异 | `recalcDay` 经 `mergeTimeline` 把 **合成 gap** 写回 `activities`；Skip 后仍带 gap，与 Lock 后的 pending 块视觉混淆 |
| Script sheet 与锁定态耦合 | `scriptMode` 同时管「规划 UI」与「已锁 script 日」，Skip 只关 sheet 不改数据 |

**修复（`data.ts` + `HubView.vue`）**

- `DayRecord.recallSnapshot`：Lock 前保存 Recall 时间线副本
- `stripSyntheticGaps` / `isSyntheticGap`：评分与展示前剔除 `gap-*` 合成项
- `recalcDay`：**持久化** `stripSyntheticGaps(day.activities)`，评分走 `activitiesForScoring`（script 日不 merge gap）
- `setScriptBlocks` / `skipScriptPlan` / `ensureRecallSnapshot` 分工明确
- Hub：`scriptSheetOpen`（规划 sheet）≠ `scriptLocked`（`mode==='script'` 且有 blocks）

### 2. Launch 被拉伸

- 须 **1125×2436** cover crop，禁非等比缩放
- 脚本裁切版观感差 → 改用 **AI 全幅闪屏** 再 crop；`Contents.json` 指向 `launch_placeholder.jpg`

### 3. CDN vs Native 壁纸

- 氛围壁纸经 Bridge 读 Native `mhq_raster_vault_vf/`（见 [[Dawnii/h5-shell-pipeline-Dawnii-Native氛围壁纸与CDN-20260715]]）
- WKWebView 对 CSS `dawnii-asset://` 背景支持差 → 用 fetch/readFile + CSS 变量或 `<img>`，勿裸写 scheme URL
- `npm run build:deploy` 只更新 CDN；模拟器仍读远程 URL，**须上传** `h5_site/dawnii/` 或改回 bundled 调试

### 4. 响应式分数不刷新

- `loadDays()` 非响应式 → computed 内 `void today.value` 建立依赖（同 [[Dawnii/h5-shell-pipeline-Dawnii-H5打磨与立方体Replay-20260715]]）

## 关键路径

| 区域 | 文件 |
|------|------|
| Script/Recall 数据 | `h5/src/store/data.ts` |
| Hub 时间线 / Script lane | `h5/src/views/HubView.vue` |
| Recall 多步 UI | `h5/src/components/RecallSheet.vue` |
| Seed / 证据图 | `h5/src/store/defaultSeed.ts` · `EvidenceThumb.vue` · `render_seed_assets.py` |
| Launch | `ios/.../launch_placeholder.imageset/launch_placeholder.jpg` |
| Native CDN | `sexi_shell_config_py.swift` · `tp_web_content_resolver_pi.swift` |
| 部署 | `h5/scripts/copy-to-h5-site.mjs` |

## Git（Dawnii-Swift · 已提交 7+）

| 提交 | 说明 |
|------|------|
| `ecfd378` | Replay/Export/Store 与 QA 入口清理 |
| `13797fb` | 全局 UI、法律弹层、页面样式 |
| `288ab78` | IAP/视觉锁、离线占位清理 |
| `f9224ae` | 功能文档与产包/视觉/资源计划 |
| `0698797`–`23fc1ee` | Native 壁纸、Bridge 加载、CDN、Launch JPEG、法律时间戳 |

**会话末仍有未提交改动**（Hub Script/Recall、Launch AI v2、RecallSheet 等）— 发版前需再 commit + 上传 CDN + 重装含新 Launch 的 Native 包。

## 验收清单

- [ ] Lock：时间线变为 5 条 pending script block；caption 含「Script locked」
- [ ] Skip：恢复 Lock 前 Recall 时间线（含 backfill 项），无合成 gap 残留
- [ ] Recall 多步：gap 时长 → 标签 → 可选图 → 流星落立方体（选图/skip 均 `withMeteor: true`）
- [ ] 无 Try Script / Settings Demo / Plaza QA 入口
- [ ] Launch 真机不拉伸；1125×2436
- [ ] CDN `https://test.darin.beauty/dawnii/` 可 200；Native 包内壁纸 Bridge 可读

## 结论

Dawnii Hub **Script ↔ Recall** 双模式可区分、可回滚；Today 时间线与 Recall 交互闭环完成；Launch 与 Native 壁纸符合加工规范。生产链路：**H5 上传 CDN + Native 重装** 双轨验收。

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Dawnii]]
