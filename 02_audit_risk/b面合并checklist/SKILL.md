---
name: b-side-merge-checklist
description: >-
  B 面合包项目交付前的 13 步标准 check 流程编排技能。按顺序对一个合包项目执行 13 项检查，
  列出结果让用户选择需要修复的项，每项修复前确认仓库干净，修复后单独 commit。
  当用户提到「B 面合包 check」「合包 checklist」「合并交付检查」「跑一遍 check 步骤」时使用。
---

# B 面合包 Checklist (13 步)

## 项目目录约定（AI 必须先识别）

| 占位 | 路径 | 用途 |
|------|------|------|
| `<根>` | `<.../a_side_packages>/<A面名>/` | 包目录顶层 |
| `<合并>` | `<根>/<A面名>/` | **当前工作目录**：A+B 合并后代码 |
| `<原A面>` | `<根>/_original_a_side/<A面名>/` | A 面**干净备份**，仅用于差异对比，**永不修改** |
| `<B面代码>` | `<合并>/ios/Runner/<A面名>/Core/`（**或**无 `Core/` 时即 `<合并>/ios/Runner/<A面名>/` 下各 role 目录） | B 面合并进来的 OC/Swift 代码（混淆后多以 `Foaimoi*`/`Sekei*`/`QeniwQe*` 等前缀命名） |

**示例**（Famioy）：
- `<合并>` = `WanFaGuiYi/a_side_packages/Famioy/Famioy/`
- `<原A面>` = `WanFaGuiYi/a_side_packages/Famioy/_original_a_side/Famioy/`
- `<B面代码>` = `WanFaGuiYi/a_side_packages/Famioy/Famioy/ios/Runner/Famioy/Core/`

**所有命令均默认相对路径基于 `<合并>` 目录。** 差异对比统一用 `<原A面>` 同路径文件，**不用 git 分支切换**。

---

## 子技能索引

按顺序执行，每个子技能均含**检测 / 修复 / 提交信息**三段。详情读对应 `SKILL.md`。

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

---

## 执行流程（AI 必须严格遵循）

### 阶段 A：检测

按 1 → 13 顺序依次执行每个子技能的「检测」部分。**只检测，不修复**。

> Step 4 / 5 / 6 需要把截取到的域名按子技能里的固定格式输出，等用户人工 check。

### 阶段 B：汇总结果

输出一张结果表，**不要长篇解释**：

```
| # | 项目 | 状态 |
|---|------|------|
| 1 | 权限配置 | ✅/⚠️/❌/⏳待用户 check |
| 2 | ATS | ✅/❌ |
| ... | ... | ... |
| 13 | 切换 A 面 DEBUG 日志 | ✅/❌ |
```

紧接一句话：**"请告诉我要修复哪几项（输入编号，多项用逗号或空格）。"**

### 阶段 C：修复（用户每选一项执行一次）

对用户选中的每一项，**顺序处理**：

1. **检查仓库干净**：
   ```bash
   git -C <项目> status --porcelain
   ```
   非空 → 中止本项修复，告知用户："仓库有未提交变更，请先 commit/stash，再继续修复 #N"。
2. **读对应子技能 SKILL.md 的「修复」**，执行步骤。
3. **commit**：用该子技能「提交信息」段的模板，必要时按本次实际情况填空：
   ```bash
   git -C <项目> add <改动文件>
   git -C <项目> commit -m "<子技能 commit message>"
   ```
4. 一句话汇报：`✅ #N <项目> 已修复并提交：<commit hash>`。
5. 处理下一项。

**严禁一次 commit 多项修复。** 每项独立 commit，便于回滚审查。

---

## 回复风格约束

- **最简**：表格、命令、一句话结论；不写说明性段落、不解释背景。
- **不长篇大论**：每个阶段输出 ≤ 必要表格 + 一句下一步指令。
- **绝不擅自修改内购代码**（见 `11-内购监听/SKILL.md`）；不擅自重命名敏感字符（见 `09-敏感字符/SKILL.md`）；**官方 SDK/API 符号豁免，勿绕检**。
- **扫描时主动排除**：`_original_a_side/`、`Pods/`、`build/`、`DerivedData/`、`Flutter/ephemeral/`。
- **A 面差异对比**用 `<原A面>` 目录的同路径文件，**不要切换 git 分支**。

---

## 启动模板

用户说「跑一遍 check」/「check 这个项目」/「合包 checklist」时，先用一句话确认目标：

```
目标项目：<路径>
是否开始 13 步检测？(y/n)
```

确认后进入阶段 A。
