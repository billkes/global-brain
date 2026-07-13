# h5-shell-pipeline — 设计去 SaaS 趋同与 Ambient Canvas pitfalls（2026-07-13）

## 适用

`h5-shell-pipeline` skill.design / skill.adapt / build.agent（step 1–5+）；uupm `ui-ux-pro-max` 查询选型。

## 现象 1：同批多包视觉像同一套 SaaS

**根因**

- uupm 查询用长 `Theme:` 或泛化 `mobile app` → 命中 Enterprise SaaS / Feature-Rich Showcase
- `candidates.json` 三候选仅 dial 不同，primary/heading/pattern 相同
- `skill.adapt` 默认取 c1，无批内视觉指纹硬避让

**修复（已实现）**

| 环节 | 机制 |
|------|------|
| prepare.context | `product.searchQuery` = `theme_search_query_from_row()`（英文场景 hint） |
| skill.design | `diversify_candidates()` 分域 color/typography/style/landing 打散 c1–c3 |
| skill.adapt | `collision_score` 72% 视觉指纹；兄弟 overlap ≥0.55 跳过 c1 |
| 台账 | `data/registry/h5-design-combo-ledger.json` 登记 fingerprint |

**防复发**

- CSV `赛道/受众/核心场景/本地功能` 填具体；hint 表见 `design_diversity._SCENE_KEYWORD_HINTS`
- 同批先跑齐 skill.adapt，再跑下一包
- 查 `candidates.json`：三候选 primary/heading 应已分化

## 现象 2：H5 背景空、卡片盖住整屏

**根因**

- step 1–4 只锁色板/字体/pattern token，无 **ambient-canvas** 页面规范
- Agent 默认 `--bg` 纯色 + 不透明白卡片 → 典型 AI/SaaS 空底

**修复（已实现）**

- `skill.adapt` → `ambient-canvas-brief.md`（motif + layer stack + scene 表 + CSS token）
- `视觉蓝图.md` 强制 §Ambient Canvas Canon（Plan Gate）
- `entry.htm` 强制 `u-{prefix}-ambient`（`aria-hidden`、z-index:0、semi-opaque 卡片）
- 厂包参考：`data/static/templates/oc_shell/.../{{PREFIX}}_entry.htm`

**motif 映射（自动）**

| 关键词 | motifKey |
|--------|----------|
| predictive / forecast / analytics | `predictive_analytics` |
| horizontal scroll / journey / chapter | `horizontal_journey` |
| inclusive / accessible / wcag | `inclusive_wash` |
| gaming / hud / cyber | `hud_grid` |

## 现象 3：误以为 H5 要做桌面响应式

**结论**

- H5 壳包 = **iOS WebView 移动端适配**（375pt 基准 + safe-area + scroll/Wrap）
- **无** sm/md/lg 断点；更宽 iPhone 靠留白/拉伸，非双栏布局

## 查询避 AI 味 checklist

1. `skill-input/context.json` → `searchQuery` 含英文场景词（非纯中文 Theme  blob）
2. `anti-collision-context.json` → 含兄弟包 theme + `sameBatchVisualFingerprints`
3. `selected-candidate.json` → style/pattern 与兄弟包不同类
4. step 5 读 MASTER §Anti-Patterns，禁止自造通用 UX 规则

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-设计去趋同与AmbientCanvas-20260713]]
