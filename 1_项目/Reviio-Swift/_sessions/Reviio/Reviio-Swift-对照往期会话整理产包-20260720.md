# Reviio-Swift — 对照往期产包会话系统化整理本包（20260720）

> 工作区：`Reviio-Swift/Reviio/`（h5_swift_shell，前缀 `wykna`，设计系统 `c-wykna-*`）
> 方法：读完另一产包 **Yeario** 的全套流水线对话（30 场转录），提炼「本类包最易出问题 TOP」，逐项对照核查 Reviio 并修复。

## 方法论（可复用）

产包收尾时，把**同类已产包的 agent-transcripts**（`.cursor/projects/<pkg>/agent-transcripts/*.jsonl`）分批派 explore 子代理消化，产出「问题/坑 + 修复 + 检查点」，再拿检查点扫新包。比空想验收清单更贴合真实踩坑。Yeario 转录位于其工作区 `agent-transcripts/`，worker.log 只是 merkle 噪声，价值在转录。

## 逐项处理结果

| 项 | 结论 | 动作 |
|----|------|------|
| 去 `backdrop-filter: blur`（WKWebView 卡顿） | 有 4 处 | `WelcomeView.vue`/`kit.css` 清零；遮罩 0.55→0.62 补层次；装饰 `filter: blur` 保留 |
| safe-area 注入（`.ignoresSafeArea` → bottom 塌 0 覆盖 env） | 有隐患 | `bb_web_view_controller_ev.swift` 加 `resolvedSafeAreaInsets()`=逐边 `max(view,window)`；CSS LAYOUT 块禁改故只动 Swift |
| 去风味原生控件 | `MeView` 用 `<input type="time">` | 替为 kit 底部 sheet（时/5 分钟两列）；新增 store `setReminderTime`/`setWeekStart`（补持久化） |
| 登记信息漂移 | launch 图 + h5_site 清单过时 | `本包登记信息.json`：launch 改双主题 imageset；`h5VaultFiles` 4→1（`deploy.mjs` 证实单文件） |
| 文档残留 | 资源说明标 Flutter、README 占位、路由注释错 | 三处更正为实际（Swift / 真实结构 / hash router） |
| 死付费点 | **无** | 3 entitlement 入口+gate+扣币+币不足引导 Store 全闭环；默认钱包 0 币无预解锁 |
| 导出预览≠实导 | **无** | `exportCard.ts` canvas 与 `ReportView` 同 `review` 源、同配色、逐字段一致 |
| 资源入包 | **无** | AppIcon(1024²/无 alpha)、launch(1125×2436 双主题)、Retry 插画均入 xcassets 且被 `UIImage(named:)` 用；`fp_seed_bundle_yn` 已在 `project.yml` resources |
| seed 软链 | **不适用** | 本包氛围图走 `reviio-asset://` 原生 scheme，非 Yeario 的 `public/assets` 软链 |

## 关键辨析（避免误改）

- **`filter: blur` vs `backdrop-filter: blur`**：只有后者是 WKWebView 逐帧重糊元凶；装饰辉光的 `filter: blur` 要留。
- **氛围图两种方案**：Yeario=`public/assets/img` symlink；Reviio=`reviio-asset` scheme + bundle。别照搬软链。
- **CSS `LAYOUT:pipeline` 块禁手改**：safe-area 兜底只能落 Swift 侧 `max(view,window)`（与 bridge handler getDeviceInfo 已有写法一致）。
- **登记 `h5VaultFiles`**：以 `deploy.mjs` 实际产物为准；本包 viteSingleFile → 单文件 `wykna_entry.htm`。

## 验收

- `npm run build` 通过（1613 模块，含 SFC 编译）；改动文件 `ReadLints` 无报错。
- 提醒：H5 改动上线前 `npm run build:deploy` 刷 `h5_site`；Swift 改动需 ⌘R 重编。

## 关键路径索引

| 功能 | 路径 |
|------|------|
| 去 blur | `h5/src/views/WelcomeView.vue`、`h5/src/styles/kit.css` |
| safe-area 修复 | `ios/Reviio/wykna_vault_hub/wykna_mesh_wave_anchor/bb_web_view_controller_ev.swift` |
| 时间选择器 | `h5/src/views/MeView.vue` + store `setReminderTime` |
| 登记 | `本包登记信息.json` |
| 付费闭环 | `h5/src/store/index.ts`（`unlockEntitlement`）、`components/StoreBarrier.vue`、`store/catalog.ts` |

## 导航

- 上级：[[1_项目/Reviio-Swift/_sessions/索引-Reviio]]
- 领域坑对照：
  - [[2_领域/cursor-ios-batch-流水线/h5-webview-safe-area与内购滚动-pitfalls-20260707]]
  - [[2_领域/cursor-ios-batch-流水线/h5-wkwebview-perf-tab-modal-pitfalls-20260714]]
  - [[2_领域/cursor-ios-batch-流水线/h5-deflavor-interaction-pitfalls-20260707]]
  - [[2_领域/cursor-ios-batch-流水线/h5-shell-协议外链系统浏览器-pitfalls-20260720]]
