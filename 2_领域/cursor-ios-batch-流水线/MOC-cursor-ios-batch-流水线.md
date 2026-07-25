# cursor-ios-batch 流水线 MOC

> 跨批次、跨项目的流水线规范与演进记录。

## 核心规范

- [[cursor-ios-batch-pipeline-v3-4agent]]
- [[component-kit-流水线规范]] — 全局 component_kit + 双层蓝图（20260708）
- [[selection-plan-gate-规范-20260708]] — Selection 三向对账 + 必选组件 Gate
- [[component-kit-组件选型审计-20260708]] — 56 入库 / 27 不入库 / 6 合并
- [[包级规则升级规范-20260708]] — 6/7 条 .cursor/rules + iron-5/6/7（20260708）
- [[cursor-ios-batch-pipeline-v2-20260703]]
- [[cursor-ios-batch-prompt-global-brain-20260703]]
- [[cursor-ios-batch-视觉蓝图深度模板-v2]]
- [[WanFaGuiYi-合包流水线与checklist分工]]

## 批次准备

- [[cursor-ios-batch-准备阶段飞书约束-20260702]]
- [[cursor-ios-batch-批次准备pick-theme-20260702]]
- [[cursor-ios-batch-task.csv平铺重构-20260702]]
- [[cursor-ios-batch-task-add-20260702]]
- [[cursor-ios-batch-pm-prefix-authority-20260708]] — PM Plan 须以维度锁为唯一前缀权威（Naiioo 案例）
- [[副标题A面词批内去重-pitfalls-20260708]] — A 面词 Calm/Warm 扎堆 · select_diverse · audit 拦截
- [[商品Code撞车与rename-row误换整行-pitfalls-20260708]] — 产 A Code 撞车 · 仅改列勿 rename-row
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-副标题A面词批内去重-20260708]] — 根治会话（2026-07-08）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-Stoioo商品Code撞车与换名误操作-20260708]] — Stoioo Stage00 案例（2026-07-08）

## Phase 演进

- [[cursor-ios-batch-phase6-legal-soft-warn-20260702]]
- [[cursor-ios-batch-phase7-agent-optimize-20260702]]
- [[cursor-ios-batch-phase7-flow-only-manual-qa-20260702]]
- [[cursor-ios-batch-legal-stub-phase6-20260702]]

## Deck / 主题抽卡

- [[cursor-ios-batch-deck-combo-ledger-20260702]]
- [[cursor-ios-batch-deck全维扩池-20260702]]
- [[cursor-ios-batch-designer-deck-colorTemperature扩充-20260702]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/索引-V3-skill单Agent]] — V3 skill 运行时 + 单次 build.agent（20260709）
- [[2_领域/cursor-ios-batch-流水线/V3-build-agent-stream-json-pitfalls-20260709]] — stream-json 双日志 · phase_timeout · ToolCall 直显
- [[2_领域/cursor-ios-batch-流水线/plan-gate-selection-sync-pitfalls-20260709]] — plan.gate SEL 三源不一致 · SDK 误判 · selection_sync
- [[2_领域/cursor-ios-batch-流水线/cursor-login-check-defer-pitfalls-20260709]] — 非 Agent 步骤误触发 Cursor 登录检查 · 延后到 run_agent
- [[2_领域/cursor-ios-batch-流水线/V3-skill准备阶段-pitfalls-20260709]] — TeeStream encoding · pages 路径 · 1-4 步验证
- [[2_领域/cursor-ios-batch-流水线/V3-skill运行时集成-pitfalls-20260709]] — 单 Agent 调用 / 10+20 / 勿维护 uupm 快照
- [[2_领域/cursor-ios-batch-流水线/V3-移除audit与prep相似度-pitfalls-20260709]] — 无 audit 阶段 / prep 相似度 / steps 迁移
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-uupm-abc-integration-20260707]] — uupm MIT 拆借 ABC（**已 supersede**）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-h5-shell-post-pawioo-fixes-20260707]] — h5_shell 试点后 Auditor/Gate/H5 prompt 修复
- [[h5-shell-试点后流水线修复-20260707]] — 规范摘要（canonical）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-shell-rerun-prep-20260707]] — Pawioo 首跑复盘与重跑准备

## H5 Shell

