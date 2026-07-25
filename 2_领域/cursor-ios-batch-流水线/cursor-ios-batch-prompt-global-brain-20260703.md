# cursor-ios-batch Agent prompt × 第二大脑（2026-07-03）

## 变更

- 新增 `prompts/flutter/_global_brain_block.txt`，由 `PromptBuilder.global_brain_block()` 注入 **PM / UI / Programmer / Tester / Programmer-fix** 五个 Agent prompt 首部。
- 铁则：**办事前**读 `/Users/ios-dev/Desktop/projects/global-brain` 全部 `.md`（按目录优先级）；**办完后**必须回写 `1_项目/A-Crush/cursor-ios-batch/合包索引/`（无新增也写 `无新增结论` 占位）。
- `phase_programmer.txt` 删除与大脑重复的 A-side 陷阱、375pt、Icons、Image.asset、pubspec icon 长段；改引用大脑文档。
- PM/UI prompt 删除 `[CRITICAL ISOLATION RULE]` 重复段，隔离改由大脑 `Cursor-Agent上下文隔离.md` 承担。

## 维护原则

- 跨项目规则只维护大脑 `.md`；prompt 只保留 **本包 CSV 维度块 + 工作区必读 + 产出清单**。
- 新增陷阱 → 写大脑，不要抄进 prompt。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
