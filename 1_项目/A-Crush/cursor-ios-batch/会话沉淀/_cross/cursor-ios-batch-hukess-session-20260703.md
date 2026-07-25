# cursor-ios-batch 对话沉淀（hukess-end · 2026-07-03）

> **更新**：2026-07-04 换批 + 批量命名见 [`cursor-ios-batch-hukess-session-20260704.md`](cursor-ios-batch-hukess-session-20260704.md)

## 本轮交付总览（最新 · Wardio Mirror 双源选图 · hukess-end）

| 主题 | 状态 | 说明 |
|------|------|------|
| Mirror 硬绑相机 | ✅ | Add Mirror Photo → bottom sheet：Take Photo / Choose from Library |
| 权限分流 | ✅ | camera → 拍摄页；gallery → `Permission.photos`（含 limited） |
| SnackBar | ✅ | 选图成功 → `Mirror photo saved` |
| IAP / loading 审计 | ✅ | 购买逻辑、Flow Panel loader、查询 spinner 对齐 #07 |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-hukess-mirror-photo-dual-source-20260703.md` |

**触发链**：用户截图 Compose Look Mirror 需相册 → `/hukess-start` 审计购买/loading/权限 → 双源选图 → 测绿 → `/hukess-commit` → `/hukess-end`。

**改动文件**（`Wardio/`）：`wrdui_composeui_look_layer.dart` · `test/flows/main_tool_flow_test.dart`

**详录**：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-hukess-mirror-photo-dual-source-20260703.md`

---

## 历史 · Wardio 黑屏路由 + Season Filter + demo_mock · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| 黑屏根因 | ✅ | 透明 Scaffold + 裸 `MaterialPageRoute` → 透出 Navigator 黑底；overlay 用 opaque 路由 + 黑 scrim 变纯黑 |
| 路由修复 6 处 | ✅ | Capsule/Weekly Export、Voice Memo 改 `wrduiPageuiRoute` / `wrduiOverlayuiRoute` |
| Mirror 相机 | ✅ | 非纯黑：`wrduiPageuiRoute` + 透明 Scaffold + FlowPanel 取景 |
| Season Filter | ✅ | Quick Actions 空 `break` → 循环 `All→Spring→…→Winter→All` |
| demo_mock | ✅ | 补全 4 looks + 5 PNG · clear + import · UDID `78E6A252-…` |
| 购买/loading/权限 | ✅ | IAP 逻辑与 Store loading 已审；Podfile 四宏（前轮已修） |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass（Export 返回等 600ms） |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-demo-mock-20260703.md` · 本文件 |

**触发链**：录音/Export 黑屏 → 全库审计 7 处裸路由 → 修 6+Mirror → Season Filter 无响应 → demo_mock clear+import → `/hukess-commit` + `/hukess-end`。

**关键改动**（`Wardio/`）：
- `lib/.../wrdui_globalui_background.dart` — 新增 `wrduiOverlayuiRoute(opaque:false)`
- `wrdui_lookui_detail_layer.dart` · `wrdui_composeui_look_layer.dart` · `wrdui_weeklyui_pulse_layer.dart`
- `wrdui_voiceui_memo_overlay.dart` · `wrdui_mirrorui_capture_overlay.dart`
- `wrdui_blendui_desk_tab.dart` — Season Filter 循环
- `demo_mock/manifest.json` · `json/looks.json` · `media/`

**冷启动验收**：Simulator 图标启动 · 4 looks · 跳过 Welcome · free 2 / coins 25。

**详录**：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-demo-mock-20260703.md` · `2_领域/App-Store-审核风控/a面研发checklist/09-Flutter透明壳黑屏/SKILL.md`

---

## 历史 · Wardio 权限运行时 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| 权限根因 | ✅ | `ios/Podfile` 缺 `PERMISSION_*=1` → `request()` 恒 denied，Gallery 直接弹自定义「No photos permission」 |
| Podfile 宏 | ✅ | `CAMERA` / `MICROPHONE` / `PHOTOS` / `PHOTOS_ADD_ONLY` + `pod install` |
| 导出 fallback | ✅ | Capsule / Weekly export：`photosAddOnly` → fallback `photos` |
| Dart 审计 | ✅ | 选图 `isLimited` 已正确；相机/麦克风只判 `isGranted`；plist 四键齐全 |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-permission-runtime-20260703.md` |

