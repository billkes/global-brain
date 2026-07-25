# A-Crush 项目总览（功能逻辑刻印）

> **仓库**：`/Users/ios-dev/Desktop/projects/A-Crush`（Codeup `A-Crush.git`，主开发分支如 `billkes/release/2.0.0`）  
> **实质内容**：几乎全部为子目录 **`cursor-ios-batch/`** —— iOS 马甲包 **A 面** 的 Cursor Agent + Python 批量生产系统。  
> **不在本仓**：B 面合包（见 `WanFaGuiYi` 等）、在线协议发布（见 `online-doc`）、App Store 后台操作。

---

## 1. 业务定位（Why）

| 层 | 说明 |
|----|------|
| **产品形态** | 工具包 / 图文包 / 视频流包（Flutter 为主；原生 Swift/OC 工具包仍支持） |
| **商业角色** | **A 面**：独立主题、可上架、可过审的「工具/内容」壳；内购为消耗型金币；合规隐私与权限 |
| **核心风险** | 苹果 **4.3**（重复/模板化）、2.1 完整性、5.1 隐私、3.1.1 内购 |
| **解决思路** | 主题库 + 登记表防重复 + 四维抽卡 + 代码组合冷却 + 多 Phase Agent 分工 + 脚本校验 |

**一句话**：用可重复的工业化流水线，批量产出「彼此不像」的 Flutter iOS 应用工程，供上架与后续合包使用。

---

## 2. 仓库结构（What）

```
A-Crush/
├── README.md                 # Codeup 默认说明（非业务文档）
└── cursor-ios-batch/         # ★ 全部业务能力在此
    ├── task.csv              # 唯一批次台账（27 列，# batchId: 注释）
    ├── scripts/batch/        # Python 编排与 Phase 实现
    ├── output/{App}-Flutter/ # 平铺产出（无批次日期壳）
    ├── data/                 # registry、imports（产A总库）、static、decks
    ├── docs/                 # 规范（会复制子集进 workspace）
    ├── prompts/flutter/      # 各 Phase 的 Agent 提示词
    ├── docs/commands/        # ios-01/02/03、Git 手册、协议链接等
    ├── scripts/a_side/     # A 面 audit、demo_mock 等
    ├── 43-analysis/          # 4.3 分析（{MMDD}/ 按次隔离）
    └── config/               # config.yaml / config.env
```

**Agent 工作目录**（单包）：`output/{AppName}-Flutter/{AppName}/`  
**Git 仓库根**：`output/{AppName}-Flutter/`（Phase 3 后 init，Phase 3–10 自动 commit；有仓库地址则 push）。

---

## 3. 端到端生命周期（How · 主链路）

```mermaid
flowchart LR
  subgraph prepare [批次准备]
    T[主题库 / 在线表格]
    C[task.csv 台账]
    F[task fill 四维+PM]
    A[task audit / ready]
  end
  subgraph run [批量生产]
    B[./run.sh / python3 -m batch]
    O[output 平铺各包]
  end
  subgraph post [交付与下游]
    G[Git auto commit + optional push]
    L[online-doc 在线协议]
    S[App Store Connect]
    W[B 面合包 WanFaGuiYi 等]
  end
  T --> C
  F --> C
  A --> C
  C --> B --> O --> G --> S
  O --> L
  G --> W
```

### 3.1 批次准备（`task.csv`）

| 步骤 | 命令/动作 | 作用 |
|------|-----------|------|
| 1 | 填 `task.csv` 基础 10 列 + 主题库平铺列 | 名称、仓库、主题编号/中文主题/赛道等 |
| 2 | `python3 -m batch task fill` | 四维 + PM 五维 |
| 3 | `python3 -m batch task audit` | 批内唯一 + 跨批冷却（严格） |
| 4 | `python3 -m batch task ready` | 验签后 `./run.sh` |

**27 列结构**见 `cursor-ios-batch项目地图.md` §15。  
**2026-07 重构**：`2_领域/cursor-ios-batch-流水线/cursor-ios-batch-task.csv平铺重构-20260702.md`。

缺必填列时 `./run.sh` / `task ready` 会报错退出。

### 3.2 批量生产（核心）

**入口**：

- 交互：`./run.sh`（选批次、范围、新建/断点续跑）  
- 自动化：`./run.sh` 或 `python3 -m batch`（可选 `--name` / `--row`；`./run.sh` 已设 PYTHONPATH）

**编排**：`scripts/batch/orchestrator.py` → 逐包调用 `FlutterPipeline`（`tool_flutter` / `contentpack` / `videostream`）。

**单包 Phase（Flutter 工具包当前主线，README 称 1–8）**：

