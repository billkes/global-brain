# App Store Review Guideline 4.3 — Design: Spam

> **来源**：Apple App Store Review Guidelines §4.3（官方英文原文，2026-07-01 登记）  
> **用途**：审核风控基准条文；与项目内《4.3代码防关联策略》《03-差异化与过审》配合使用——本文是**苹果怎么说**，后两者是**我们怎么做**。

---

## 官方原文（English）

### 4.3 Design: Spam

**(a)** Don't create multiple Bundle IDs of the same app (for example, submitting a separate map app for every city in the world instead of a single worldwide map that allows users to search any city). This practice results in unnecessary apps, which makes it hard for users to find the apps they want. If your app has different versions for specific locations, sports teams, universities, etc., consider submitting a single app and providing the variations using in-app purchase.

**(b)** Don't submit apps that are indistinguishable from what's already widely available. Opportunistically creating variants of existing app categories or popular apps degrades App Store discovery, reduces overall app quality, and harms both users and developers. Certain kinds of apps, such as dating, flashlight, sound effects, wallpaper, simple timers, and fortune telling, are well established on the App Store and we will not accept new submissions unless they offer a meaningfully different or improved experience. We may remove these apps from the App Store going forward if they are not updated, improved, or do not attract customers. Other kinds of apps, such as drinking games, Kama Sutra, fart, and burp apps, are mediocre, low-quality, or low-effort and do not add value to the App Store. Repeated submissions of this kind may lead to removal from the Apple Developer Program.

---

## 中文要点

| 条款 | 苹果在说什么 | 典型拒审场景 |
|------|--------------|--------------|
| **(a) 多 Bundle ID** | 同一应用拆成多个包（如每城一个地图 App）属于垃圾应用；地域/球队/学校等变体应合并为一个 App，用 IAP 区分 | 批量马甲、同模板多包、仅换皮换名 |
| **(b) 与现有应用无区分** | 投机性地复制已有品类或热门 App，损害发现与质量 | 模板化工具/内容壳、功能与 UI 与商店大量同类无实质差异 |
| **(b) 饱和品类** | 约会、手电筒、音效、壁纸、简单计时、占卜等**已饱和**；新提交须**有意义的不同或改进**，否则不收；不更新/无用户可能被下架 | 低创新工具包、同质化图文/视频流 |
| **(b) 低质品类** | 喝酒游戏、Kama Sutra、放屁/打嗝等**低质低 effort**；反复提交可能导致**开发者账号移除** | 恶搞/无价值壳应用 |

---

## 对我方批量生产的映射

1. **(a) 直接命中多包策略**：cursor-ios-batch 本质是批量产出多个独立 Bundle ID；必须在**主题、功能、UI、代码结构**各层可区分，且批次/登记表内不扎堆——见 `A-Crush/cursor-ios-batch/docs/03-差异化与过审.md`、`4.3代码防关联策略.md`。
2. **(b) 饱和品类**：选题时避开或谨慎对待工具包文档中列出的 4.3 高风险主题（金钱、摄影、宠物、说唱、登山等）；主题生成规则倾向「多媒体 / 女生生活 / 社交」以降低截图与声明主题脱节。
3. **(b) 「meaningfully different」**：不是换配色即可；须有可演示的**创新 Tab / 独特交互 / 完整 A 面**，并通过 2.1 完整性、5.1 隐私、3.1.1 内购等并行约束。
4. **代码相似度**：苹果未在条文里写「二进制比对」，但审核实践与 43-analysis 均表明**模板同源**是 4.3 核心判据之一——代码防关联不是可选项。
5. **0630 实案（2026-07-01）**：6/22 后新产线 registry 新增 `monetizationHook` / `emptyStateTone` / `signatureFeature` 等字段，默认值池过窄导致同批 7 挂中 3 包同值——登记表层差异化失败即可触发 4.3，见 `0630-4.3复盘结论.md`。

---

## 关联文档

| 文档 | 位置 | 关系 |
|------|------|------|
| 4.3 代码防关联策略 | `A-Crush/cursor-ios-batch/docs/4.3代码防关联策略.md` | 代码/结构层应对 |
| 差异化与过审 | `A-Crush/cursor-ios-batch/docs/03-差异化与过审.md` | 产品/UI/登记层应对 |
| 风险与注意事项 | `A-Crush/cursor-ios-batch/docs/04-风险与注意事项.md` | 批次级风险清单 |
| 43-analysis 报告 | `A-Crush/cursor-ios-batch/43-analysis/{MMDD}/reports/` | 坏包/拒审结论索引 |
| **0630 批次复盘结论** | `2_领域/App-Store-审核风控/0630-4.3复盘结论.md` | 16 包挂 7 · 新产线 registry 字段撞车主因 |
| A 面研发 checklist | `2_领域/App-Store-审核风控/a面研发checklist/` | 上架前自检 |
| 项目功能对齐索引 | `3_资源/项目功能对齐索引.md` | 能力登记 |

---

## 修订记录

| 日期 | 说明 |
|------|------|
| 2026-07-01 | 首次登记 Apple 4.3 (a)(b) 官方原文 + 中文要点 + 批量生产映射 |
| 2026-07-01 | 关联 0630 批次复盘结论（`0630-4.3复盘结论.md`） |

## 导航
- 上级：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