**触发链**：`/hukess-start` 检查权限（Compose Look Gallery 截图）→ 对齐 A 面 checklist #02 → 修 Podfile + 导出 fallback → 测绿 → `/hukess-end`。

**改动文件**（`Wardio/`）：
- `ios/Podfile`
- `lib/.../wrdui_capsuleui_export_preview.dart`
- `lib/.../wrdui_weeklyui_export_preview.dart`

**项目路径**：`cursor-ios-batch/output/Wardio-Flutter/Wardio`

**验证提示**：模拟器需全量 rebuild（hot restart 不够）后 Gallery 才弹系统授权窗。

**详录**：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-permission-runtime-20260703.md` · 同型参考 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-permission-runtime-20260703.md`

---

## 历史 · Wardio Shell FAB 美化 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| FAB 视觉 | ✅ | `WrduiShelluiFab`：primary→secondary 渐变 · 半透 icon 槽 · hard shadow pill |
| FAB 显示时机 | ✅ | 仅 BlendDesk tab + drawer 关闭；`onDrawerChanged` 联动隐藏 |
| Shell 层级 | ✅ | 单一 Scaffold 挂 FAB，对齐视觉锁 §Shell FAB |
| 主流程测试 | ✅ | `Key('wrdui_shell_new_look_fab')` · 断言 `No looks for Summer` / `1 looks · Summer` |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-hukess-fab-polish-20260703.md` |

**触发链**：`/hukess-start`（assets 检测 + 欢迎页上下文）→ 用户续 **美化 FAB / 合适时机显示** → 实现 + 测绿 → `/hukess-end`。

**改动文件**（`Wardio/`）：
- `lib/.../wrdui_sharedui_widgets.dart`
- `lib/.../wrdui_byte_mesh/wrdui_bay/wrdui_drawerui_shell.dart`
- `test/flows/main_tool_flow_test.dart`

**详录**：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-hukess-fab-polish-20260703.md` · 关联 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Wardio/cursor-ios-batch-Wardio-hukess-welcome-polish-20260703.md`（同包欢迎页/assets 前置）

---

## 历史 · Skinoo Glowplan Season goal 圆环 · hukess-end

## 历史 · Skinoo 三详情页 + Season goal 弹窗 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| Journal Combo Detail | ✅ | Hero blob · tag pill · quote · 4:3 产品图 · Active products / Skin concerns 分区；Journal 路由隐藏 export 预览 |
| Export 预览卡重叠 | ✅ | `IkbsyComboExportIksCardby` blob + 底部 gradient scrim |
| Follow Pin Detail | ✅ | bookmark hero · AM/PM 双 section · 逐步 icon 行 · builder note lightbulb 气泡 |
| Season goal progress 弹窗 | ✅ | scale-in 全宽壳 · Donut · 三列 stat tile · 完成 banner · FilledButton Close |
| Donut Semantics | ✅ | 外层 `Semantics(label)` 供测试/无障碍 |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass |
| 第二大脑 | ✅ | 3 inbox 索引 + `Flutter-ui-layout-pitfalls.md` §Combo / Follow Pin / Goal breakdown |

**触发链**：`/hukess-start` Combo Detail「Hydrating Spring Stack」→ Follow Pin「Morning Glow Ritual」→ Season goal progress 弹窗 → `/hukess-end`。

**改动文件**（`Skinoo/lib/.../`）：
- `ikbsy_detail_iks_pages_me.dart`（Combo + Follow Pin）
- `ikbsy_export_iks_preview_me.dart`（Export 预览卡）
- `ikbsy_dialog_iks_gate_me.dart`（Goal breakdown sheet）
- `ikbsy_shared_iks_widgets_me.dart`（Donut Semantics）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

**详录**：
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-combo-detail-ui-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-follow-pin-detail-ui-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-goal-breakdown-sheet-20260703.md`

---

