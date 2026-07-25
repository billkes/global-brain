---
name: b-side-merge-checklist
description: >-
  B 面合包项目交付前的 13 步标准 check 流程编排技能。**前置：万法归一 run.sh Step 0–10 全部跑完后**再执行。
  专门补 Step 6/10 检不准的增量项（域名人工、ATT 链路、环境标记、加密后敏感字等），不重复流水线已自动修复项。
  按顺序检测 → 汇总 → 用户选编号 → 每项单独 commit。触发词：「B 面合包 check」「合包 checklist」「跑一遍 check」。
---

# B 面合包 Checklist (13 步)

## 前置假设（必读）

本 checklist **不是**万法归一流水线里的 Step 11，也**不替代** Step 6 / Step 10。

```
WanFaGuiYi run.sh  Step 0 → 10（合并 / 加密 / 混淆 / 终检）
        ↓
交付分支 _rename 或 _insert（Step 8 后代码已字符串加密）
        ↓
本 checklist（交付终检 + 按需修复 + 一项一 commit）
        ↓
产出 B 面合包索引 → 推 Codeup / 提审
```

**跑 checklist 时可默认已由流水线处理：**

| 流水线已做 | 来源 |
|-----------|------|
| ATS、版本 1.1.0、DWARF、Podfile 基础宏、内购库 3.2.1 | Step 6 |
| ATT **文案**（AI 生成）、OneLink **写入**（Excel） | Step 6 |
| xcodebuild 编译门禁 | Step 6 |
| PrivacyInfo **文件替换** | Step 5 |
| 方法打乱 / 字符串加密 / 代码混淆 | Step 7–9 |
| 终检分级 A/B/C、部分自动修、A 面内购 agent 扫描 | Step 10 |

**因此 checklist 的价值 = 增量检测**，不是把 Step 6 再跑一遍。

---

## 项目目录约定（AI 必须先识别）

| 占位 | 路径 | 用途 |
|------|------|------|
| `<根>` | `<.../a_side_packages>/<A面名>/` | 包目录顶层 |
| `<合并>` | `<根>/<A面名>/` | **当前工作目录**：A+B 合并后代码 |
| `<原A面>` | `<根>/_original_a_side/<A面名>/` | A 面**干净备份**，仅用于差异对比，**永不修改** |
| `<B面代码>` | `<合并>/ios/Runner/<A面名>/Core/`（**或**无 `Core/` 时即 `<合并>/ios/Runner/<A面名>/` 下各 role 目录） | B 面 OC/Swift（混淆后前缀因项目而异） |

**所有命令均默认相对路径基于 `<合并>` 目录。** 差异对比统一用 `<原A面>` 同路径文件，**不用 git 分支切换**。

**检查分支**：优先 `*_rename`，其次 `*_insert`（与 Step 10 一致）。

---

## 13 项：复核 vs 增量

| # | 项 | 类型 | 跑完 run 后 checklist 做什么 |
|---|-----|------|------------------------------|
| 1 | 权限配置 | 🎯 **增量** | diff 原 A 面权限；Debug 残留；宏↔plist 双向；App 名 |
| 2 | ATS | 🔁 复核 | 只读确认（Step 6 已修） |
| 3 | 版本号 | 🔁 复核 | 只读确认 1.1.0 |
| 4 | 生产域名 | 🎯 **增量** | git Step 4 基线 + `[PROD]` 注释 → **人工核对**（勿 rg https） |
| 5 | PrivacyInfo | 🎯 **增量** | Tracking 主域 vs #4；**diff 原 A 面 API 声明** |
| 6 | OneLink | 🎯 **增量** | 读 entitlements → **人工核对** Excel |
| 7 | 符号表 | 🔁 复核 | 只读确认 dwarf |
| 8 | 内购库 | 🔁 复核 | 只读确认 3.2.1 |
| 9 | 敏感字符 | 🎯 **增量** | **加密后明文区**扫描 + 官方 API 豁免 |
| 10 | ATT 弹窗 | 🎯 **增量** | **链路/切 root 顺序**（Step 6 只管文案） |
| 11 | 内购监听 | 🎯 **增量** | 静态链路分析；**禁止注入 marker**（Step 10 可能已注入） |
| 12 | 环境切换标记 | 🎯 **增量** | `[TEST]` 计数 + 19 项描述清单 |
| 13 | DEBUG 日志 | 🎯 **增量** | 找**真实切 A 面点**（常在 B 面 VC，非 AppDelegate） |