| Phase | 执行者 | 产出 / 动作 |
|-------|--------|-------------|
| 1 | Agent PM | `功能文档.md`、`本包登记信息.json`、登记 **contentpack-registry** |
| 2 | Agent 设计 | `视觉蓝图.md`、`本包视觉锁.json`、image_prompts |
| 3 | 脚本 | `flutter create`、四维锁定目录骨架、IAP 文件拷贝、catalog 生成 |
| 4 | Agent 开发 | 业务代码、内购、权限、Tab、创新功能 |
| 5 | Agent 自审 | `self-review-report.md`（可 `skip_self_review` 跳过） |
| 6 | 脚本 | `flutter pub get` + `analyze` + **A 面 audit 脚本** |
| 7 | Agent 测试 | widget test + Main Tool Flow（失败可打回 Phase 4） |
| 8 | Agent | `ROUTE_DEMO_PLAN.md`（录屏/验收路线） |

**断点**：`.build-state.json`；Phase 6 done 整包跳过。详见 `cursor-ios-batch断点续跑.md`。

**记忆真相源**（Agent 无跨会话记忆）：

| 数据 | 路径 | 用途 |
|------|------|------|
| 包登记表 | `data/registry/contentpack-registry.json` | 主题、创新 Tab、布局、代码组合、`batchId`；Phase 1 前「已占用」 |
| 工具包登记 | `data/registry/tool-registry.json` | 原生工具包 |
| 四维账本 | `data/registry/dimension-combos-ledger.json` | 1400 组合抽卡去重 |
| 产 A 总库 | 飞书 Bitable「产A任务·准备工作看」（在线只读） | 名称 + 首个商品Code 查重 |
| 批次台账 | 根目录 `task.csv` | 27 列唯一真相源 |
| 代码组合 | `scripts/alloc_code_combo.py` + 本包 `本包代码组合.json` | 60 天冷却（config `evolution.cooldown_days`） |

Phase 1 后 **相似度检查**（`batch/registry.py`）：创新 Tab、布局三元组、主题 Jaccard 等冲突 → 一次差异化修复 → 再 append 登记表。

### 3.3 产出后（人工 / 外仓）

| 步骤 | 负责 | 说明 |
|------|------|------|
| Git | **脚本 + 人工** | Phase 3–10 自动 commit；有「仓库地址」则 push；见 `docs/commands/Git仓库操作命令.md` |
| 已产包修正 | Agent + 人工 | 重复名/IAP/改名不重跑全批 → `cursor-ios-batch已产包修正流程.md` |
| IAP 调价 | A-Crush 真源 + 各 Flutter 仓 | `assets/iap-products.json`（12+8=20 档，**表格无标签则不写 tags**） |
| 法律协议在线版 | **online-doc** | 与 `docs/法律协议规范.md` 配合；详见 `4_归档/online-doc/项目总览.md` |
| B 面合包 | 外项目 | 全局 `2_领域/App-Store-审核风控/b面合并checklist/` + `2_领域/cursor-ios-batch-流水线/WanFaGuiYi-合包流水线与checklist分工.md` |
| A 面复检 | checklist + `scripts/a_side/audit_*.py` | 全局已吸收 |

---

## 4. 差异化体系（防 4.3 的逻辑内核）

**三条轴**（见项目 `docs/03-差异化与过审.md`）：

1. **产品/设计**：主题平铺列（编号/赛道/人群/场景等）、创新 Tab、Feed/Detail/Profile 布局 → 登记表 + Phase 1 相似度  
2. **代码/工程**：状态管理 × 架构 × 命名混淆 × 编程人设（CSV 四维）+ alloc 组合 → Phase 3 脚手架 + Phase 4 实现  
3. **时间**：同一代码组合 **60 天冷却**；同批内 ios-03 **多样性自审**

**批次防火墙**：`batch/batch_firewall.py` 当前为占位（主题来自主题库，旧主题方向检测已移除）。

**IAP**：真源 `assets/iap-products.json` + CSV「首个商品Code」→ `iap-catalog.generated.md` + Dart catalog；详见 `cursor-ios-batch内购档位维护.md`。

---

## 5. 配置与运行时行为

配置文件：`config/config.yaml`（或 `config.env`），优先级：CLI > 环境变量 > yaml > env > 默认。

| 配置块 | 典型项 |
|--------|--------|
| `runtime.agent_isolation` | true = 每次 Agent 调用复制到临时目录，防同批抄袭 |
| `runtime.skip_self_review` | 跳过 Phase 5 |
| `runtime.phase1_cache` | Phase 1 缓存 |
| `build.max_build_fix_rounds` | 编译失败 Agent 修复轮数 |
| `evolution.cooldown_days` | 代码组合冷却 |
| `git.*` | 远端模板；`batch/git_ops.py` 单包 Phase commit + 可选 push |