- [[h5-shell-启动图首次冷启动缩放-pitfalls-20260721]] — **首次冷启动 Launch 缩小弹回**（Palioy/Somaoo）→ `H5壳启动闪屏规范` · 编组 A
- [[h5-shell-iap-grant-then-finish-pitfalls-20260720]] — **h5_shell 内购丢币防护**：grant-then-finish 握手 + txnId 幂等 + 启动监听 + pending 非失败 + bridge 禁前端超时（Reviio-Swift 审计 → 回写 `H5壳IAP协议.md §5`）
- [[h5-shell-协议外链系统浏览器-pitfalls-20260720]] — Legal **双模式**：弹层 vs 外开 Google Docs · Bridge `openExternalUrl`（Letioo/Meowio/Yeario/Palioy/Somaoo）
- [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]] — 产包后加工 12 编组 + **Palioy/Somaoo 共性复核**
- [[cursor-ios-batch-h5-kit-deck-十一维-20260707]] — Kit 8 + H5 arch 3 抽卡规范摘要
- [[h5-swift-bridge七维单卡池-pitfalls-20260717]] — Swift Bridge 每维仅 1 卡 · 批内七维同值属预期 · 差异落 Kit/架构/topology（Peopio/Yeario TEST-0717）
- [[h5-native-shell-obfuscation-prefix-shell-pitfalls-20260717]] — lock `{prefix}_shell` 与 obfuscation 只认 `Bridge/` · build.agent native 预检缺目录（Peopio/Letioo/Meowio）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0717-选题与Bridge单卡台账-20260717]] — TEST-0717 选题漏斗 · 双包台账
- [[h5-eruda-临时调试面板-20260707]] — eruda 临时真机调试（禁随提审发布）
- [[h5-shell-retry-slot-与-render-拆分-pitfalls-20260707]] — retry slot 空跑 · render monolith 退化
- [[h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]] — 新仓壳配图占位 · AppIcon 由 Agent 生成 · Launch/氛围壁纸 Native 单份 · xcodegen 清 pbxproj（Dawnii 20260715）· **image_compress 锁 AppIcon.png**（20260717）
- [[h5-visual-lock-typographyTokens-gate-pitfalls-20260717]] — 编组 L · typographyTokens 字面量须写入 global.css/index.html（Yeario/Peopio TEST-0717）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Yeario-Peopio-产包后加工DIEL-AHB-20260717]] — TEST-0717 双包产包后加工 D/I/E/L + A/H/B 完结
- [[h5-design-anti-saas与ambient-canvas-pitfalls-20260713]] — uupm 场景化 query · 视觉指纹批内去重 · Ambient Canvas brief + Plan Gate（Buildioo/Prompio TEST-0714）
- [[h5-preview-tabs游戏风pivot-pitfalls-20260716]] — preview.tabs 步骤 8 游戏风 pivot · 抄玩法预览 HTML · brief/token 同步（Letioo/Meowio）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0714-LetiooMeowio产包收尾与门禁-20260716]] — Letioo 15/15 · Meowio dev.h5.gate · build.agent native 钩子（20260716）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-设计去趋同与AmbientCanvas-20260713]] — 会话沉淀
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-技能仓库全量接入-20260713]] — V3 skill.enrich/pages/tokens · dev.h5.gate · H5 图标桥接（20260713）
- [[h5-icon-sprite与uupm-brief桥接-pitfalls-20260713]] — uupm icon-brief vs 内联 sprite kit · symbolId manifest
- [[h5-shell-pipeline-MASTER-adapt-token桥接-pitfalls-20260720]] — skill.adapt 二次选色 vs MASTER · card-bg/shadow 命名桥接（Monthio · 20260720）
- [[h5-skill-pages-canonical页面同质化-pitfalls-20260713]] — skill.pages 9 页本地语义模板 · 禁 uupm 通用 landing 同质化（20260713）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-skill-pages-H5页面差异化-20260713]] — 会话沉淀
- [[h5-fixed-topbar-page-shell-layout-pitfalls-20260713]] — fixed 顶栏遮挡内容 · LAYOUT:pipeline 契约 · safe-top 缺失 + min-height 撑高（20260713）
- [[h5-default-seed-bootstrap未挂载-pitfalls-20260713]] — defaultSeed 写了但未调 ensureBootstrapData · dev.h5.gate 硬拦截（Temioo 20260713）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/h5-shell-pipeline-Temioo-H5-UI打磨-20260713]] — Temioo UI 打磨（深色/Plaza/Tab/动效）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/h5-shell-pipeline-Temioo-H5间距与单页美化-20260713]] — Temioo 间距 · Export/Live · Hub 去滚动条（20260713）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-fixed顶栏遮挡内容-20260713]] — 会话沉淀
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-加工checklist编组H-I-20260713]] — 编组 H/I checklist 增补（20260713）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-vite-bundled-vault配图dev服务-20260713]] — vault 配图 dev 服务（20260713）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]] — Launch 只保留 Native imageset · 登记 `native:` URI · Gate 清 H5 副本（20260713）
- [[h5-monolith-hard-verify-pitfalls-20260708]] — monolith entry 合格但 modular 硬校验误杀（Stoioo）
- [[h5-shell-启动闪屏时序-pitfalls-20260707]] — LaunchScreen 交接 · shellReady · LaunchVeil 同构 · 跳过可见 splash · Welcome light hero
- [[h5-shell-remote-url-plaza-20260709]] — 远程 URL 首屏 · 广场页 · 壳内 raster · 占位 LaunchScreen · Swift IAPManager 311400
- [[h5-swift-bridge协议与广场页对齐-pitfalls-20260716]] — H5 handler 名/消息体与原生不一致 · Plaza 矩阵 · xcodegen 冲 Info.plist · **Canvas 导出须 data URL / isNativeShell 勿只检旧名**（Letioo/Meowio/Peopio）
- [[h5-shell-Vite冷启动offline-pitfalls-20260714]] — Vite LAN dev · ATS · shellReady fallback
- [[h5-shell-CDN真机Load-timeout-pitfalls-20260714]] — CDN prod monolith · 真机 12s 误报 · -999 · mainFrameDidFinish
- [[h5-wkwebview-perf-tab-modal-pitfalls-20260714]] — Tab keep-alive · 子页返回卡死 · ambient/backdrop · z-index · AudioPlayer（Rolioo 20260714）→ ⚠️ [[2_领域/App-Store-审核风控/h5-shell-事故报告-Rolioo-WKWebView性能-20260714]] · 编组 K [[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组K-WKWebView真机性能/SKILL]]
- [[h5-perf-aggressive-wkwebview-pitfalls-20260709]] — ambient/blur/backdrop · scrollBrush 泄漏 · perf 列表透明（Quiloo 首案）
- [[h5-dark-theme-pitfalls-20260710]] — `data-theme` + useTheme · 首屏防闪 · Settings Appearance（Mockoo + Prepoo）
- [[h5-vault-panels-pubspec-非递归-pitfalls-20260708]] — pubspec 不递归子目录 · panels JS/PNG 未进 bundle（Naiioo）
- [[h5-hash-router-tab-nav-pitfalls-20260707]] — Tab replaceState · Create Session 回列表 · parseRoute 禁写 hash · Tab 闪屏 Tabbar 外置
- [[h5-index-grid-hub-导航与assets热更-pitfalls-20260707]] — Index grid home 页内入口 · home 禁 tabBar · vault full rebuild
- [[h5-legal-md-sync-20260707]] — h5_shell 协议 MD → `{prefix}_legal_bundled.js` + audit-5b/5c
- [[h5-legal-modal-ui-kit-20260707]] — Legal Modal Interior kit · 禁 web 滚动条
- [[h5-overlay-router-stack-20260707]] — hash overlay 必须叠加 base 页 · audit-5d · 禁 opaque scrim
- [[h5-deflavor-interaction-pitfalls-20260707]] — 列表 span 纵向 flex · 禁 panel stopPropagation · blockFastDoubleTap（仅 touchend）· WK accessory · pickImage 须刷新 UI · IAP scroll-aware tap guard · 表单附件行 flex-wrap · 禁 eruda
- [[h5-wkwebview-双击放大镜-pitfalls-20260707]] — H5 + 禁 double-tap 手势 + `enableZoom(false)` · **禁** `isTextInteractionEnabled=false`（阻断输入）· Export SVG 分层栅格化（早期）
- [[h5-export-frame-canvas-pitfalls-20260707]] — Export frame localhost+CORS · Canvas 分层 · writeFile 分片 · 禁 canvas taint
- [[h5-webview-safe-area与内购滚动-pitfalls-20260707]] — safe area · h5_oc_shell inset §15 · 曲线 TabBar §16 · skeleton · AppBar · pickImage busy · IAP §12
- [[welcome-gate-canon-20260707]] — Welcome 合规骨架 + 差异化表达 · audit gate · 复盘 fix 勿照抄 layout
- [[cursor-ios-batch-h5-welcome-canon-monolith-grep-20260708]] — Welcome canon 在 monolith entry 中的 grep 校验
- [[cursor-ios-batch-h5-compare-dual-column-20260707]] — 双列对比页 H5 实现
- [[cursor-ios-batch-h5-swipe-compare-offline-audit-20260707]] — 滑动对比离线审计
- [[cursor-ios-batch-h5-voice-60s-limit-push-20260707]] — 60 秒语音限制与 push
- [[cursor-ios-batch-h5-oc-shell-welcome-canon-20260709]] — h5_oc_shell Welcome hard audit + monolith 软警告
- [[cursor-ios-batch-h5-svg-export-frame-datauri-20260707]] — SVG export frame dataURI 模式（已演进为 localhost+CORS）
- [[cursor-ios-batch-h5-modular-svg-audit-render-shim-20260708]] — modular SVG 审计与 render shim
- [[cursor-ios-batch-h5-style-pins-dual-store-20260708]] — 双 store style pins
- [[cursor-ios-batch-h5-shell-shelf-version-20260707]] — H5 shell shelf 版本管理
- [[cursor-ios-batch-h5-shell-doc-pack-20260707]] — H5 shell 文档包
- [[cursor-ios-batch-shell-background-host-na-20260707]] — H5 shell background host N/A 判定
- [[cursor-ios-batch-resumeapp-pager-tab-shell-20260709]] — Resume app pager tab shell
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-home与启动闪屏-20260707]] — Pawioo Home + 启动闪屏根治
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-tab-nav-history-20260707]] — Pawioo Tab 历史栈 replace + Gate
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-IndexGrid-Home-hub导航与视觉-20260707]] — Pawioo hub 无 tabBar + 入口卡片视觉
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-h5-kit-deck-scheme-b-20260707]] — Kit 十一维全链路落地会话
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-h5-shell-成品复盘-pr-ab-20260707]] — Pawioo 成品复盘 + PR-A/B
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-journal-detail与H5-UI修复-20260707]] — Journal/Household UI · 详情 Phase undefined · Legal 关闭
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export导出相册与frame背景-20260707]] — Export 相册保存 + frame WYSIWYG（CORS / Canvas / 分片写文件）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-Export预览与去风味双击-20260707]] — Export 预览/导出 + WKWebView 双击放大镜原生修复
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-双击放大镜native补齐-20260707]] — `isTextInteractionEnabled` 补齐（已验证）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页自动回顶修复-20260707]] — Coin Store catalog/购买回调 refreshView 勿 dispatch
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页点击加载与差异化重构-20260707]] — IAP 点击 touchend 兜底 · catalog loading DOM 动画 · Settle00 · hex/ticket 布局
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-内购页滑动误触修复-20260707]] — Coin Store scroll-aware tap guard · 禁无条件 touchend 购买
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-NewEntry附件按钮小屏换行-20260707]] — 表单附件 Camera/Gallery/Record flex-wrap
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Pawioo/cursor-ios-batch-Pawioo-输入框与选图修复-20260707]] — 移除 isTextInteractionEnabled=false · pickImage DOM 预览刷新

