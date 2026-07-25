# cursor-ios-batch 项目地图

> 项目根：`/Users/ios-dev/Desktop/projects/A-Crush/cursor-ios-batch`  
> 归属：A-Crush 白名单；**源码与脚本留在项目本地**，本文件为全局第二大脑索引与流程摘要。

---

## 1. 是什么

Python + Cursor Agent 驱动的 **Flutter 马甲包批量生产**流水线：按根目录 **`task.csv`** 台账逐包跑 **Phase 1–10**，产出平铺在 `output/{App}-Flutter/{App}/`。

唯一 CLI 入口：

```bash
cd cursor-ios-batch
python3 -m batch task sync-feishu  # 飞书在线：产A + 主题库 → task.csv
python3 -m batch task fill      # 跑批前：四维 + PM + Designer
python3 -m batch task audit      # 严格自审（含飞书对齐）
python3 -m batch task ready      # 验签
./run.sh                         # 或 ./run.sh --name Fanioo / --row 2
```

交互菜单：`./run.sh`（含断点续跑，见 `cursor-ios-batch断点续跑.md`）。  
**2026-07 重构详情**：`2_领域/cursor-ios-batch-流水线/cursor-ios-batch-task.csv平铺重构-20260702.md`。

---

## 2. 目录拆分（Agent 先建立心智模型）

| 路径 | 职责 |
|------|------|
| **`task.csv`** | **唯一批次台账**（27 列；`# batchId:` 注释标识批次） |
| `scripts/batch/` | Python 流水线（orchestrator、pipeline、task_cli、git_ops 等）；入口 `PYTHONPATH=scripts python3 -m batch` |
| `scripts/a_side/`、`demo_mock/` 等 | A 面 audit、demo 导入等 |
| `output/{App}-Flutter/{App}/` | **平铺单包 workspace**（无 `{日期}-{序号}-{批次}/` 壳） |
| `output/{App}-Flutter/.git` | 单包 Git 仓库根（Phase 3 后 init） |
| `output/_reports/` | 批次报告与详细日志 |
| `data/static/` | 全局静态资源真源（IAP 目录、PrivacyInfo 模板、AppIcon、Dart 模板） |
| `data/registry/` | contentpack-registry、tool-registry、四维账本、**batch-runs.json** |
| `data/imports/` | **产 A 总库** CSV（名称 + 首个商品Code）；主题库本地导出已停 |
| `data/decks/` | 差异化卡组（pm-deck、designer-deck）；**PM 主维 30 / 空态 20，Designer 七维各 30**（2026-07-02 全维扩池，见 [[1_项目/A-Crush/cursor-ios-batch/合包索引/]] 沉淀） |
| `data/evolution/` | 进化知识库 |
| `docs/`、`prompts/flutter/` | 规范与 Phase Agent 提示词 |
| `docs/commands/` | Cursor 命令说明（队列、命名、商品 Code、**Git 手册**） |
| `config/config.yaml` | 运行时配置（sandbox、重试等） |

**单包 workspace 关键文件**：`.build-state.json`、`功能文档.md`、`iap-catalog.generated.md`、`iap-products.json`、`lib/**/`*iap*`.dart`、`本包登记信息.json`。

> 旧 `tasks/{批次}/`、`data/archive/` 已删除；历史以 registry + 在线表格为准。

---

## 3. 批次准备顺序（跑批前）