## 历史 · Skinoo demo_mock clear + import · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| demo_mock 脚手架补全 | ✅ | 6 json · manifest · 4 placeholders；`coin_balance` → `coin_balance_v1` |
| generate + audit | ✅ | 4 PNG · `audit_demo_mock.py .` OK |
| clear + import | ✅ | iPhone 16 Plus 1（`78E6A252-…`）· 9 prefs · 4 copy |
| 验收 | ✅ | plist `flutter.skinoo_*_v1` · Documents 4 PNG · folders 4 / combos 4 |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-demo-mock-20260703.md` |

**触发链**：`/hukess-start` 用户 `@Skinoo-Flutter/demo_mock` 要求 clear import → 发现仍为 Phase 8 模板 → 补全 bundle → clear + import → `/hukess-end`。

**改动文件**（`Skinoo/demo_mock/`）：
- `manifest.json`
- `json/folders.json` · `plans.json` · `combos.json` · `follow_pins.json` · `goals.json` · `checkins.json`
- `media/user_media/photos/mock_*.png`（generate）

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

**冷启动预期**：跳过 Welcome · Glowplan Spring 2 folder + 3/7 进度 · FollowShelf 7 条 · Dermal 25 coins / free 2。

---

## 历史 · Skinoo Welcome + Glowplan/FAB + Quick actions 提示 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| Welcome SafeArea + checkbox | ✅ | 顶距 · 协议行垂直居中 |
| Glowplan 首页 + Shell FAB | ✅ | blob 卡 · 季节 Wrap chip · Free 徽章 · 有机 FAB |
| Quick actions 禁用提示 | ✅ | `iksDisabledHintMe` → SnackBar |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass · `iksPrimaryVerticalScrollMe()` |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-welcome-glowplan-quickactions-20260703.md` · `Flutter-ui-layout-pitfalls.md` |

**触发链**：`/hukess-start` Welcome 顶距 → checkbox 对齐 → Glowplan/FAB 美化 → Quick actions 禁用提示 → `/hukess-end`。

**改动文件**：
- `Skinoo/lib/.../ikbsy_welcome_iks_layer_me.dart`
- `Skinoo/lib/.../ikbsy_glowplan_iks_home_kp.dart` · `ikbsy_tab_iks_shell_kp.dart` · `ikbsy_shared_iks_widgets_me.dart`
- `Skinoo/test/helpers/ikbsy_test_harness.dart` · `test/flows/main_tool_flow_test.dart`

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 历史 · Skinoo Create Folder + Check-in 弹窗 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| New ritual folder 弹窗 | ✅ | scale-in · blob 头 · `IkbsySeasonIksChipby` · 全宽壳 |
| Check in today 弹窗 | ✅ | AM/PM 分组卡片 · 步骤 icon · footer pinned |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass · Key 稳定 tap |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-modals-sheet-polish-20260703.md` · `Flutter-ui-layout-pitfalls.md` §Skinoo Create Folder / Check-in |

**触发链**：`/hukess-start` 美化 Create Folder 弹窗 → 用户续 Check-in 弹窗 → `/hukess-end`。

**改动文件**：
- `Skinoo/lib/.../ikbsy_modals_iks_sheets_kp.dart`
- `Skinoo/test/flows/main_tool_flow_test.dart`

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 历史 · Skinoo Routine Folder Detail UI · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| Header 统计卡 | ✅ | 季节 icon + pill + 双 stat tile；`padding top:6 right:6` 消 blob 右侧空蓝块 |
| Actions 列表化 | ✅ | `IkbsySectionIksHeaderby` + 四条 `IkbsyQuickIksActionRowby`（对齐 Glowplan） |
| 空态垂直呼吸 | ✅ | `ConstrainedBox(minHeight: screen×0.32)` 包 `IkbsyEmptyIksZenby` |
| 有 routine 展示 | ✅ | AM/PM `_iksRoutineBandMe` sun/moon band |
| 主流程测试 | ✅ | `main_tool_flow_test.dart` pass |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-hukess-folder-detail-ui-20260703.md` · `Flutter-ui-layout-pitfalls.md` §Routine Folder Detail |

**触发链**：`/hukess-start` 用户截图 folder 详情空 routine → 对齐视觉蓝图 §Routine Folder Detail → `/hukess-end`。

