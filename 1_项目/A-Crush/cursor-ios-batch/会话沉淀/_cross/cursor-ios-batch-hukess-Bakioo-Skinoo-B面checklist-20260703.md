# hukess 会话 — Bakioo + Skinoo B 面 checklist（2026-07-03）

## 触发

`/hukess-start` → 工作区两包（Bakioo / Skinoo）跑 B 面 13 步检测；`/hukess-end` 归档。

## 结论摘要

| 包 | 分支 | checklist 修复 commit | 索引 |
|----|------|----------------------|------|
| Bakioo | `…ios_1.1.0_rename` | `e266170` `81a4c2e` `1f28bdf` | `1_项目/A-Crush/cursor-ios-batch/合包索引/Bakioo-20260703-B面合包索引.md` |
| Skinoo | `…ios_1.1.0_rename` | `85af24f` `05dc784` | `1_项目/A-Crush/cursor-ios-batch/合包索引/Skinoo-20260703-B面合包索引.md` |

用户人工确认 #4 生产域名、#6 OneLink 两包均 ✅，其余项已按「一项一 commit」修复。

## 可复用模式

- **Skinoo #10**：OC 合包 `routeTable[@YES]` 先切 A 面再 ATT → 增 `iksObserveThemeShiftMeWithDone:`，B 面进 Web 亦须等 ATT done（原 `@NO` 同步进 Web 同为反模式）。
- **Bakioo #12**：Swift KoAst 后 `bundleId.isEmpty` 内层再贴 `包名` 四行块 → grep 20；删内层注释，保留外层块。
- **Bakioo #10**：bootstrap 调 ATT、策略成功再路由，静态可接受；与 Skinoo「策略内先 changeRoot」不同，勿混用修复模板。

## 真机最小集（未在本会话执行）

删 App 重装 → 策略成功 ATT → Debug 看 `进入A面了id=` → Coin/Gem Store 内购监听。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-_cross]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