🎯 = 精力优先；🔁 = Step 6/10 已覆盖时快速过，异常再深查。

---

## 子技能索引

| # | 子技能 | 路径 |
|---|--------|------|
| 1 | 权限配置 | `01-权限配置/SKILL.md` |
| 2 | ATS 配置 | `02-ATS配置/SKILL.md` |
| 3 | 版本号 1.1.0 | `03-版本号/SKILL.md` |
| 4 | 生产域名 (app/h5/im/log) | `04-生产域名/SKILL.md` |
| 5 | PrivacyInfo Tracking Domains | `05-PrivacyInfo/SKILL.md` |
| 6 | OneLink Associated Domains | `06-OneLink/SKILL.md` |
| 7 | 关闭符号表 (DWARF) | `07-符号表/SKILL.md` |
| 8 | in_app_purchase 3.2.1 | `08-内购库版本/SKILL.md` |
| 9 | 敏感字符 | `09-敏感字符/SKILL.md` |
| 10 | ATT 弹窗 | `10-ATT权限弹窗/SKILL.md` |
| 11 | 内购监听时机 | `11-内购监听/SKILL.md` |
| 12 | 环境切换标记 | `12-环境切换标记/SKILL.md` |
| 13 | 切换 A 面 DEBUG 日志 | `13-切换A面DEBUG日志/SKILL.md` |

索引模版：`B面合包索引模版.md`  
流水线分工（run Step 6/10 vs 本 checklist）：`2_领域/cursor-ios-batch-流水线/WanFaGuiYi-合包流水线与checklist分工.md`

---

## 执行流程（AI 必须严格遵循）

### 阶段 0：读 Step 10 报告（必做）

在 `<根>` 或 `WanFaGuiYi/reports/final_check/` 找最近一次终检结论；若无报告，看 git 末条是否含 `Step 10` / `最终整体检查`。

| Step 10 等级 | checklist 策略 |
|--------------|----------------|
| **A 级·合格** | 轻量：🔁 项快速过；🎯 项全做（#4/#5/#6 仍须人工域名） |
| **B 级·待修复** | 全量 13 项；Step 10「可自动修正」且 checklist 也覆盖的，优先让用户重跑 Step 10 或 checklist 修复 |
| **C 级·需人工** | 全量 13 项；把 Step 10 `manual` 列表映射到 checklist # |

**Step 10 → checklist 映射（Step 10 已检 ≠ checklist 可跳过）：**

| Step 10 检查项 | checklist # | 备注 |
|----------------|-------------|------|
| 版本 / ATS / DWARF / IAP 版本 | 2/3/7/8 | 🔁 复核即可 |
| OneLink 是否存在 | 6 | Step 10 验写入；#6 仍须人工对 Excel |
| PrivacyInfo 格式 | 5 | Step 10 不 diff 原 A 面 API 类型 |
| 权限文案 App 名 | 1 | 不 diff 原 A 面全量权限 |
| A 面内购 agent + marker 注入 | 11 | checklist **不注入**，只静态分析 |
| （无）生产域名业务正确性 | 4 | 必人工 |
| （无）ATT 切 root 顺序 | 10 | 必查 |
| （无）环境标记 19 项 | 12 | 必查 |
| （无）切 A 面 DEBUG 位置 | 13 | 必查 |

### 阶段 A：检测

按 1 → 13 顺序执行每个子技能的「检测」部分。**只检测，不修复。**

- 🔁 项：异常才展开；默认一行 ✅
- 🎯 项：完整执行子技能检测
- #4 / #5 / #6：固定格式输出域名，⏳ 待用户 check

### 阶段 B：汇总结果