**改动文件**：
- `Skinoo/lib/.../ikbsy_folder_iks_detail_kp.dart`

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 历史 · Skinoo GemStore 内购页 UI · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| 视觉验收 | ✅ | 对齐 `视觉蓝图` §GemStore · 海洋色 blob 锁 |
| 余额卡 mirror Profile | ✅ | hard shadow + `coins · Free exports` |
| Regular / Promo 差异化 | ✅ | 紧凑网格 vs 渐变横卡 + OutlinedButton |
| 溢出修复 | ✅ | 促销 27px 底溢 · 标题 54px 右溢 · 网格底溢 |
| 多屏测试 | ✅ | `gem_store_test.dart` 320/375/390 **5/5 pass** |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-gemstore-ui-polish-20260703.md` · `Flutter-ui-layout-pitfalls.md` §Skinoo GemStore |

**触发链**：`/hukess-start` 视觉验收 → 对齐强化 → 高度/差异化迭代 → 溢出报错 → 修布局+测宽 → `/hukess-end`。

**改动文件**：
- `Skinoo/lib/.../ikbsy_gem_iks_store_kp.dart`
- `Skinoo/lib/.../ikbsy_shared_iks_widgets_me.dart`（`IkbsySectionIksHeaderby` 副标题 + 标题 Expanded）
- `Skinoo/test/flows/gem_store_test.dart`（新增）

---

## 历史 · 87-0701-0703 Tester + Push · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| Nailoo / Swaioo Tester | ✅ | 3/3 · 2/2 全绿；`tester-report.md` · `phase_tester: done` |
| 六包 assets + demo_mock | ✅ | 本地渲染 PNG · scaffold · `ROUTE_DEMO_PLAN.md` |
| Codeup push | ✅ | 六 Flutter 仓 + A-Crush `billkes/release/2.0.0` |
| task.csv | ✅ | Fanioo 标注待跑（output 6/7） |
| Fanioo | ⏳ | 无 output，待单独续跑 |
| 第二大脑 | ✅ | `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-87-0701-0703-tester-push-session-20260703.md` |

**触发链**：批次 Tester 收尾 → push/task 同步 → `/hukess-end`。

---

## 历史 · Bakioo 全链路 UI + Agent 配图 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| Tab 安全区 / 三 Tab 对比度 / FAB / 内购页 | ✅ | 共享组件 + FilterTag + dispose 铁律 |
| Tab 竖屏背景 + 资源对齐 | ✅ | 10 PNG lib 全引用；删 icon slot |
| Agent GenerateImage | ✅ | 10 张替换 Pillow 程序化；iOS xcassets 未动 |
| 验收 | ✅ | `main_tool_flow_test` pass · 均 ≥5120B |
| 第二大脑 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-Bakioo-hukess-session-20260703.md` |

**触发链**：Bakioo Tab/UI 迭代 → assets 审计 → 用户要求 Agent 直出图 → `/hukess-end`。

**项目路径**：`cursor-ios-batch/output/Bakioo-Flutter/Bakioo`

---

## 历史 · Skinoo assets Agent 补图 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| assets 未使用/缺失检查 | ✅ | 12 磁盘 / 6 lib / 6 UNUSED slot / 0 MISSING |
| Agent GenerateImage | ✅ | 6 张 live 替换 Phase10 三横条占位 |
| manifest 对齐 | ✅ | `image_prompts.json` 6 live · `assetSlots: []` |
| 验收 | ✅ | `audit_assets.py` + `audit_placeholders.py` exit 0 |
| 第二大脑沉淀 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-assets-align-20260703.md` · `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Skinoo/cursor-ios-batch-Skinoo-assets-agent-gen-20260703.md` · `Flutter-asset-alignment-pitfalls.md` §Skinoo |

**触发链**：`/hukess-start` 查 Skinoo assets → 用户要求 agent 直接生成 → GenerateImage ×6 + 删 slot → `/hukess-end`。

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

---

## 历史 · Compose MEDIA 选槽 + 相机预览 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| MEDIA Gallery/Camera 目标不明确 | ✅ | 新增 `_RtfamMediaTargetSheet`，先选 Idol / Closet 再选图或拍照 |
| 相机拍摄后不显示 | ✅ | 去掉 `startsWith(documentsDir)` 早退；始终落盘 `user_media/photos/` |
| Compose 预览不刷新 | ✅ | `FutureBuilder` 加 `ValueKey(photoPath)` |
| 第二大脑沉淀 | ✅ | 更新 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-compose-photo-interaction-20260703.md` |

**触发链**：用户截图 COMPOSE LOOK · MEDIA 栏 Gallery/Camera 不知进哪槽 + 相机图不显示 → Ask 分析 → Agent 实现 → `/hukess-end`。

**改动文件**：
- `Fanioo/lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_compose_layer.dart`
- `Fanioo/lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_camera_capture.dart`

**验收**：`dart analyze` 两文件无 issue；MEDIA 按钮 → 选槽 → 拍照/相册 → 对应槽显示。

---

