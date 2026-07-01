# cursor-ios-batch 项目地图

> 项目根：`/Users/ios-dev/Desktop/projects/A-Crush/cursor-ios-batch`  
> 归属：A-Crush 白名单；**源码与脚本留在项目本地**，本文件为全局第二大脑索引与流程摘要。

---

## 1. 是什么

Python + Cursor Agent 驱动的 **Flutter 马甲包批量生产**流水线：按 `tasks/{批次}/` 台账逐包跑 **Phase 1–10**，产出落在 `output/{日期}-{序号}-{批次}/`。

唯一 CLI 入口：

```bash
cd cursor-ios-batch
python3 -m batch --task tasks/87-0629
```

交互菜单：`./run.sh`（含断点续跑，见 `cursor-ios-batch断点续跑.md`）。

---

## 2. 目录拆分（Agent 先建立心智模型）

| 路径 | 职责 |
|------|------|
| `tasks/{批次}/` | **任务台账**：`data.csv`（10 列）、`data.txt`（队列）、`names.txt`、`themes-cn.txt`、`首个商品Code.txt` 等 |
| `output/{日期}-{序号}-{批次}/` | **批次产出**：`{AppName}-Flutter/{AppName}/` 为单包 workspace |
| `assets/` | 全局静态资源真源（含 `iap-products.json`、PrivacyInfo 模板） |
| `batch/` | Python 流水线（orchestrator、pipeline、iap_catalog、dimension_ledger 等） |
| `docs/` | 规范文档（跑批时会复制子集到 workspace） |
| `prompts/flutter/` | Phase 1–10 Agent 提示词 |
| `project-commands/` | Cursor 命令说明（队列、命名、商品 Code、Git 手册） |
| `data/` | 产A总库 CSV（名称+商品Code）、contentpack-registry.json 等 |
| `config/config.yaml` | 运行时配置（如 agent_isolation） |
| `scripts/` | alloc 组合、A 面 audit、demo_mock 等（**不迁入全局大脑**） |

**单包 workspace 关键文件**：`.build-state.json`、`功能文档.md`、`iap-catalog.generated.md`、`iap-products.json`、`lib/**/`*iap*`.dart`、`本包登记信息.json`。

---

## 3. 批次准备顺序（跑批前）

| 步骤 | 命令/动作 | 产出 |
|------|-----------|------|
| 1 | `ios-01-prepare-queue` | 审核队列、写 `data.txt` |
| 2 | `ios-02-prepare-product-codes` | 填 CSV「首个商品Code」（查重读产A总库 CSV） |
| 3 | `ios-03-prepare-dimensions` | `python3 -m batch.dimension_ledger draw --csv tasks/{批次}/data.csv` |

CSV 四维/协议/隐私/商品 Code 为空时跑批会报错，需先补齐。

**产 A 总库**（名称 + 首个商品Code）：在线表格导出 → `data/iOS 上包任务&进度表_产A任务_自定义看.csv`；取代 `approved-names.txt` / `approved-product-codes.txt`。跑批加载批次 CSV 时会对照总库并打印警告（`batch/prod_a_registry.py`）。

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

## 5. Git 与远端（脚本不做 git）

- 批次 **不自动** init/commit/push。
- 每包独立仓库根：`output/{批次}/{AppName}-Flutter/`。
- CSV「仓库地址」→ Codeup `linlin/{AppName}-Flutter.git`。
- 手册：`project-commands/Git仓库操作命令.md`。
- **远端不存在**时 `git push` 报「未知的仓库路径」→ 需在 Codeup 先建空仓库或改路径后再推。
- **87-0630 四包**（Knitio / Passoo / Steepo / Pureio）：2026-06-30 已首次 push + 协议链接；**Steepo** A 面 UI + demo_mock（`810bcfb`）、**Passoo**（`a1c5b5a`）、**Knitio** UI/demo（`f0f6c18`）、**Pureio** A 面 UI + demo_mock（`32467ab`）已 push；**Knitio / Pureio** B 面 13 步 check 见 `03_inbox/Knitio-20260630-B面合包索引.md`、`03_inbox/Pureio-20260630-B面合包索引.md`；总索引 `03_inbox/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md`。
- **87-0701 Treloo-Flutter**：2026-07-01 独立仓首次 push（12 commit，`master` → `linlin/Treloo-Flutter.git`，HEAD `5c25439`）；索引 `03_inbox/Treloo-20260630-A面修复索引.md`。
- **87-0701 Petloo-Flutter**：2026-07-01 独立仓首次 push（16 commit + assets fix，`master` → `linlin/Petloo-Flutter.git`，**远端 HEAD `26cc7bd`**）；A 面：Phase7 33 tests、**assets 8 张真图对齐**、OneDrive 协议（本地未 push）、wkwebview 3.17 防闪退、Year Compare Dropdown；索引 `03_inbox/Petloo-20260701-A面索引.md` · assets `01_tech_common/Flutter-asset-alignment-pitfalls.md` §Petloo · WebView `01_tech_common/Flutter-legal-webview-pitfalls.md` · Dropdown `01_tech_common/Flutter-ui-layout-pitfalls.md` §DropdownButton value。**B 面** 13 步 check（Step 8 后）：#1/#5/#10 已修 `d3cbdf1`…`ecccbd8`；`sandrise.today` / `petloojyn.onelink.me`；索引 `03_inbox/Petloo-20260701-B面合包索引.md`。
- **87-0701 Runioy-Flutter**：2026-07-01 独立仓首次 push（15 commit，`master` → `linlin/Runioy-Flutter.git`，HEAD `9ee7897`）；索引 `03_inbox/Runioy-20260701-A面索引.md`。
- **87-0701 Braoio-Flutter**：2026-07-01 独立仓首次 push（13 commit，`master` → `linlin/Braoio-Flutter.git`，HEAD `b3bb27a`）；索引 `03_inbox/Braoio-20260701-A面索引.md`。

