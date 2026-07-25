# 存量提纯报告（2026-07-05 · 一次跑完）

> 范围：`1_项目/A-Crush/cursor-ios-batch/_sessions/` 77 篇会话 · 8 项目 · 不移动/不删除源文件。

## 汇总

| 指标 | 数量 |
|------|------|
| 扫描 session 文件 | 77 |
| 新增顶层通用条目 | **22** |
| 新建顶层文档 | **2**（architecture · permission） |
| 更新已有文档 | **5** |
| 更新模板/规则 | **2**（视觉蓝图 v2 · 提纯节奏） |
| 跳过（单项目/已覆盖） | **~55** session 主题 |

## 按目标文件

| 目标 | 新增 | 说明 |
|------|------|------|
| `Flutter-widget-test-pitfalls.md` | +6 | GoogleFonts theme fallback · waitForText · rebind mocks · record ≥512B · CameraPlatform · export pump 链 |
| `Flutter-architecture-patterns.md` | **新建 10** | MVC/GetX/MobX/MVP/Redux 分层 · MobX runInAction · feature_mod_wrap · nav fusion · GlobalBackground · FAB · lib-first · analyze gate · SnackBar · export bypass |
| `Flutter-permission-runtime-pitfalls.md` | **新建 4** | Podfile 宏 · limited · photosAddOnly fallback · mic request |
| `Flutter-iap-storekit-pitfalls.md` | +3 | free_remaining_v1 · Redux audit caveat · Fanioo 案例 |
| `Flutter-asset-alignment-pitfalls.md` | +2 对照表 | Fanioo 11→5 · Paiooi 9→4 |
| `Flutter-ui-layout-pitfalls.md` | +3 | Instant 0ms · defer dispose · 七包案例索引 |
| `cursor-ios-batch-视觉蓝图深度模板-v2.md` | +2 | Motion Canon · PM↔Designer Nav Fusion |
| `00_meta/提纯节奏.md` | **新建** | 触发点 · 门槛 · 落点 · Agent 指令模板 |

## 跳过清单（代表性）

| 主题 | 原因 |
|------|------|
| `pm-deck-fusion` ×7 | 产品领域映射各异，非技术 pitfall |
| `designer-visual-lock` 大部分 | ui-layout 已有专节，仅补案例索引 |
| `demo-mock` / `compose-photo` | 单项目 Fanioo |
| `audio-playback` / `voice-recorder` | 单项目 Paiooi；Inkloo 已有 |
| `sliverappbar-80pt` / `seasonal-recap` 等 | 单项目 Paiooi |
| `welcome-contrast` | 通用 scrim 已覆盖，仅 Fanioo 配色差异 |
| `tab-nav-small-screen` | ui-layout 已有 Fanioo 专节 |

## 未动内容

- `_sessions/` 全部 77 篇正文（溯源库）
- 顶层 77 个 stub 跳转
- `1_项目/A-Crush/cursor-ios-batch/合包索引/` 120 篇（下一轮 inbox 提纯）

## 下一步建议

1. 新产出走 `_sessions/` + `/hukess-end` 时同步 append 顶层
2. 月末检查 `Flutter-ui-layout-pitfalls.md` 是否需按主题拆分
3. `1_项目/A-Crush/cursor-ios-batch/合包索引/` 按项目索引类 vs 会话类分批整理

## 导航
- 上级：[[3_资源/MOC-资源]]