## 历史 · Tab 底栏小屏侧按钮 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| Tab 底栏侧 hex 小屏被挡 | ✅ | `Stack` 叠放改 `Row` 分槽 + bar 宽自适应 `clamp(200,280)` |
| 第二大脑沉淀 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-tab-nav-small-screen-20260703.md` · `Flutter-ui-layout-pitfalls.md` 新增条目 |

**触发链**：用户反馈 Tab1 左 / Tab2 右 hex 按钮小屏被 segment bar 挡住 → 改 `rtfam_tab_shell.dart` → `/hukess-end`。

**改动文件**：`Fanioo/lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_tab_shell.dart`

---

## 历史 · 欢迎页对比度 · hukess-end

| 主题 | 状态 | 说明 |
|------|------|------|
| Welcome 欢迎页对比度微调 | ✅ | 暗 scrim 背景上 pin 浅色字 + gradient overlay + Agree/Checkbox 显式配色 |
| 第二大脑沉淀 | ✅ | `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-welcome-contrast-20260703.md` |

**触发链**：用户截图反馈对比度不足 → 微调 `rtfam_global_shell` + `rtfam_welcome_layer` → `/hukess-end`。

---

## 历史 · hukess-commit/end（本地变更拆分提交）

## 本轮交付总览（hukess-commit/end）

| 主题 | 状态 | 说明 |
|------|------|------|
| `/hukess-commit` 本地变更拆分 | ✅ | 43+ 文件未提交变更 → **8 次中文 commit** |
| 构建产物排除 | ✅ | 根目录 `build/` 未纳入提交 |
| 第二大脑沉淀 | ✅ | 本文件 |

**触发链**：用户执行 `/hukess-commit` → 按逻辑分组提交 → `/hukess-end` 写入 brain。

### 8 次提交清单（master · 领先 origin 8 commits）

| SHA | 类型 | 说明 |
|-----|------|------|
| `b6def06` | chore(资源) | bundle PNG 更新/清理 + 本包维度/视觉/布局锁 + 资源说明 + `.build-state.json` |
| `3057003` | chore(工具) | `scripts/render_rtfam_assets.py` |
| `9f100a6` | feat(演示) | `demo_mock/`（looks.json · mock 图 · import/audit/generate 脚本） |
| `4feaf8e` | chore(ios) | Podfile 权限宏 + `project.pbxproj` |
| `dd71354` | feat(主题) | `rtfam_skin/*` 共享组件与主题 |
| `5b41c77` | feat(数据) | `look_record` · IAP catalog/presenter · `rtfam_abuse_report_handler.dart` |
| `f7e574d` | feat(界面) | `rtfam_open_port/*` 主流程 UI + `rtfam_abuse_report_layer.dart` + `pubspec.yaml` |
| `1bc39bd` | test | 流程测试 · harness · Google Fonts 夹具 · `tester-report.md` |

### 拆分原则（可复用）

1. **资源与元数据** 先于代码（PNG · image_prompts · 本包锁 JSON）
2. **工具脚本** 与 **demo_mock** 独立 commit（便于 audit #05 演示 mock 追溯）
3. **iOS 权限** 单独 commit（Podfile `PERMISSION_*` 宏）
4. **分层**：skin → drift/dock（数据+presenter）→ open_port（UI）→ test
5. **排除**：`build/` · `.DS_Store` · `__pycache__`

### pubspec 变更归属

- 移除 `url_launcher`、新增 `camera_platform_interface` dev 依赖、注册 `test/fixtures/google_fonts/` → 归入 **feat(界面)** commit（与 UI/相机链路同批）

---

## 关联 brain

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-demo-mock-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-assets-render-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-permission-runtime-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-report-concern-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-tester-flow-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-welcome-contrast-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-compose-photo-interaction-20260703.md`
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-tab-nav-small-screen-20260703.md`

---

## 历史批次（同日早些时候 · 保留）

<details>
<summary>Compose 照片+Snack · Look Detail · Prep Card · Pipeline V2</summary>

### Compose 照片 + SnackBar 修复

- Closet Photo 交互 · 照片来源 Sheet · SnackBar Overlay 修复
- 主文档：`1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-compose-photo-interaction-20260703.md`

### 其他

- Look Detail 自适应图 · Prep Card 底色 · Pipeline V2
- 见 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-look-detail-adaptive-photo-20260703.md` · `cursor-ios-batch-Fanioo-prep-card-bg-20260703.md` · `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-pipeline-v2-20260703.md`

</details>

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-_cross]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
