# Temioo — IAP 编组 C 审计 + 默认数据 bootstrap 流水线固化

> 日期：2026-07-13  
> 工作区：`h5-shell-pipeline/output/Temioo-OC/Temioo/`  
> 前缀：`uhfnf` · 壳型：`h5_oc_shell`

## 结论摘要

| 主题 | 结论 |
|------|------|
| 编组 C IAP | ✅ Temioo 静态 gate 全过；壳侧交易幂等未实现（协议层风险，非编组 C 硬性项） |
| 默认数据空态 | ❌→✅ `defaultSeed.ts` 存在但 **未调用** `ensureBootstrapData()`；已修复 Welcome/Hub 挂载 |
| 流水线 | 新增 `h5_default_seed.py` 硬 gate → `dev.h5.gate` + `h5-post` |
| Checklist | 编组 I SKILL + 主编 SKILL 补充 gate 命令与模板路径 |

---

## 编组 C · IAP 壳侧（Temioo）

| 检查 | 结果 |
|------|------|
| 无 `.storekit` / Scheme 绑定 | ✅ |
| 商店 SKU `Heat00`–`Heat18` 对齐 `iap-catalog.generated.md` | ✅ |
| 取消购买静默 + loader 关闭 | ✅ `iapUserMessage` + `finally` |
| Plaza 测购 `311400` 仅 `PlazaView` | ✅ |
| legacy `324001`/`32408` | ✅ 无 |

**协议层备注（未阻断交付）**

- `UhfnfPulseCredit.m` 无 `fulfilledTransactions` 去重 → 重放可能重复加币
- H5 价格来自 catalog 静态表，非 StoreKit `getProducts`

---

## 编组 I · 默认数据空态根因与修复

### 现象

用户首次进 Hub / Runs 为空，尽管包内已有 `h5/src/store/defaultSeed.ts`（3 草稿 + 3 runs + vault 图）。

### 根因

`ensureBootstrapData()` **从未被调用**：

- `WelcomeView.logic.ts` 的 `continueFlow()` 只写 `uhfnf_welcome_v1` 即跳转 Hub
- 与早前「vault import 内联缺图」为**不同问题**；本次为 **挂载遗漏**

### 本包修复

| 文件 | 改动 |
|------|------|
| `WelcomeView.logic.ts` | `continueFlow()` 首行 `ensureBootstrapData()` |
| `HubView.logic.ts` | `onMounted` 兜底调用 + `refresh()` |
| `SettingsView.logic.ts` | `clearData` 写入 `BOOTSTRAP_KEY`，清空后不再灌数 |
| `h5/assets/uhfnf_vault/` | 补 3 张 seed 图（dev 预览） |

### 流水线固化（h5-shell-pipeline 仓）

| 产物 | 说明 |
|------|------|
| `scripts/batch/h5_default_seed.py` | `requires_default_seed` + `collect_h5_default_seed_violations` |
| `dev.h5.gate` / `h5-post` | 接入硬 gate |
| `h5_page_scaffold` | 缺模块时落盘 `defaultSeed.ts.tpl` / `settings.logic.ts.tpl` |
| `welcome.logic.ts.tpl` | Continue 内强制 `ensureBootstrapData()` |
| `phase_h5_implementer.txt` §13 | Agent 必写种子 + 挂载 |
| `tests/test_h5_default_seed.py` | 6 项单测 |

**触发条件**：产品文档含「演示数据/静默预置」等，或路由 Welcome + Hub/Runs 列表型。

```bash
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_default_seed import collect_h5_default_seed_violations
print(collect_h5_default_seed_violations(Path('output/Temioo-OC/Temioo')) or 'PASS')
"
```

Temioo 修复后：**PASS**。

---

## Checklist 更新（global-brain）

- `h5-shell-加工checklist/编组I-默认首发数据/SKILL.md` — gate 命令、模板路径、`vaultAssetPath` 规范
- `h5-shell-加工checklist/SKILL.md` — 自动化入口补编组 I gate

---

## 待办（未在本会话完成）

- OC 壳重编译后真机验证 IAP + pickImage
- 可选：`UhfnfPulseCredit.m` 交易幂等去重
- 流水线 `--force` 从 step 11+ 续跑（若批次未完结）

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

- 包索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 加工索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/H5壳加工索引-20260713]]
- 共性 pitfall：[[2_领域/cursor-ios-batch-流水线/h5-default-seed-bootstrap未挂载-pitfalls-20260713]]
- 编组 C：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组C-IAP壳侧/SKILL]]
- 编组 I：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组I-默认首发数据/SKILL]]