```
| # | 项目 | 类型 | 状态 |
|---|------|------|------|
| 1 | 权限配置 | 增量 | ✅/⚠️/❌/⏳ |
| 2 | ATS | 复核 | ✅/❌ |
| ... | ... | ... | ... |
| 13 | 切换 A 面 DEBUG 日志 | 增量 | ✅/❌ |
```

附一行：`Step 10 等级：<A/B/C/未知>`

紧接：**「请告诉我要修复哪几项（编号，逗号或空格分隔）。」**

### 阶段 C：修复（用户每选一项执行一次）

1. `git -C <根> status --porcelain` 非空 → 中止，提示先 commit/stash
2. 读对应子技能「修复」并执行
3. **单项单独 commit**（用子技能提交信息模板）
4. 汇报：`✅ #N 已修复并提交：<hash>`

### 阶段 D：归档（全部完成后）

按 `B面合包索引模版.md` 写入 `1_项目/A-Crush/cursor-ios-batch/合包索引/{项目}-B面合包索引.md`（日期 + 13 步表 + 域名 + 修复 commit + 踩坑）。

---

## 真机最小集（#10 / #11 通过后建议）

1. 删 App 重装（或重置「跟踪」权限）
2. 走登录/策略成功 → 确认 ATT 弹窗
3. 审核包进 A 面 → Debug 构建看 `进入A面了id=`
4. 进 Coin Store → 确认内购监听不抢 B 面（A/B 互斥场景）

---

## 回复风格约束

- 最简：表格 + 命令 + 一句结论
- **绝不擅自改内购业务代码**（#11）；**不注入 marker print**（那是 Step 10 行为）
- **不擅自重命名敏感字符**（#9 只报告）
- 扫描排除：`_original_a_side/`、`Pods/`、`build/`、`DerivedData/`、`Flutter/ephemeral/`
- Step 8 后：**勿全仓 rg `https://` / 敏感字**，见 #4 Step 2b、#9 加密后模式

---

## 启动模板

```
前置：万法归一 Step 0–10 已完成？
目标：<根>  分支：<交付分支>
Step 10 等级：<A/B/C/未知>
是否开始 13 步检测？(y/n)
```

确认后：阶段 0 → A → B。

## Obsidian 子技能链

- [[2_领域/App-Store-审核风控/b面合并checklist/01-权限配置/SKILL|1. 权限配置]]
- [[2_领域/App-Store-审核风控/b面合并checklist/02-ATS配置/SKILL|2. ATS配置]]
- [[2_领域/App-Store-审核风控/b面合并checklist/03-版本号/SKILL|3. 版本号]]
- [[2_领域/App-Store-审核风控/b面合并checklist/04-生产域名/SKILL|4. 生产域名]]
- [[2_领域/App-Store-审核风控/b面合并checklist/05-PrivacyInfo/SKILL|5. PrivacyInfo]]
- [[2_领域/App-Store-审核风控/b面合并checklist/06-OneLink/SKILL|6. OneLink]]
- [[2_领域/App-Store-审核风控/b面合并checklist/07-符号表/SKILL|7. 符号表]]
- [[2_领域/App-Store-审核风控/b面合并checklist/08-内购库版本/SKILL|8. 内购库版本]]
- [[2_领域/App-Store-审核风控/b面合并checklist/09-敏感字符/SKILL|9. 敏感字符]]
- [[2_领域/App-Store-审核风控/b面合并checklist/10-ATT权限弹窗/SKILL|10. ATT权限弹窗]]
- [[2_领域/App-Store-审核风控/b面合并checklist/11-内购监听/SKILL|11. 内购监听]]
- [[2_领域/App-Store-审核风控/b面合并checklist/12-环境切换标记/SKILL|12. 环境切换标记]]
- [[2_领域/App-Store-审核风控/b面合并checklist/13-切换A面DEBUG日志/SKILL|13. 切换A面DEBUG日志]]
- 索引模版：[[2_领域/App-Store-审核风控/b面合并checklist/B面合包索引模版]]
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]

## 导航
- 主题：[[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]