| 步骤 | 命令/动作 | 产出 |
|------|-----------|------|
| 1 | `feishu sync-theme list-available` | 挑可用主题（使用人为空，状态空或待使用） |
| 2 | `batch task pick-theme --theme-code B0xxxx`（或 `task add --count N`） | 10 候选名 + productFlow + 主题列（**不写仓库地址**）；**N≥2 时一次 Agent 批量命名**，缓存于 `output/_prep/{code}-names.json`（2026-07-04，见 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-hukess-session-20260704.md`） |
| 3 | 人审名称 → `rename-row`；手填 **协议风格 / 隐私文件 / 仓库地址** | 手填三列 |
| 4 | `python3 -m batch task fill` | 四维 + PM + Designer（fill 不校验手填三列是否已填） |
| 5 | `python3 -m batch task audit` | 飞书对齐 + 批内多样性 / 跨批冷却 |
| 6 | `python3 -m batch task ready` | 验签通过后 `./run.sh` |

**禁止**：产A 反查主题、Agent 读 `43-analysis/` 填主题/产A（见 `.cursor/rules/cib-批次准备.mdc`）。  
**sync-feishu**：已绑定行对齐产A 全称/Code + 主题 6 列，不替代 pick-theme 新增行。

详情：`2_领域/cursor-ios-batch-流水线/cursor-ios-batch-批次准备pick-theme-20260702.md` · `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-准备阶段飞书约束-20260702.md`。

产包阶段 **Phase 1 只读 task.csv 中的 PM 牌**，不再运行时 `assign_deck()`。

**Designer deck 牌池（v2）**：七维写入 `task.csv`（`colorTemperature`、`shapeLanguage`、`typographyPersonality`、`navigationPattern`、`heroVisualMotif`、`interactionFlavor`、`iconStyle`）。**2026-07-02 全维扩至 30** 以降低批内/跨批碰撞。详见 `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-deck全维扩池-20260702.md`（含牌面优化替换表）。

**PM deck 牌池（v2）**：六维写入 `task.csv`（`mainFeature`←primaryUserGoal 等）；主维 **30**、`emptyStateTone` **20**。同上 inbox 文档。

**13 维 deck-combo 账本（2026-07-02）**：PM 6 + Designer 7 合并抽卡，全局 tuple 唯一（`data/registry/deck-combo-ledger.json`）；批内单维可重复，单维 balance 为软提示。详见 `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-deck-combo-ledger-20260702.md`。

**产 A 总库**（名称 + 首个商品Code）：飞书 Bitable 在线；准备阶段 `batch task sync-feishu` 写入 task.csv。  
**主题库**：同上 sync-feishu；`43-analysis/` 仅 4.3 复盘，**不是** prep 数据源。

---

## 4. Phase 与产出（摘要）

| Phase | 内容 |
|-------|------|
| 1 | PM 功能蓝图、`本包登记信息.json`、登记 contentpack-registry |
| 2 | Designer 视觉蓝图、`本包视觉锁.json` |
| 3 | 脚手架 + 占位 PNG + `image_prompts.{md,json}`（tool_flutter） |
| 4 | 程序员实现（Agent） |
| 5 | AI 自审（Agent） |
| 6 | 工程体检：`flutter pub get` + `flutter analyze` + a面 audit |
| 7 | 测试员：`flutter test` + `tester-report.md`（结构化 gate） |
| 8 | **demo_mock 脚手架**（Script，tool_flutter 必需） |
| 9 | 录屏路线稿 `ROUTE_DEMO_PLAN.md` |
| 10 | **成品配图**（Agent 读 `image_prompts.md`，最后一步，慢） |

断点：`.build-state.json`（`phase1` … `phase10`）；**Phase 6 done 后 orchestrator 整包跳过**（已知：Phase 7+ 未完成也会被跳过，需 `--force`）。流水线 **✅** 需 **Phase 10 done**（tool 包且 Phase 4 过则 **Phase 8 亦需 done**）。旧 9 阶段断点文件续跑前建议 `--force` 重置（原 phase8/9 编号已变）。

---

## 5. Git 与远端（Phase 自动 commit，可选 push）

- **仓库根**：`output/{AppName}-Flutter/`（Phase 3 脚手架成功后 `git init`）。
- **Phase 3–10**：`batch/git_ops.py` 按固定 message 自动 commit（如 `chore(phase3): flutter scaffold` … `chore(phase10): production assets`）。
- **单包结束**：`task.csv`「仓库地址」非空则 `git push`（默认分支 `master`，可用 `GIT_DEFAULT_BRANCH` 覆盖）。
- 手册：`docs/commands/Git仓库操作命令.md`。
- **远端不存在**时 `git push` 报「未知的仓库路径」→ 需在 Codeup 先建空仓库或改路径后再推。
- **87-0630 四包**（Knitio / Passoo / Steepo / Pureio）：2026-06-30 已首次 push + 协议链接；**Steepo** A 面 UI + demo_mock（`810bcfb`）、**Passoo**（`a1c5b5a`）、**Knitio** UI/demo（`f0f6c18`）、**Pureio** A 面 UI + demo_mock（`32467ab`）已 push；**Knitio / Pureio** B 面 13 步 check 见 `1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-20260630-B面合包索引.md`、`1_项目/A-Crush/cursor-ios-batch/合包索引/Pureio-20260630-B面合包索引.md`；总索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md`。
- **87-0701 Treloo-Flutter**：2026-07-01 独立仓首次 push（12 commit，`master` → `linlin/Treloo-Flutter.git`，HEAD `5c25439`）；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Treloo-20260630-A面修复索引.md`。
- **87-0701 Petloo-Flutter**：2026-07-01 独立仓首次 push（16 commit + assets fix，`master` → `linlin/Petloo-Flutter.git`，**远端 HEAD `26cc7bd`**）；A 面：Phase7 33 tests、**assets 8 张真图对齐**、OneDrive 协议（本地未 push）、wkwebview 3.17 防闪退、Year Compare Dropdown；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-A面索引.md` · assets `2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls.md` §Petloo · WebView `2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls.md` · Dropdown `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` §DropdownButton value。**B 面** 13 步 check（Step 8 后）：#1/#5/#10 已修 `d3cbdf1`…`ecccbd8`；`sandrise.today` / `petloojyn.onelink.me`；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-B面合包索引.md`。
- **87-0701 Runioy-Flutter**：2026-07-01 独立仓首次 push（15 commit，`master` → `linlin/Runioy-Flutter.git`，Codeup HEAD `9ee7897`）；**2026-07-02 本地 +9 commit**（A 面 HEAD `fca8426`：黑屏/Report/UI 精修/demo_mock）；A 面索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260701-A面索引.md`。**B 面** 13 步 check（Step 0–10 后）：#1/#10/#13 已修 `2021e82`…`fc29627`；`sapphirerise.site` / `runioyvsw.onelink.me`；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-B面合包索引.md`。
- **87-0701 Braoio-Flutter**：2026-07-01 独立仓首次 push（13 commit，`master` → `linlin/Braoio-Flutter.git`，A 面 HEAD `b3bb27a`）；A 面索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-A面索引.md`。**B 面** 13 步 check（Step 0–10 后）：#1/#5/#10 已修 `65c8e0f`…`38ae4c0`；`rubyrise.today` / `braoioxhk.onelink.me`；索引 `1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-B面合包索引.md`。

A-Crush 主仓与各 Flutter 仓 **分开提交**；改 IAP/已产包时通常：A-Crush 提交 `data/static/` + `batch/`，各 Flutter 仓各推一次。

---

## 7. 批次产出物（报告 + 详细日志）

每次 `run_mixed_batch` 结束，在 `output/_reports/` 自动生成**同名时间戳**两份文件：

| 文件 | 内容 |
|------|------|
| `{YYYY-MM-DD_HH-MM}_batch-report.md` | 汇总表、**失败详情**（phase6/7 原因写入 `.build-state.json`）、各 App Phase 明细 |
| `{YYYY-MM-DD_HH-MM}详细日志.md` | 完整终端镜像；**每行带 `[YYYY-MM-DD HH:MM:SS]`**；批次/App 起止绝对时间 |

实现：`batch/batch_log.py`（tee + 行级时间戳）、`batch/report.py`、`batch/failure_notes.py`。

---

## 8. Phase 6 a面审计（语义等价，非字面 token）

脚本目录：`cursor-ios-batch/scripts/a_side/`（与 global-brain checklist scripts 双向同步）。

**Phase 6 自动**：`audit_legal_urls` · `audit_permission_runtime` · `audit_iap_loading` · `audit_dialog_textfield` · `audit_shell_background` · `audit_audio_playback`。

**产包后手动**：`audit_assets`（含 JSON seed）· `audit_placeholders` · `install_generated.py` — 见 `scripts/a_side/README.md`。

| 脚本 | 认什么（除字面量外） |
|------|-------------------|
| `audit_shell_background.py` | `*ShellBackground` / `*GlobalBackground` wrapper 内含 `ColoredBox(...surface)` |
| `audit_audio_playback.py` | `await file.length()`、`.length() <` |
| `audit_dialog_textfield.py` | 函数体语义等价 `*Pop*Dialog` / `*Defer*Controller*`（含一层 delegate unfocus） |

**勿**在 `.cursor/rules/` 重复放 AnimatedContainer / Dialog 规则 → 见 `docs/Flutter常见陷阱.md` + a面 checklist SKILL。回答风格用全局 `~/.cursor/rules/回答.mdc`。

87-0630 误杀案例：Passoo / Steepo / Pureio（Phase 5 过、Phase 6 regex 挂）。

---

## 9. Phase 7 测试关（结构化 gate，非 FAIL 子串）

**勿**用 `"FAIL" in report_text.upper()` 判 `test/tester-report.md` — 会误杀 `0 failed`、`cancel/fail`、嵌入的 test log 行名等。

实现：`batch/phase7_report_gate.py` → `phase7_test_gate_passes(flutter_ok, report_text)`；`pipeline._phase7_tester` 在 `flutter test` 通过后调用。

| 真失败信号 | 忽略 |
|-----------|------|
| 表格 Status 列 `\| FAIL \|` / `\| 失败 \|` | `\| PASS \|` 行 Notes 里的 fail/failure 措辞 |
| `N failed` / `N failures`（N>0，非历史行） | `0 failed`；`10 failures … resolved` |
| `Remaining failures:` 非 None | `**Remaining failures:** None.` |
| `## Failures` 节正文非 None | `## Failures\n\nNone.` |