## H5 Swift Shell 厂包夹板

- [[h5-shell-产品文档Mockoo格式-pitfalls-20260713]] — `{全称}.md` 四节模板（Mockoo 样例）· 禁 Hathoo 简版 · 禁抽卡六行 · 审核演示路线必填（20260713）
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-产品文档格式Mockoo版-20260713]] — 会话沉淀
- [[h5-swift-shell-厂包夹板模板-20260713]] — 锁定 `wkwebview_swift` 技术站；`Mockoo-Swift` + `Prepoo-Swift` 抽象；占位符替换场包流程
- [[h5-shell-动态命名规则v2-pitfalls-20260713]] — dynamic key 命名 v2 · 四缀位 · 变长缀 · 多 joinStyle（2026-07-13）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Rolioo/会话-Rolioo-WKWebView性能与风味-20260714]] — Rolioo 首案会话
- 实现规范：`h5-shell-pipeline/docs/H5壳Swift实现规范.md` — WKWebView、Bridge 两种实现、WKURLSchemeHandler、启动闪屏、IAP、去风味、命名约定

## 审计与日志

- [[cursor-ios-batch-a面审计语义等价-20260629]]
- [[cursor-ios-batch-run-zero-audit-20260702]]
- [[cursor-ios-batch-log-dual-layer-20260703]]
- [[cursor-ios-batch-详细日志可读性-20260708]] — PASS 折叠 · TOC · 耗时表（20260708）
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-详细日志]]
- [[cursor-ios-batch-programmer-analyze-fix-20260703]]
- [[cursor-ios-batch-permission-runtime-podfile-macros-20260707]] — Info.plist 权限与 Podfile macros 同步（20260711 从 03_inbox 归并）

## 历史会话

- [[cursor-ios-batch-87-0701-0703-tester-push-session-20260703]]
- [[cursor-ios-batch-87-0701-assets-local-render-20260703]]
- [[cursor-ios-batch-Phase9配图-20260629]]

## 关联

- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]] — 项目地图、断点续跑、内购档位


## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]