# h5-default-seed-bootstrap 未挂载 — pitfalls

> **现象**：产包含 `h5/src/store/defaultSeed.ts`（plans/runs 种子 + vault 路径），但用户首次打开 Hub/Runs **空态**。  
> **案例**：Temioo-OC（2026-07-13）

## 根因

Agent 写了 `ensureBootstrapData()` 模块，但 **未在 Welcome `continueFlow` 调用**（或 Splash→Hub 路径）。localStorage 种子从未写入。

与「Vite `import` seed 图内联进单文件 HTML、CDN 缺图」是**不同坑**；可并存。

## 判定

```bash
rg 'ensureBootstrapData' <工作区>/h5/src/views/WelcomeView.logic.ts
# 无匹配 → 高风险空态
```

流水线 gate（`dev.h5.gate` / `h5-post`）：

```bash
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_default_seed import collect_h5_default_seed_violations
for i in collect_h5_default_seed_violations(Path('<工作区>')): print(i)
"
```

## 修复

1. `WelcomeView.logic.ts` → `continueFlow()` 首行 `ensureBootstrapData()`
2. `HubView.logic.ts` → `onMounted` 兜底（已走过 Welcome 的 dev 场景）
3. `SettingsView.logic.ts` → `clearData` 写 `BOOTSTRAP_KEY`，清空后**不**再灌
4. 配图放 **`ios/{AppName}/SeedBundle/`**（OC/Swift 打进安装包），seed 用 `vaultAssetPath()` → 逻辑 `assets/img/` · Native 按文件名解析；**禁止** workspace `assets/img/` 双份、`h5/assets/{prefix}_vault/` 与 `h5_site/**/assets/`

## 流水线防复发

- `scripts/batch/h5_default_seed.py` 硬 gate
- 模板：`welcome.logic.ts.tpl` / `defaultSeed.ts.tpl` / `settings.logic.ts.tpl`
- `phase_h5_implementer.txt` §13

## 复发案例 · buildDefaultPlans 被 Agent 删掉（2026-07-16）

| 项 | 说明 |
|----|------|
| **现象** | `功能文档.md` 含 `ensureBootstrapData()` / first launch 描述，但 `defaultSeed.ts` 仅有 `ensureBootstrapData` 无 `buildDefaultPlans()` → dev.h5.gate 硬拦 |
| **根因** | `requires_default_seed()` 由产品文档 bootstrap 标记触发；Agent 按猫咪玩法重写 seed 时丢弃模板中的 `buildDefaultPlans` |
| **修复** | 保留 `buildDefaultPlans(): [{ title: '…' }]` 至少 1 条；与业务数据可解耦，仅满足 gate |
| **案例** | Meowio `defaultSeed.ts`（20260716）；Letioo 同期同类修复 |

会话：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-TEST0714-LetiooMeowio产包收尾与门禁-20260716]]

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 编组 I checklist：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组I-默认首发数据/SKILL]]
- Temioo 会话：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/h5-shell-pipeline-Temioo-IAP与默认数据bootstrap-gate-20260713]]