87-0630：四包 `flutter test` 全绿仍 Phase 7 failed → 修 gate 后断点续跑 Phase 7/8。

---

## 10. 配图占位 → Phase 10 Agent 成品图

工具包 **Phase 3** 写占位 PNG + `image_prompts.{md,json}`；**Phase 4–9 保持占位**，不在中间阶段换图。

| 阶段 | 配图行为 |
|------|----------|
| Phase 3 | 脚本写 PLACEHOLDER + manifest |
| Phase 4–9 | 不拉图、不程序化替换 |
| **Phase 10** | **Agent** 读 `image_prompts.md`，按 slot 生成 PNG 写回 manifest 路径 |

| 组件 | 作用 |
|------|------|
| `prompts/flutter/phase9_asset_generator.txt` | Phase 10 Agent 配图 prompt |
| `pipeline._phase10_asset_generator` | 批次最后一步（需 Phase 7 通过） |
| `batch/phase9_asset_gate.py` | gate：live 路径存在、≥5120B、**无 MD5 重复** |
| `scripts/a_side/audit_assets.py` | lib + JSON seed 引用对齐 |
| `scripts/a_side/install_generated.py` | Agent PNG → assets（`--force`） |
| `python3 -m batch generate-assets <flutter_dir>` | **Cursor 多任务单包** — 只跑 Agent 配图 |
| `python3 scripts/generate_image_prompts.py` | 同上（薄封装） |

