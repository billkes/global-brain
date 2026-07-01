# 0630 坏包判定 — Nelio / Draioo / Oxioyy

> 2026-06-30 · 项目路径 `cursor-ios-batch/43-analysis/0630/`

## 判定

三案均为 **坏包**（当日合并 B 面后直接 4.3），不再复用/改皮重提。

| App | 产线 | 主题来源 |
|-----|------|----------|
| Nelio | 早期产A | 来源为空 |
| Draioo | 87-0623 | 自己出题 |
| Oxioyy | 87-0623 | 自己出题 |

## 结论（对照 0612 首轮 33 App）

- **主因是选题/产品形态**，非代码四维不足（Oxioyy MobX+VIPER 仍挂）。
- 共享 **六步产品流**：录入 → 台账 → 对比 → 笔记 → 导出卡片 → 时间线。
- 功能形态：**统计对照本 / 管理器 / 小众专业台账**（themes-cn 明文）。
- 副标题泛化 workflow 词对：Polish/Bloom、Crisp/Layer、Soft/Summit。
- 无一走主题库免死路径。

## 报告

`43-analysis/0630/reports/0630坏包判定.html`

## 待补

- 87-0623 同批 Gooiba/Voioly 过审状态（对照组）
