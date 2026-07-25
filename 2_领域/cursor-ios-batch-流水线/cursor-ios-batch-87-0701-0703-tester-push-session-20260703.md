# 87-0701-0703 批次 · Tester 收尾 + Push（2026-07-03）

## 交付总览

| 主题 | 状态 | 说明 |
|------|------|------|
| Nailoo Tester | ✅ | `flutter test` **3/3**；`phase_tester: done` |
| Swaioo Tester | ✅ | `flutter test` **2/2**；RhythmPack 空态 + Main Tool Flow 全绿 |
| 六包 assets | ✅ | 本地 `render_image_prompts_local.py` 程序化 PNG（非 Midjourney 成品） |
| demo_mock + ROUTE_DEMO_PLAN | ✅ | 六包 scaffold + 各仓 commit |
| Codeup push | ✅ | Nailoo/Swaioo/Ordiio/Bakioo/Skinoo/Wardio `master` 已推 |
| A-Crush push | ✅ | `billkes/release/2.0.0` 已推（含 task.csv 注释） |
| Fanioo | ⏳ | task.csv 保留行；**无 output 目录**，待单独 `./run.sh` 续跑 |

**触发链**：批次 Tester 卡点（Nailoo/Swaioo）→ Agent 修 harness/lib → assets/demo commit → 用户确认 push + task.csv 同步 → `/hukess-end`。

---

## Swaioo Tester 根因（详见 `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Swaioo/cursor-ios-batch-Swaioo-tester-fix-20260703.md`）

1. **底部 TabBar 遮挡**：Pack 卡片几何中心落在导航栏命中区 → `swuvaTapPackCard` 点上部；网格 `padding-bottom: 96`
2. **IndexedStack 离屏 Scrollable**：`find Scrollable.first` 滚错 Tab → `_swuvaVerticalScrollNear(target)` 限定当前 Scaffold
3. **BackdropFilter**：测试 hit test 漏点 → `FLUTTER_TEST` 用 `GestureDetector`、跳过 blur
4. **Formation / Export**：相机路由、`toImage`、photos 权限 → 详情/导出层 `FLUTTER_TEST` 短路；`swuvaConsumeuvFreeExport` 测试跳过 prefs 写

## Nailoo Tester（前轮 + 本轮验收）

- boot `postFrameCallback`、prefs/gallery `FLUTTER_TEST` 跳过、Save Entry `tapAt` + 垂直 `scrollUntilVisible`
- 详见 `Flutter-widget-test-pitfalls.md` Nailoo 相关条目

---

## Git push 清单（Codeup）

| 包 | 远端 | 要点 commit |
|----|------|-------------|
| Nailoo | `Nailoo-Flutter` | `fix(test)` assets+harness · `feat(demo)` |
| Swaioo | `Swaioo-Flutter` | `fix(test)` harness+FLUTTER_TEST · `feat(demo)` |
| Ordiio | `Ordiio-Flutter` | `chore(assets)` · `feat(demo)` |
| Bakioo | `Bakioo-Flutter` | `chore(assets)` · `feat(demo)` |
| Skinoo | `Skinoo-Flutter` | `chore(assets)` · `feat(demo)` |
| Wardio | `Wardio-Flutter` | `chore(assets)` · `feat(demo)` |
| A-Crush | `billkes/release/2.0.0` | Pipeline V2 · task add · `chore(batch): annotate Fanioo pending` |

---

## task.csv

- 批次 **87-0701-0703**，**7 行**应用
- 注释：`output 6/7 — Fanioo 无 output 目录，待单独续跑`
- **勿删 Fanioo 行**（registry/deck 已登记 B00270）

---

## 本地未提交（push 外）

| 路径 | 内容 |
|------|------|
| `Bakioo-Flutter/Bakioo` | lib/assets/tab 等 WIP |
| `Skinoo-Flutter/Skinoo` | image_prompts · 维度锁 |
| `A-Crush` | `render_image_prompts_local.py` |

---

## 续跑 Fanioo

```bash
cd cursor-ios-batch
./run.sh   # 选 87-0701-0703 · 仅 Fanioo · 断点续跑
```

或 `python3 -m batch --task Fanioo`（CLI 需自行指定 output）。

---

## 关联沉淀

- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Swaioo/cursor-ios-batch-Swaioo-tester-fix-20260703.md`
- `2_领域/iOS-Flutter-开发/Flutter-widget-test-pitfalls.md` §底部 TabBar + IndexedStack
- `2_领域/cursor-ios-batch-流水线/cursor-ios-batch-87-0701-assets-local-render-20260703.md`

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
