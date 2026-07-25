# cursor-ios-batch：Selection 兼容补丁 + h5_monolith 硬校验修复（20260708）

> 续接 [[cursor-ios-batch-selection-gate-20260708]] 跑批验证；修复 Naiioo/Stoioo Gate 崩溃与 Stoioo H5 Implementer 误杀。

## 背景

| 包 | 现象 | 阶段 |
|----|------|------|
| Naiioo | `baselineReference` 为字符串 → `selection_gate` / `cursor_rules` `AttributeError` | Plan Gate / Programmer 重试 |
| Stoioo | Plan ✅ · Shell Programmer ✅ · H5 agent 自称完成但 **硬校验 FAIL**（缺 `*_render.js`） | Programmer |

登记均为 `h5_monolith` + `functional-render`，Legal/overlay/router 内联于 `{prefix}_entry.htm`。

## 修复 1：Selection Gate + cursor_rules 字符串兼容

**提交**：`e5dc47d` — `fix(batch): Selection Gate 兼容字符串 baseline 与 componentSelection`

| 文件 | 改动 |
|------|------|
| `component_kit_index.py` | `resolve_baseline_reference()` · `parse_lock_component_entry()` · Overrides 表头 |
| `selection_gate.py` · `pipeline_gates.py` | 统一走 `resolve_baseline_reference()` |
| `cursor_rules.py` | `_component_kit_body` / `_component_selection_lines` 不再对 string 调 `.get()` |

**典型登记格式**：

```json
"baselineReference": "data/static/component_kit/baseline.md#h5",
"componentSelection": ["primitives/button", "baseline_h5", ...]
```

## 修复 2：h5_monolith Legal/overlay 硬校验

**提交**：`3b01791` — `fix(batch): h5_monolith Legal/overlay 硬校验改读 entry.htm`

**根因**：`verify_h5_legal_ui()` / `verify_h5_overlay_stack()` 仅查 `{prefix}_panels/{prefix}_render.js` + `{prefix}_core.js`，与 `h5VaultPattern=h5_monolith` 定义冲突。

**方案 A（已落地）**：

| 新增 helper（`h5_legal_ui.py`） | 行为 |
|--------------------------------|------|
| `resolve_vault_js_text()` | 优先 `*_render.js`；monolith 回退 `bundleEntryPath` |
| `resolve_vault_css_text()` | 优先 `*_baseline.css`；monolith 回退内联 `<style>` |
| `is_h5_monolith()` | 读 `h5VaultPattern` |

`h5_overlay_stack.py`：monolith 时 render/core 同源；扩展 overlay 路由检测支持 `if(path==='/legal')`（functional-render）。

`welcome_canon.py`：`_render_js_text` / `_baseline_css_text` 同步改用上述 helper。

**Stoioo 复验**：`verify_h5_legal_ui` / `verify_h5_overlay_stack` → `[]`。

## 跑批状态（0708）

| 包 | `.build-state` 快照 | 下一步 |
|----|---------------------|--------|
| Naiioo | `phase_programmer: done` · `phase_h5_agent: done` · `phase_auditor: running` | 等 Auditor 完成或 `./run.sh` 续跑 |
| Stoioo | `phase_programmer: failed`（H5 verify） | 修校验后 `./run.sh` 断点续跑 Programmer |

**提交**：`2a32775` — registry 登记 Naiioo/Stoioo 批次记录。

## 测试

- `test_h5_legal_ui` · `test_h5_overlay_stack`：各 +1 monolith fixture，11 passed
- Selection Gate 相关：`test_component_kit_index` · `test_pipeline_gates`（前序会话 23 passed）

## 关联 commit（本分支 billkes/release/2.0.0）

1. `e5dc47d` Selection 字符串兼容
2. `3b01791` h5_monolith 硬校验
3. `2a32775` registry 跑批记录

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-流水线]]
- [[2_领域/cursor-ios-batch-流水线/h5-monolith-hard-verify-pitfalls-20260708]]
- [[2_领域/cursor-ios-batch-流水线/selection-plan-gate-规范-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/_cross/cursor-ios-batch-selection-gate-20260708]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Naiioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
