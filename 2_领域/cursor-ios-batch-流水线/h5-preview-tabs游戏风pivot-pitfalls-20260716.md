# h5-shell-pipeline — preview.tabs 游戏风 pivot pitfalls（2026-07-16）

## 适用

`preview.tabs`（步骤 8）产出后用户不满意「像 SaaS / 学术风」；包内有高保真 `*玩法快速验证预览.html` 或 `*完整设计方案.md`（Claymorphic Game UI）。

## 现象

- Agent 按 `skill.adapt` MASTER 生成 `_preview/*-tabs-preview.html` → 冷色 / 几何字体 / 薄边框
- 与产品原型（暖色、Fredoka、3D 压感、角色 rig）严重偏离
- `design-tokens.*` 仍留 skill.tokens 步 navy，与 `preview-approved-colors.json` 漂移

## 修复（Letioo + Meowio 已验证）

| 环节 | 动作 |
|------|------|
| HTML | 重写 `{slug}-tabs-preview.html`：抄原型布局 + 强化 HUD（厚边框、金币条、粒子） |
| canonical | 更新 `preview-canonical.md` §Colors/Typography/DOM Class Contract |
| 流水线 | `sync_preview_colors_after_tabs` → `preview-approved-colors.json` |
| brief | `impl-ui-input.md` §previewTabsLock、`ambient-canvas-brief`、`design-brief`、`css-motion-brief` |
| token | 手动同步 `design-tokens.css/json` + `token-impl-block.md` 至 canonical light 色 |

## 防复发

- p8 prompt 已要求读 workspace `*设计方案*.md`；**有玩法预览 HTML 时优先于 MASTER**
- 游戏包禁仅改色不改布局；须含产品 hero（猫 rig / 玻璃杯 / 等）
- p8 完成后跑 `verify_preview_tabs_outputs`；build.agent 前确认 token 无 navy 残留

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- 机制：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-preview-tabs与fidelity-gate-20260714]]
- 案例：[[1_项目/h5-shell-pipeline/_sessions/Meowio/h5-shell-pipeline-Meowio-preview.tabs游戏风与p8同步-20260716]]
