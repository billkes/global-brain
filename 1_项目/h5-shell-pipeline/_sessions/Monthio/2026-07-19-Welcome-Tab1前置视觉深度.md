# Monthio · Welcome / Tab1 前置视觉深度约束

## 结论

Welcome / Tab1「草率无创意」的主因不是 `pages/*.md` 缺失，而是 Agent **路径索引优先、规范后读**：规范已写 Scene Brief，但实现仍落到合规骨架。已改为**前置自然语言硬规则**驱动，gate 不加重。

## 改动落点

| 层 | 文件 | 作用 |
|----|------|------|
| Prompt 最前 | `prompts/h5_shell/phase_h5_implementer.txt` | `### Visual Depth — Welcome + Tab1` 在 Required Reading **之前** |
| 索引最前 | `scripts/batch/agent_spec_index.py` | h5 阶段 `agent-spec-index.md` 顶部内联 Scene Brief |
| 摘要抽取 | `scripts/batch/h5_page_prompts.py` | 从 welcome/hub.md 抽硬约束（优先 Hard constraints / Required / Avoid） |
| 生成规范 | `scripts/batch/page_scene_spec.py` + `skill_pages.py` | 新包 pages 文案含 hero 密度、空态骨架、禁止 Welcome to X |
| 清单 | `docs/H5壳H5实现检查清单.md` | 新增「Welcome + Tab1 视觉深度」节 |

## 刻意不做

- **不加重** `welcome_canon.py` gate 做「炫酷度」后置拒收（避免修→拒→再修）
- 现有 Monthio Vue 未重写；需重跑 `agent.h5` 或手改 UI 才见画面变化

## 验证

- 相关单测通过（page scaffold / prompt templates / skill pages）
- Monthio `skill-input/agent-spec-index.md` 已刷新为带 Front-loaded 段

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Monthio]]
- 会话总览：[[Monthio/h5-shell-pipeline-Monthio-PlanGate与H5视觉前置-20260719]]