**Phase 8 demo_mock**（tool_flutter）：`pipeline._phase8_demo_mock` 写入 `demo_mock/` 脚手架；模板 json 仍须按 Entity 手改。Canonical `scripts/demo_mock/import_demo.py` 支持 **`preferencesKeyPrefix`**、`{{FILE}}` 紧凑 JSON、`{{DAYS_AGO:N}}`、**`terminate_app` + `flush_prefs_daemon`（cfprefsd）**；Phase 8 scaffold 默认带 `flutter.` 前缀。import 后须 **Simulator 图标冷启动**（禁 Hot Restart / import 后再 `flutter run`）。详见 `2_领域/App-Store-审核风控/a面研发checklist/05-Flutter演示mock/SKILL.md`。

**layout slot vs manifest**：Phase 3 除 `image_prompts.json` 外，`本包资源布局.json` 的 `assetSlots` 也会落盘占位 PNG；实现若改 UI 不再引用，Agent 须删磁盘占位并清空 `assetSlots`（见 `2_领域/iOS-Flutter-开发/Flutter-asset-alignment-pitfalls.md`）。

---

## 14. 产A总库与 task.csv（2026-07）

| 项 | 说明 |
|----|------|
| **产 A 模块** | `batch/prod_a_registry.py` — 名称 + 首个商品Code 查重 |
| **产 A 来源** | 飞书 Bitable「产A任务·准备工作看」（`config/feishu.yaml` → `tbl3WJeV2HQnVsYE`） |
| **台账** | 根目录 `task.csv`（27 列）；`batch/task_schema.py` / `csv_tasks.py` |
| **主题 join** | `batch/theme_library.py`（临时扫 `*主题库*.csv`；待在线化） |
| **当前批次** | `87-0701-0703` 合并 12 行（`# batchId:` 注释） |

---

## 15. task.csv 列结构（38 列）

