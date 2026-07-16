# h5-shell-pipeline · Meowio preview.tabs 游戏风改造与 p8 产出同步

> 2026-07-16 · batch TEST-0714 · 步骤 8 `preview.tabs` · 活跃包 Meowio（虚拟猫咪 Meow Adventure）

## 背景

用户对 Meowio `_preview` 第 8 步预览不满意，要求整体偏**游戏风格**（UI / 布局 / 视觉），猫相关 UI 参考并超越 `「虚拟猫咪」—— 玩法快速验证预览.html`（v2.3.0 高保真原型）。同会话前期已完成 Letioo 同类游戏风 pivot，本笔记以 Meowio 落盘为主。

## 诉求

1. 从海军蓝 + Outfit 学术风 → 暖橘粘土游戏 UI（`#FF7E36` / `#FCF8F2`）
2. 5 Tab（Sanctuary / Studio / Journal / Store / Profile）× Light/Dark
3. 完整 SVG 猫咪 rig（抄并超越玩法快速验证预览）
4. 按流水线 p8 规范补齐官方三件套 + 下游 brief/token 同步

## 已完成

### p8 官方三件套（`verify_preview_tabs_outputs` ✅）

| 产物 | 路径 |
|------|------|
| Tab 预览 HTML | `_preview/meowio-tabs-preview.html`（~80KB，5 Tab × 双主题） |
| 机器可读规范 | `_preview/preview-canonical.md` |
| 主题色真源 | `skill-adapt/preview-approved-colors.json`（流水线 `sync_preview_colors_after_tabs` 自动写） |

### 视觉 pivot 要点

| 维度 | 前 | 后 |
|------|----|----|
| 字体 | Outfit | Fredoka / Nunito |
| 主色 | `#1E3A5F` | `#FF7E36` |
| 背景 | `#F8FAFC` | `#FCF8F2` |
| 猫咪 | 简易圆形占位 | `#cat-rig-full` 完整骨骼 SVG（耳/须/肚/爪） |
| 组件 | 细边框学术卡 | 3px 厚边框 + 底部压感 + HUD（Lv/XP）+ 猫薄荷金币条 + sparkle 粒子 |

### 下游 brief 同步（build.agent 输入）

- `skill-adapt/impl-ui-input.md` — `previewTabsLock` + `warm_sparkle_arena` ambient tokens
- `skill-adapt/ambient-canvas-brief.md` — 暖橘 sparkle arena
- `skill-adapt/design-brief.md` — 游戏 pivot 说明（MASTER navy 被 preview 锁覆盖）
- `skill-adapt/css-motion-brief.md` — float-bob / sparkle / press-down

### p8 后 token 漂移修复（本次 hukess-end 补充）

`skill.tokens` 步仍残留 navy，已对齐 preview 锁：

- `skill-adapt/design-tokens.css` / `design-tokens.json` → light `#FF7E36` / `#FCF8F2`，secondary `#3B82F6`（愉悦度蓝）
- `skill-adapt/token-impl-block.md` — 注明 preview.tabs 同步来源

## 同会话关联（Letioo · TEST-0714）

| 事项 | 结论 |
|------|------|
| Letioo p8 游戏风 | indigo + Fredoka HUD，产物 `_preview/letioo-tabs-preview.html` |
| task.csv 新增 Meowio | `Meow00` · Bloc/VIPER · 辅音核心 · 风格1 · 隐私2号 · 美国人 |
| Letioo 商品 Code 撞车 | `Letter00` → `Letio00`（产 A 重复）；IAP 全链同步 |
| task-ready | Letioo 因 contentpack-registry 已登记可能失败；单跑 Meowio 不受影响 |

## 流水线状态

- `.build-state.json`：`preview.tabs: done`，`build.agent: pending`
- 下一步：`./run.sh --name Meowio` 进入 build.agent，以 `_preview/` 为 PRIMARY 视觉源

## 校验命令

```bash
cd h5-shell-pipeline
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.preview_tabs import verify_preview_tabs_outputs, sync_preview_colors_after_tabs
p = Path('output/Meowio-Swift/Meowio')
print(verify_preview_tabs_outputs(p, 'Meowio') or 'OK')
print(sync_preview_colors_after_tabs(p, write=True) or 'OK')
"
```

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- 对照包：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 流水线：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 共性：[[2_领域/cursor-ios-batch-流水线/h5-preview-tabs游戏风pivot-pitfalls-20260716]]
- 机制：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-preview-tabs与fidelity-gate-20260714]]
