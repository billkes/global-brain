# 0630 坏包判定 — Nelio / Draioo / Oxioyy

> 2026-06-30 · 项目路径 `cursor-ios-batch/43-analysis/0630/`  
> **全量 16 包复盘**见 `1_项目/A-Crush/cursor-ios-batch/合包索引/0630-4.3复盘索引.md` · 全局结论 `2_领域/App-Store-审核风控/0630-4.3复盘结论.md`

## 判定

三案均为 **坏包**（当日合并 B 面后直接 4.3），不再复用/改皮重提。

| App | 产线 | 主题来源 |
|-----|------|----------|
| Nelio | 早期产A（`registeredAt` 2026-05-19） | 登记表无主题来源 |
| Draioo | 87-0623（`registeredAt` 2026-06-23） | 主题库 |
| Oxioyy | 87-0623（`registeredAt` 2026-06-23） | 主题库 |

## 早期结论（三案专项，2026-06-30）

- **主因是选题/产品形态**，非代码四维不足（Oxioyy MobX+VIPER 仍挂）。
- 共享 **六步产品流**：录入 → 台账 → 对比 → 笔记 → 导出卡片 → 时间线。
- 功能形态：**统计对照本 / 管理器 / 小众专业台账**。
- 副标题泛化 workflow 词对：Polish/Bloom、Crisp/Layer、Soft/Summit。

## 16 包复盘后的补充（2026-07-01）

全量对照后，**批次主因升级为**：6/22 后新产线 registry 新字段（`monetizationHook` / `emptyStateTone` 等）默认值池过窄导致同批撞车。三案「六步产品流 / 专业台账」降为**弱信号**，与 H3 一致。

**Nelio 特例**：5-19 早产仍挂，不符合「新产线」主线，需单包复盘。

## 报告

| 报告 | 路径 |
|------|------|
| 全量复盘总结 | `43-analysis/0630/reports/0630复盘-总结.html` |
| 全量归因详版 | `43-analysis/0630/reports/0630复盘-归因.html` |
| 早期三案判定 | `43-analysis/0630/reports/0630坏包判定.html`（若存在） |

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