---

## 6. 三种包类型（队列 `类型|` 前缀）

| 类型 | 含义 | 登记表 | 当前主力 |
|------|------|--------|----------|
| `tool_flutter` | Flutter 工具包 | contentpack-registry | ✅ 87-0629 等批次 |
| `contentpack` | 图文包 Flutter | contentpack-registry | ✅ |
| `videostream` | 视频流 Flutter | contentpack-registry | ✅ |
| `tool` / `tool_oc` | 原生 Swift / OC 工具包 | tool-registry | 旧脚本路径仍存在 |

---

## 7. 与全局第二大脑的分工

| 位置 | 放什么 |
|------|--------|
| **global-brain** | 跨项目结论：本总览、IAP 维护、已产包修正、断点续跑、A/B 面 checklist、**App-Store-Guideline-4.3-Spam**、**Flutter-legal-webview-pitfalls** |
| **A-Crush 本地** | 源码、登记表 JSON、prompt 模板、output 产出、config 密钥 |
| **online-doc** | 协议在线文档生成（白名单另一项目）；主入口 `4_归档/online-doc/项目总览.md` |

**Agent 铁则**：白名单任务开始前读 global-brain 全部 `.md`；任务结束检查是否需回写 inbox/tech_common。**Cursor 会话摘要不会自动入库。**

---

## 8. 文档阅读顺序（Agent 执行 A-Crush 任务）

1. 本文件（总览）  
2. `cursor-ios-batch项目地图.md`（目录与 Git 约定）  
3. 按任务类型：`cursor-ios-batch内购档位维护.md` / `cursor-ios-batch已产包修正流程.md` / `cursor-ios-batch断点续跑.md`  
4. 项目本地 `cursor-ios-batch/docs/文档索引.md` → 按需深入  
5. 风控：`2_领域/App-Store-审核风控/App-Store-Guideline-4.3-Spam.md` → `a面研发checklist/`、`b面合并checklist/`  

---

## 9. 常见任务 → 动作映射

| 用户意图 | 首要动作 |
|----------|----------|
| 新批次跑包 | 准备 `tasks/` → `./run.sh` 或 `batch --task` |
| 断点续跑 | `./run.sh` 选已有 output 目录 |
| 只跑一包 | `--name App` 或 `--row N` |
| 改 IAP 价表 | 改 `assets/iap-products.json` → 已产包同步 → 分仓 push |
| 重复名/商品Code | 先改 task → 审名 → 已产包修正流程 |
| 首次 push | 各 `{App}-Flutter` 内 `git init` + push（Codeup 须先有仓库）；87-0701 四包见 `1_项目/A-Crush/cursor-ios-batch/合包索引/*-20260701-A面索引.md` |
| 协议链接回填 | `2_领域/App-Store-审核风控/a面研发checklist/04-Flutter协议链接/SKILL.md` |
| 协议 WebView 真机闪退 | `2_领域/iOS-Flutter-开发/Flutter-legal-webview-pitfalls.md`（锁 wkwebview 3.17） |
| 4.3 拒审 / 条文 | 先读 `2_领域/App-Store-审核风控/App-Store-Guideline-4.3-Spam.md`；**0630 复盘** `0630-4.3复盘结论.md`；分析见 `43-analysis/{MMDD}/` |

---

## 10. 子文档索引（global-brain 内）

| 文件 | 主题 |
|------|------|
| `A-Crush项目总览.md` | 本文件 · 业务与主链路 |
| `cursor-ios-batch项目地图.md` | 目录、Phase 摘要、Git |
| `cursor-ios-batch断点续跑.md` | run.sh 续跑机制 |
| `cursor-ios-batch内购档位维护.md` | 12+8 IAP、已产包同步 |
| `cursor-ios-batch已产包修正流程.md` | 改名、IAP 前缀、两步法 |
| `2_领域/App-Store-审核风控/App-Store-Guideline-4.3-Spam.md` | Apple 4.3 (a)(b) 官方原文 · 中文要点 · 批量映射 |
| `2_领域/App-Store-审核风控/0630-4.3复盘结论.md` | 0630 批次 16 包挂 7 · 新产线 registry 字段撞车主因 |
| `Flutter-legal-webview-pitfalls.md` | 协议 WebView iOS 闪退（wkwebview 3.17 + auth 回调） |
| `3_资源/项目功能对齐索引.md` | 能力登记表 |
| `1_项目/A-Crush/cursor-ios-batch/合包索引/cursor-ios-batch对话沉淀-20260629.md` | 单次批次决策快照 |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
