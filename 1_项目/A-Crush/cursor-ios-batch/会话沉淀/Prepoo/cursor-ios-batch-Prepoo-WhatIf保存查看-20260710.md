# Prepoo · What-If Simulator 保存后查看与恢复

> 日期：2026-07-10  
> 工作区：`/Users/ios-dev/Desktop/Prepoo`  
> 触发：Calm & List Step 26 测试问答 → 发现 Save Scenario 无 UI 可读 → 补充实现 → `/Prepoo/hukess-end`

## 背景

用户在走 **Budget → What-If Simulator → 拖 Supplies 滑块 → Save Scenario** 测试流时，询问保存后如何查看数据。代码审查发现：**Save 只写 `localStorage`，App 内无读取/展示/恢复逻辑**，JSON 导出亦未纳入。

## 一、改前行为（问答结论）

| 项 | 状态 |
|----|------|
| 存储 | `localStorage.setItem('prepoo_last_whatif', JSON.stringify(payload))` |
| payload | `{ savedAt, cuts, totalSavings }` |
| UI 反馈 | 绿色文案 `Scenario saved on this device.` |
| 再次进入页 | 滑块归零，**不恢复** |
| 查看方式 | 仅 DevTools → Application → Local Storage |
| JSON Export | **不含** What-If 场景 |
| Clear All Data | **未清除** what-if key |

**根因**：Save 为 credits 扣费动作（`whatIfSave` gate，前 3 次免费），但持久化后无消费端。

## 二、已实现

### 1. 数据层 `h5/src/services/whatIf.ts`

| 函数 | 作用 |
|------|------|
| `getSavedWhatIfScenario()` | 读 localStorage，normalize cuts |
| `saveWhatIfScenario(cuts, totalSavings)` | 写入并返回 `WhatIfScenario` |
| `clearWhatIfScenario()` | 删除 key |
| `restoreWhatIfScenario(scenario)` | 导入时原样写回（不改 savedAt） |
| `applyScenarioCuts(target, scenario, limits?)` | 恢复滑块，按 envelope limit clamp |
| `cutsMatchSaved(cuts, scenario)` | 判断当前滑块是否与已保存一致 |

常量：`WHATIF_KEY = 'prepoo_last_whatif'`（`utils/constants.ts`）  
类型：`WhatIfScenario`（`types/index.ts`）

### 2. UI `SimulatorView.vue`

- 顶部 **Saved scenario** 卡片：保存日期、各类别 cut 明细、总 savings
- **onMounted**：自动 `applyScenarioCuts` 恢复滑块
- **Load saved**：滑块被改动后与保存不一致时出现，一键还原
- **Clear saved**：清除 localStorage + 滑块归零
- Save 成功后更新 `savedScenario` ref（卡片即时刷新）

### 3. 导入导出 / 清数据

- `exportAllData`：有保存场景时写入 `whatIfScenario` 字段
- `importAllData`：`restoreWhatIfScenario` 或 `clearWhatIfScenario`
- `exportSchema.ts`：可选 `whatIfScenario` 解析（cuts 缺字段默认 0）
- `clearAllData`：调用 `clearWhatIfScenario()`

## 关键文件

```
Prepoo/h5/src/types/index.ts              # WhatIfScenario
Prepoo/h5/src/utils/constants.ts          # WHATIF_KEY
Prepoo/h5/src/services/whatIf.ts          # 新增
Prepoo/h5/src/views/budget/SimulatorView.vue
Prepoo/h5/src/services/storage.ts         # export/import/clear
Prepoo/h5/src/utils/exportSchema.ts       # whatIfScenario 可选字段
```

## 测试要点（Step 26 延伸）

1. 拖 Supplies → Save → 见绿色提示 + Saved scenario 卡片
2. 返回 Budget 再进 Simulator → 卡片仍在、滑块保持
3. 改滑块 → **Load saved** 出现并可还原
4. **Clear saved** → 卡片消失、滑块归零
5. Export JSON → 含 `whatIfScenario`；Import 后场景可恢复

## 未做

- [ ] 多场景历史列表（当前仅保留 **last** 一条）
- [ ] Budget Home 入口展示「已保存 What-If」摘要
- [ ] Calm & List Step 26 文档更新「保存后可查看卡片」

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Prepoo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
