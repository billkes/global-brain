# cursor-ios-batch 流水线 MOC

> 跨批次、跨项目的流水线规范与演进记录。

## 核心规范

- [[cursor-ios-batch-pipeline-v3-4agent]]
- [[cursor-ios-batch-pipeline-v2-20260703]]
- [[cursor-ios-batch-prompt-global-brain-20260703]]
- [[cursor-ios-batch-视觉蓝图深度模板-v2]]
- [[WanFaGuiYi-合包流水线与checklist分工]]

## 批次准备

- [[cursor-ios-batch-准备阶段飞书约束-20260702]]
- [[cursor-ios-batch-批次准备pick-theme-20260702]]
- [[cursor-ios-batch-task.csv平铺重构-20260702]]
- [[cursor-ios-batch-task-add-20260702]]

## Phase 演进

- [[cursor-ios-batch-phase6-legal-soft-warn-20260702]]
- [[cursor-ios-batch-phase7-agent-optimize-20260702]]
- [[cursor-ios-batch-phase7-flow-only-manual-qa-20260702]]
- [[cursor-ios-batch-legal-stub-phase6-20260702]]

## Deck / 主题抽卡

- [[cursor-ios-batch-deck-combo-ledger-20260702]]
- [[cursor-ios-batch-deck全维扩池-20260702]]
- [[cursor-ios-batch-designer-deck-colorTemperature扩充-20260702]]
- [[_sessions/_cross/cursor-ios-batch-uupm-abc-integration-20260707]] — uupm MIT 拆借 ABC 三路（反模式 / 卡池 / Flutter §11）
- [[_sessions/_cross/cursor-ios-batch-h5-shell-post-pawioo-fixes-20260707]] — h5_shell 试点后 Auditor/Gate/H5 prompt 修复
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-h5-shell-rerun-prep-20260707]] — Pawioo 首跑复盘与重跑准备

## H5 Shell

- [[cursor-ios-batch-h5-kit-deck-十一维-20260707]] — Kit 8 + H5 arch 3 抽卡规范摘要
- [[h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]] — retry slot 空跑 · render monolith 退化
- [[h5-shell-启动闪屏时序-pitfalls-20260707]] — LaunchScreen 交接 · shellReady · LaunchVeil
- [[h5-hash-router-tab-nav-pitfalls-20260707]] — hash-router Tab 切换 replaceState · 禁 Tab 根 back
- [[h5-index-grid-hub-导航与assets热更-pitfalls-20260707]] — Index grid home 页内入口 · home 禁 tabBar · vault full rebuild
- [[h5-legal-md-sync-20260707]] — h5_shell 协议 MD → `{prefix}_legal_bundled.js` + audit-5b/5c
- [[h5-legal-modal-ui-kit-20260707]] — Legal Modal Interior kit · 禁 web 滚动条
- [[h5-overlay-router-stack-20260707]] — hash overlay 必须叠加 base 页 · audit-5d · 禁 opaque scrim
- [[h5-deflavor-interaction-pitfalls-20260707]] — 列表 span 纵向 flex · 禁 panel stopPropagation · blockFastDoubleTap（仅 touchend）· WK accessory · pickImage 须刷新 UI · IAP scroll-aware tap guard · 表单附件行 flex-wrap · 禁 eruda
- [[h5-wkwebview-双击放大镜-pitfalls-20260707]] — H5 + 禁 double-tap 手势 + `enableZoom(false)` · **禁** `isTextInteractionEnabled=false`（阻断输入）· Export SVG 分层栅格化（早期）
- [[h5-export-frame-canvas-pitfalls-20260707]] — Export frame localhost+CORS · Canvas 分层 · writeFile 分片 · 禁 canvas taint
- [[h5-webview-safe-area与内购滚动-pitfalls-20260707]] — safe area 注入 · 内购滚动 · 异步刷新勿 full dispatch
- [[welcome-gate-canon-20260707]] — Welcome 合规骨架 + 差异化表达 · audit gate
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-h5-home与启动闪屏-20260707]] — Pawioo Home + 启动闪屏根治
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-h5-tab-nav-history-20260707]] — Pawioo Tab 历史栈 replace + Gate
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-IndexGrid-Home-hub导航与视觉-20260707]] — Pawioo hub 无 tabBar + 入口卡片视觉
- [[_sessions/_cross/cursor-ios-batch-h5-kit-deck-scheme-b-20260707]] — Kit 十一维全链路落地会话
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-h5-shell-成品复盘-pr-ab-20260707]] — Pawioo 成品复盘 + PR-A/B
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-journal-detail与H5-UI修复-20260707]] — Journal/Household UI · 详情 Phase undefined · Legal 关闭
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-Export导出相册与frame背景-20260707]] — Export 相册保存 + frame WYSIWYG（CORS / Canvas / 分片写文件）
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-Export预览与去风味双击-20260707]] — Export 预览/导出 + WKWebView 双击放大镜原生修复
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-双击放大镜native补齐-20260707]] — `isTextInteractionEnabled` 补齐（已验证）
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-内购页自动回顶修复-20260707]] — Coin Store catalog/购买回调 refreshView 勿 dispatch
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-内购页点击加载与差异化重构-20260707]] — IAP 点击 touchend 兜底 · catalog loading DOM 动画 · Settle00 · hex/ticket 布局
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-内购页滑动误触修复-20260707]] — Coin Store scroll-aware tap guard · 禁无条件 touchend 购买
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-NewEntry附件按钮小屏换行-20260707]] — 表单附件 Camera/Gallery/Record flex-wrap
- [[4_归档/会话沉淀-已完成/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]] — 移除 isTextInteractionEnabled=false · pickImage DOM 预览刷新

## 审计与日志

- [[cursor-ios-batch-a面审计语义等价-20260629]]
- [[cursor-ios-batch-run-zero-audit-20260702]]
- [[cursor-ios-batch-log-dual-layer-20260703]]
- [[cursor-ios-batch-programmer-analyze-fix-20260703]]

## 历史会话

- [[cursor-ios-batch-87-0701-0703-tester-push-session-20260703]]
- [[cursor-ios-batch-87-0701-assets-local-render-20260703]]
- [[cursor-ios-batch-Phase9配图-20260629]]

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]] — 项目地图、断点续跑、内购档位