| 分组 | 列 |
|------|-----|
| 基础 10 列 | 应用主名称、全称、状态管理、架构模式、命名混淆规则、协议风格、隐私文件、仓库地址、首个商品Code、编程风格 |
| 应用类型 | `应用类型`（如 `tool_flutter`） |
| 主题库 7 列 | `主题编号`、`中文主题`、`赛道分类`、`目标人群`、`核心场景`、`本地功能`、`productFlow` |
| PM 六维 | `mainFeature`、`toolInputModality`、`toolListLayout`、`signatureFeature`、`monetizationHook`、`emptyStateTone` |
| Designer 七维 | `colorTemperature` … `iconStyle` |
| H5 Bridge 七维 | `webviewEngine` … `bridgeInjectTiming`（仅 `h5_shell` 行必填） |

- Tab 名（`tab1Name`/`tab2Name`/`tab3Name`）**不在 CSV**；由 PM Phase 写入 `本包登记信息.json` → `contentpack-registry.json`。
- 旧单列 `themeAngle` 已移除；运行时由 `theme_fields` 从平铺列拼英文 desc。
- 一次性迁移：`python3 -m batch migrate-theme-columns`；移除历史 tab 列：`python3 -m batch migrate-drop-tab-columns`。

---

## 11. 全局大脑还应读什么

| 主题 | 本仓库文件 |
|------|------------|
| **A 面业务总览** | `1_项目/A-Crush/cursor-ios-batch/A-Crush项目总览.md` |
| 目录与 Git | `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` |
| 内购 12+8 档位、已产包同步 | `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch内购档位维护.md` |
| 重复名/IAP/改名 | `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch已产包修正流程.md` |
| 能力总索引 | `3_资源/项目功能对齐索引.md` |
| A 面 checklist | `2_领域/App-Store-审核风控/a面研发checklist/` |
| 断点续跑 | `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch断点续跑.md` |
| **单包会话沉淀** | `1_项目/A-Crush/cursor-ios-batch/_sessions/<项目>/`（低优先级；旧顶层 stub 新老兼容，见 `_sessions/README.md`） |
| Phase 7 gate | 本文 §9 |
| Phase 10 配图 | 本文 §10 |
| Widget test 踩坑 | `2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md` |
| 架构模式（GetX/MobX/Bloc/Provider） | `2_领域/iOS-Flutter-开发/Flutter-architecture-patterns.md` |
| 权限运行时 | `2_领域/iOS-Flutter-开发/Flutter-permission-runtime-pitfalls.md` |
| 提纯节奏 | `00_meta/提纯节奏.md` |
| 批次准备 pick-theme | `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-批次准备pick-theme-20260702.md` |
| task.csv 平铺重构 | `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-task.csv平铺重构-20260702.md` |
| deck 扩池 / combo ledger | `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-deck全维扩池-20260702.md` · `cursor-ios-batch-deck-combo-ledger-20260702.md` |
| Pipeline V2 / V3 | `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-pipeline-v2-20260703.md` · `cursor-ios-batch-pipeline-v3-4agent.md` |
| 国内镜像 pub get 崩溃 | `2_领域/iOS-Flutter-开发/Flutter-pub-mirror-advisories-pitfall.md` |

---

## 12. 本地跑包踩坑（pub 镜像）

`PUB_HOSTED_URL=https://pub.flutter-io.cn` 时，`flutter clean` 后 `pub get` 可能因 **advisories 缓存** 崩溃（`HostedSource._getAdvisories`）。  
已验证修复：

```bash
rm -rf ~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json
flutter pub get
```

详见 `Flutter-pub-mirror-advisories-pitfall.md`（首案 Knitio，2026-06-30）。

---

## 13. Agent 回写铁则

白名单项目任务结束时，Agent **必须**检查是否有可复用结论未写入 global-brain；Cursor 会话摘要 **不会**自动写入第二大脑。

| 产出类型 | 落盘路径 |
|----------|----------|
| 跨项目通用踩坑、规范、流程 | `2_领域/` **顶层** |
| 单项目单次会话（`cursor-ios-batch-<项目>-<主题>-<日期>.md`） | `1_项目/A-Crush/cursor-ios-batch/_sessions/<项目>/` |
| 审核风控 | `2_领域/App-Store-审核风控/` |
| 临时未分类 | `1_项目/A-Crush/cursor-ios-batch/合包索引/` → 验证后提升 |

**写入只落 `_sessions/<项目>/`**，勿在 `1_项目/A-Crush/cursor-ios-batch/合包索引/` 堆单包会话。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
