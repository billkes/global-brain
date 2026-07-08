# 副标题 A 面词批内去重 — pitfalls

> 全称格式 `Main - Word1 & Word2` 中 **Word1（A 面词）** 在单批次内不得扎堆。  
> 会话来源：[[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-副标题A面词批内去重-20260708]]

## 副标题 A 面词批内扎堆

| 项 | 说明 |
|----|------|
| **现象** | 多包全称首选均为 `Calm` / `Warm` 等同一 A 面词（如 3×Calm、2×Warm） |
| **根因** | 候选池 `#1` 被 LLM 偏好固定；`pick-theme` 总取 `[0]`；无批内 A 面词上限 |
| **修复** | `select_diverse` + `a_face_batch_limit`（= `diversity_cap(n, 10)`）；`task audit` 拦截 |
| **运维** | `task rename-row --name <App>` 自动前进到未占用 A 面词；勿手改后忘同步 ledger |
| **代码** | `name_rules.py` · `name_pool.py` · `task_pick_theme.py` · `task_audit.py` |

### 上限公式

```
limit = diversity_cap(batch_size, len(SUBTITLE_A_FACE_WORDS))
# 8 包 → 每 A 面词最多 1 次
```

### A 面词池（10）

`Calm` · `Glow` · `Soft` · `Warm` · `Bright` · `Mellow` · `Pure` · `Neat` · `Crisp` · `Fine`

（B 面词仍由主题语义决定，不在此去重范围。）

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 会话：[[1_项目/A-Crush/cursor-ios-batch/_sessions/_cross/cursor-ios-batch-副标题A面词批内去重-20260708]]
- 批次准备：[[2_领域/cursor-ios-batch-流水线/cursor-ios-batch-批次准备pick-theme-20260702]]
