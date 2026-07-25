# WanFaGuiYi 合包流水线 vs B 面 checklist 分工

> 项目根：`/Users/ios-dev/Desktop/projects/WanFaGuiYi/`  
> 交互入口：`run.sh` → `core/cli.py`  
> 交付终检：`2_领域/App-Store-审核风控/b面合并checklist/`（**13 步，run Step 0–10 完成后才跑**）

---

## 1. 流水线位置

```
run.sh  Step 0  代码拉取与分支
        Step 1  代码合并（A+B）
        Step 2  资源加密
        Step 3  可投放资料替换
        Step 4  包信息替换（域名/token/包名，git 基线明文）
        Step 5  隐私文件替换（PrivacyInfo.xcprivacy）
        Step 6  功能检查（自动修 + xcodebuild 门禁 + push）
        Step 7  方法打乱
        Step 8  字符串加密
        Step 9  代码混淆
        Step 10 最终整体检查（A/B/C 分级 + 部分自动修 + IAP agent）
        ↓
        交付分支 *_rename / *_insert
        ↓
B 面 checklist 13 步（增量终检 + 一项一 commit + B面合包索引）
```

**铁则：** checklist 不是 Step 11，不替代 Step 6/10；专门补 **加密后 + 人工语义** 盲点。

---

## 2. Step 6 vs Step 10 vs checklist

| 能力 | Step 6 | Step 10 | checklist |
|------|--------|---------|-----------|
| ATS / 版本 1.1.0 / DWARF | 自动修 + commit | 复核 + 可再修 | 🔁 只读确认 |
| ATT **文案** + Podfile 宏 | AI 生成 | 不查链路 | 🎯 #10 查切 root 顺序 |
| OneLink | Excel → 写入 entitlements | 验是否存在 | 🎯 #6 人工对 Excel |
| PrivacyInfo | Step 5 整文件替换 | 验格式 | 🎯 #5 diff 原 A 面 API 类型 |
| 生产域名 | Step 4 写入 | **不检**（Step 8 后 rg 无效） | 🎯 #4 git 基线 + 人工 |
| 敏感字符 | 不检 | **已移除**全仓扫描 | 🎯 #9 明文区 + 注释 |
| 内购监听 | 不检 | agent + 可注入 marker | 🎯 #11 静态分析，**禁止注入** |
| 环境 `[TEST]` | 不检 | 不检 | 🎯 #12 |
| DEBUG 切 A 面日志 | 设 SWIFT_ACTIVE_COMPILATION | 不检位置 | 🎯 #13 |
| xcodebuild / Logo Alpha / 图片 1M | Step 6 / Step 10 | ✅ | **不归 checklist** |
| 占位 Bundle ID `test.duckegg.ios` | Step 6 为编译 | Step 10 验 | 上架包名看 #12 `[PROD] 包名` |

---

## 3. Step 10 等级 → checklist 策略

| Step 10 | checklist |
|---------|-----------|
| A 级 | 🔁 快速过；🎯 全做（#4/#5/#6 仍须人工域名） |
| B 级 | 全量 13；与 Step 10「可自动修正」项去重 |
| C 级 | 全量 13；Step 10 `manual` 映射到 checklist # |

报告路径：`WanFaGuiYi/reports/final_check/{时间戳}/` 或 git 末条 `Step 10`。

---

## 4. 加密后检测策略（Step 8 之后）

| 检查 | 做法 |
|------|------|
| 生产 URL | `git show <Step4>:.../KoAppEnv.m` 或 `[PROD]` 注释 + 人工 |
| 敏感字 | plist / entitlements / xcprivacy / `[TEST]` 注释 / `lib/` 明文 |
| 勿做 | 对 `<B面代码>` 全量 rg `https://` 或 `review` 并判 ❌ |

---

## 5. 与 run.sh 菜单其他项

| 菜单 | 关系 |
|------|------|
| [11] 切换环境 | 操作 `switch_env.sh`；checklist #12 验 `[TEST]` 标记完整 |
| [6] 校验配置 | 任务台账，非 B 面 13 步 |
| [8] 检查环境 | Python venv / 工具链，非合包终检 |

---

## 6. 归档要求

每包 checklist 完成后写：`1_项目/A-Crush/cursor-ios-batch/合包索引/{项目}-B面合包索引.md`（模版 `2_领域/App-Store-审核风控/b面合并checklist/B面合包索引模版.md`）。

---

## 关联

- checklist 主索引：`2_领域/App-Store-审核风控/b面合并checklist/SKILL.md`
- Step 6 实现：`WanFaGuiYi/core/steps/step6_check.py`
- Step 10 实现：`WanFaGuiYi/core/steps/step10_final_check.py`
- Treloo 实案：`1_项目/A-Crush/cursor-ios-batch/合包索引/Treloo-20260701-B面合包索引.md`
- Petloo 实案：`1_项目/A-Crush/cursor-ios-batch/合包索引/Petloo-20260701-B面合包索引.md`
- Braoio 实案：`1_项目/A-Crush/cursor-ios-batch/合包索引/Braoio-20260701-B面合包索引.md`
- Runioy 实案：`1_项目/A-Crush/cursor-ios-batch/合包索引/Runioy-20260702-B面合包索引.md`
- Inkloo 实案：`1_项目/A-Crush/cursor-ios-batch/合包索引/Inkloo-20260702-B面合包索引.md`
- 对话沉淀：`1_项目/A-Crush/cursor-ios-batch/合包索引/WanFaGuiYi-B面checklist对话沉淀-20260701.md`

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
