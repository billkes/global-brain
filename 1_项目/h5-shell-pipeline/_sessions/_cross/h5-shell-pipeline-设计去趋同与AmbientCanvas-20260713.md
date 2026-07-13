# h5-shell-pipeline — 设计去趋同与 Ambient Canvas（2026-07-13）

## 背景

batch TEST-0714 双包对比（Buildioo / Prompio）重跑 skill 1–4 后，两包 UI token 仍趋同 SaaS；Tab1 临时 HTML 预览背景偏空。需流水线级修复查询/选型，并把主题背景规范写入 step 5+。

## 现象

| 问题 | 根因 |
|------|------|
| 两包都像 SaaS | uupm 默认 query 偏泛；c1–c3 仅 dial 差异，色板/字体/pattern 同源 |
| 预览背景空 | step 1–4 只产出 token，无页面级 ambient-canvas / heroVisualMotif 落地规范 |
| 查询 AI 味 | 长 `Theme:` 文案检索 → Enterprise SaaS / Feature-Rich Showcase |

## 决策与落地

### 1. 设计去趋同（`design_diversity.py`）

- `theme_search_query_from_row()`：CSV 赛道/场景/特色 → 英文 scene hint（如 back-to-school / teleprompter）
- `diversify_candidates()`：对 color / typography / style / landing **分域再搜**，c1–c3 打散
- `visual_fingerprint()` + `h5-design-combo-ledger.json`：批内视觉指纹登记
- `skill_adapt.pick_candidate()`：碰撞分 72% 权重看指纹；兄弟重叠 ≥0.55 硬跳过 c1
- `skill_context`：`searchQuery` + `sameBatchVisualFingerprints` + `mustDiffer` 扩展

### 2. Ambient Canvas（`ambient_canvas.py`）

- `skill.adapt` 产出 `ambient-canvas-brief.md` + `impl-ui-input.md` 内 `ambientCanvas` seed
- Plan Gate：`视觉蓝图.md` 强制 §Ambient Canvas；`本包视觉锁.json` 强制 `ambientCanvas`
- Prompt：`phase_pm_ui_plan` / `phase_h5_shell_block` / `phase_h5_implementer` + `AMBIENT_CANVAS_BLOCK`
- 包级 motif：Buildioo `predictive_analytics`；Prompio `horizontal_journey`

### 3. 临时预览（非正式产物）

- `output/Buildioo-Swift/_quick-test-tab1.html`
- `output/Prompio-Swift/_quick-test-tab1.html`

### 4. H5 响应式澄清

- **非** sm/md/lg 断点响应式；锚点 **375pt + safe-area + flex/scroll/Wrap**，全屏 WKWebView。

## 选型结果（skill.adapt 后）

| 包 | 候选 | Style | Primary | Font | Pattern |
|----|------|-------|---------|------|---------|
| Buildioo | c3 | Predictive Analytics | #EC4899 | Fredoka | Hero + Features + CTA |
| Prompio | c2 | Inclusive Design | #0D9488 | Baloo 2 | Horizontal Scroll Journey |

## Git 提交（4 次）

1. `3e5a6d9` feat(design): 场景化查询与视觉指纹批内去重
2. `19db15e` feat(ambient): Ambient Canvas 规范接入 skill.adapt 与 Plan Gate
3. `2ca52a3` feat(prompts): 补全 H5 build.agent 模板并强制 Ambient Canvas
4. `5cbfc8b` chore(batch): 新增 Prompio 测试任务并更新批次台账

## 验证

```bash
pytest scripts/batch/tests/test_design_diversity.py scripts/batch/tests/test_ambient_canvas.py -q
./run.sh --name Buildioo   # 从 build.agent 续跑
```

## 后续

- step 5 `build.agent` 按 brief 写 `视觉蓝图 §Ambient Canvas` 与 `entry.htm` 的 `u-{prefix}-ambient`
- CSV 场景列保持具体，避免 query 回落 SaaS

## 导航

- [[../索引-流水线]]
- [[../索引-Buildioo]]
- [[../索引-Prompio]]
- [[2_领域/cursor-ios-batch-流水线/h5-design-anti-saas与ambient-canvas-pitfalls-20260713]]