A-Crush 主仓与各 Flutter 仓 **分开提交**；改 IAP/已产包时通常：A-Crush 提交 `assets/` + `batch/`，各 Flutter 仓各推一次。

---

## 7. 批次产出物（报告 + 详细日志）

每次 `run_mixed_batch` 结束，在 `output/{批次}/` 自动生成**同名时间戳**两份文件：

| 文件 | 内容 |
|------|------|
| `{YYYY-MM-DD_HH-MM}_batch-report.md` | 汇总表、**失败详情**（phase6/7 原因写入 `.build-state.json`）、各 App Phase 明细 |
| `{YYYY-MM-DD_HH-MM}详细日志.md` | 完整终端镜像；**每行带 `[YYYY-MM-DD HH:MM:SS]`**；批次/App 起止绝对时间 |

实现：`batch/batch_log.py`（tee + 行级时间戳）、`batch/report.py`、`batch/failure_notes.py`。

---

## 8. Phase 6 a面审计（语义等价，非字面 token）

脚本目录：`cursor-ios-batch/scripts/a_side/`（与 global-brain `02_audit_risk/a面研发checklist/06|08|09/scripts/` 同步）。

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
| `batch/phase9_asset_gate.py` | gate：live 路径存在且 ≥5120B |
| `python3 -m batch generate-assets <flutter_dir>` | **Cursor 多任务单包** — 只跑 Agent 配图 |
| `python3 scripts/generate_image_prompts.py` | 同上（薄封装） |

**Phase 8 demo_mock**（tool_flutter）：`pipeline._phase8_demo_mock` 写入 `demo_mock/` 脚手架；模板 json 仍须按 Entity 手改。Canonical `scripts/demo_mock/import_demo.py` 支持 **`preferencesKeyPrefix`**、`{{FILE}}` 紧凑 JSON、`{{DAYS_AGO:N}}`、**`terminate_app` + `flush_prefs_daemon`（cfprefsd）**；Phase 8 scaffold 默认带 `flutter.` 前缀。import 后须 **Simulator 图标冷启动**（禁 Hot Restart / import 后再 `flutter run`）。详见 `02_audit_risk/a面研发checklist/05-Flutter演示mock/SKILL.md`。

**layout slot vs manifest**：Phase 3 除 `image_prompts.json` 外，`本包资源布局.json` 的 `assetSlots` 也会落盘占位 PNG；实现若改 UI 不再引用，Agent 须删磁盘占位并清空 `assetSlots`（见 `01_tech_common/Flutter-asset-alignment-pitfalls.md`）。

---

## 14. 产A总库校验（2026-07）

| 项 | 说明 |
|----|------|
| **模块** | `batch/prod_a_registry.py` + `batch/tests/test_prod_a_registry.py` |
| **数据** | `cursor-ios-batch/data/iOS 上架任务&进度表_产A任务_自定义看.csv`（及主题库 CSV）；说明见 `data/产A总库说明.md` |
| **接入** | `BatchConfig.prod_a_registry_csv`；`load_tasks_from_csv_and_queue(..., prod_a_registry_path=...)` 在 CLI 选批次后校验 theme code |
| **新批次** | `tasks/87-0701/`、`87-0702/`、`87-0703/`（2026-06-30 入库，commit `8da18ff`） |

---

## 11. 全局大脑还应读什么

| 主题 | 本仓库文件 |
|------|------------|
| **A 面业务总览** | `01_tech_common/A-Crush项目总览.md` |
| 目录与 Git | `01_tech_common/cursor-ios-batch项目地图.md` |
| 内购 12+8 档位、已产包同步 | `01_tech_common/cursor-ios-batch内购档位维护.md` |
| 重复名/IAP/改名 | `01_tech_common/cursor-ios-batch已产包修正流程.md` |
| 能力总索引 | `03_inbox/项目功能对齐索引.md` |
| A 面 checklist | `02_audit_risk/a面研发checklist/` |
| 断点续跑 | `01_tech_common/cursor-ios-batch断点续跑.md` |
| Phase 7 gate | 本文 §9 |
| Phase 10 配图 | 本文 §10 |
| Widget test 踩坑 | `01_tech_common/Flutter-widget-test-pitfalls.md` |
| 国内镜像 pub get 崩溃 | `01_tech_common/Flutter-pub-mirror-advisories-pitfall.md` |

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

可写入 `03_inbox/`（临时）→ 验证后提升到 `01_tech_common/` 或 `02_audit_risk/`。
