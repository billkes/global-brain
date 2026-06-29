# cursor-ios-batch 项目地图

> 项目根：`/Users/ios-dev/Desktop/projects/A-Crush/cursor-ios-batch`  
> 归属：A-Crush 白名单；**源码与脚本留在项目本地**，本文件为全局第二大脑索引与流程摘要。

---

## 1. 是什么

Python + Cursor Agent 驱动的 **Flutter 马甲包批量生产**流水线：按 `tasks/{批次}/` 台账逐包跑 Phase 1–7，产出落在 `output/{日期}-{序号}-{批次}/`。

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
| `prompts/flutter/` | Phase 1–7 Agent 提示词 |
| `project-commands/` | Cursor 命令说明（队列、命名、商品 Code、Git 手册） |
| `data/` | 登记表、approved-names、approved-product-codes、contentpack-registry.json |
| `config/config.yaml` | 运行时配置（如 agent_isolation） |
| `scripts/` | alloc 组合、A 面 audit、demo_mock 等（**不迁入全局大脑**） |

**单包 workspace 关键文件**：`.build-state.json`、`功能文档.md`、`iap-catalog.generated.md`、`iap-products.json`、`lib/**/`*iap*`.dart`、`本包登记信息.json`。

---

## 3. 批次准备顺序（跑批前）

| 步骤 | 命令/动作 | 产出 |
|------|-----------|------|
| 1 | `ios-01-prepare-queue` | 审核队列、写 `data.txt` |
| 2 | `ios-02-prepare-product-codes` | 填 CSV「首个商品Code」 |
| 3 | `ios-03-prepare-dimensions` | `python3 -m batch.dimension_ledger draw --csv tasks/{批次}/data.csv` |

CSV 四维/协议/隐私/商品 Code 为空时跑批会报错，需先补齐。

---

## 4. Phase 与产出（摘要）

| Phase | 内容 |
|-------|------|
| 1 | PM 功能蓝图、`本包登记信息.json`、登记 contentpack-registry |
| 2 | `flutter create`、目录与资源 |
| 3 | 业务代码（含 IAP catalog 实现） |
| 4–6 | 资源、编译、工程体检 |
| 7 | 自审 |

断点：`.build-state.json`；Phase 6 done 后整包可跳过。详见项目 `docs/02-流程与记忆.md` 与全局 `cursor-ios-batch断点续跑.md`。

---

## 5. Git 与远端（脚本不做 git）

- 批次 **不自动** init/commit/push。
- 每包独立仓库根：`output/{批次}/{AppName}-Flutter/`。
- CSV「仓库地址」→ Codeup `linlin/{AppName}-Flutter.git`。
- 手册：`project-commands/Git仓库操作命令.md`。
- **远端不存在**时 `git push` 报「未知的仓库路径」→ 需在 Codeup 先建空仓库或改路径后再推。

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

## 9. 全局大脑还应读什么

| 主题 | 本仓库文件 |
|------|------------|
| **A 面业务总览** | `01_tech_common/A-Crush项目总览.md` |
| 目录与 Git | `01_tech_common/cursor-ios-batch项目地图.md` |
| 内购 12+8 档位、已产包同步 | `01_tech_common/cursor-ios-batch内购档位维护.md` |
| 重复名/IAP/改名 | `01_tech_common/cursor-ios-batch已产包修正流程.md` |
| 能力总索引 | `03_inbox/项目功能对齐索引.md` |
| A 面 checklist | `02_audit_risk/a面研发checklist/` |
| 断点续跑 | `01_tech_common/cursor-ios-batch断点续跑.md` |
| a面审计语义等价 | 本文 §8；inbox `cursor-ios-batch-a面审计语义等价-20260629.md` |

---

## 10. Agent 回写铁则（本次对话暴露的缺口）

白名单项目任务结束时，Agent **必须**检查是否有可复用结论未写入 global-brain；Cursor 会话摘要 **不会**自动写入第二大脑。

可写入 `03_inbox/`（临时）→ 验证后提升到 `01_tech_common/` 或 `02_audit_risk/`。
