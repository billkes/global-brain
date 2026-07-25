# cursor-ios-batch 对话沉淀（2026-06-29）

> 来源：87-0629 批次相关对话（Annioo / Reselio→Quotoo / IAP 档位 / 第二大脑回写）  
> 已提炼至 `2_领域/cursor-ios-batch-流水线/cursor-ios-batch*.md`；本文件作历史索引。

---

## 批次快照 87-0629

| 应用 | 主题库 | 首个商品Code | 产出状态（对话时） |
|------|--------|--------------|-------------------|
| Nibioy | A00716 | Pica00 | ✅ 完成 |
| Annioo | A07649 | Year00（原 Bloom00） | ✅ 完成 |
| Slidoo | A02287 | Slope00 | ✅ 完成 |
| Quotoo | A02634 | Quote00（原 Reselio/Tier00） | ✅ 完成 |
| Knitio / Passoo / Steepo / Pureio | 87-0630 | Yarn00 / Visa00 / Steep00 / Pair00 | ✅ 见 `Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md` |

产出目录：`output/20260626-001-87-0629/`。

---

## 当次决策记录

1. **Annioo**：IAP `Bloom00–16` → `Year00–19`；UI/A 面 polish + demo_mock `flutter.` 前缀；Annioo-Flutter 推送 **`0f7fd6a`**（`d8c3310` assets / `834b2fa` demo_mock / `0f7fd6a` ui）。
2. **Reselio→Quotoo**：task 先审名；副标题 `Swift & Tally`；IAP `Quote00–19`；目录与 Codeup 仓名同步。
3. **IAP 全局**：`assets/iap-products.json` 改为 12 常规 + 8 促销；**表格无标签则不写 tags**。
4. **四包同步推送**：Nibioy `ed57152`、Annioo `88df240`、Slidoo `34e44b9`、Quotoo `00b6d05`（去标签）；A-Crush `fca9435`。

---

## 待办（inbox）

- [x] 87-0630 四包（Knitio / Passoo / Steepo / Pureio）：Git 首次提交 + 协议链接（2026-06-30）
- [x] 87-0630 Pureio：A 面 UI polish + demo_mock vault（`79bdb0b`→`32467ab`，2026-06-30）
- [x] Knitio 本地 `flutter run`：国内镜像 advisories 缓存 → `Flutter-pub-mirror-advisories-pitfall.md`（2026-06-30）
- [ ] `1_项目/A-Crush/cursor-ios-batch/合包索引/` 本文件整理后：合并进项目地图或删除重复段落
- 评估是否将「内购档位维护」链到 `2_领域/App-Store-审核风控/a面研发checklist/07-Flutter内购loading`
- [x] Phase 6 批次日志 + 行级时间戳（2026-06-29，项目地图 §7）
- [x] a面 audit 语义等价 + 删仓库重复 rules（2026-06-29，项目地图 §8、`cursor-ios-batch-a面审计语义等价-20260629.md`）

---

## 87-0630 批次（2026-06-29 晚 → 2026-06-30 收尾）

产出：`output/20260629-001-87-0630/`。  
**完整索引**：`1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md`

| 应用 | 流水线 | Git / 协议 |
|------|--------|------------|
| Knitio | Phase 6/7 ✅（audit + phase7 gate 已修） | 首次 `afba78d`；协议 `859b9c2` |
| Passoo | 同上 | 首次 `66ef030`；协议 `67d25b0` |
| Steepo | 同上 | 首次 `2c96c57`；协议 `11879c8` |
| Pureio | 同上 | 首次 `c22fc89`；协议 `028cf36`；UI + demo_mock `32467ab` |

已修复 `scripts/a_side/` 三脚本并同步 global-brain 06/08/09；四仓 Codeup 首次 push + 协议链接已推 master。

**Knitio 本地跑包（2026-06-30）**：`PUB_HOSTED_URL=pub.flutter-io.cn` + `flutter clean` 后 `pub get` 崩于 advisories 缓存；清 `~/.pub-cache/hosted/pub.flutter-io.cn/.cache/*-advisories.json` 后恢复正常。见 `2_领域/iOS-Flutter-开发/Flutter-pub-mirror-advisories-pitfall.md`。

---

## 关联全局文档

- **`1_项目/A-Crush/cursor-ios-batch/A-Crush项目总览.md`** — 业务主链路（必读）
- `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md`
- `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch内购档位维护.md`
- `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch已产包修正流程.md`
- `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch断点续跑.md`
- `3_资源/项目功能对齐索引.md`
- **`1_项目/A-Crush/cursor-ios-batch/合包索引/Quotoo-20260626批次修复索引.md`** — 本批 Quotoo UI/黑屏/demo_mock 对话精华（2026-06-29 续）
- **`1_项目/A-Crush/cursor-ios-batch/合包索引/Annioo-20260629-B面合包索引.md`** — Annioo B 面 13 步 check + ATT 主线程 crash 修复（2026-06-29）
- **`1_项目/A-Crush/cursor-ios-batch/合包索引/Nibioy-20260629-B面合包索引.md`** — Nibioy B 面 13 步 check + #9/#10/#12/#13 修复（2026-06-29）
- **`1_项目/A-Crush/cursor-ios-batch/合包索引/Slidoo-20260629-B面合包索引.md`** — Slidoo B 面 13 步 check + #10/#12/#13 + LazyMapSequence 崩溃（2026-06-29）
- **`1_项目/A-Crush/cursor-ios-batch/合包索引/Quotoo-20260629-B面合包索引.md`** — Quotoo B 面 13 步 check + 域名核对 + #9/#10/#12/#13 修复（2026-06-29）
- **`1_项目/A-Crush/cursor-ios-batch/合包索引/Knitio-Passoo-Steepo-Pureio-20260630-87-0630索引.md`** — 87-0630 四包 Git + 协议链接（2026-06-30）

---

## Nibioy B 面合包（2026-06-29）

- 13 步 check：`9`/`10`/`12`/`13` 已修；`4–6` 域名待业务核对 `pauserise.ink`。
- 关键沉淀：B 面无 `Core/` 目录；切 A 面在 `qeUpdateFosterRow`；`[TEST]` git 基线可能为 0。
- 索引：**`1_项目/A-Crush/cursor-ios-batch/合包索引/Nibioy-20260629-B面合包索引.md`**（提交 `b2c476d`…`9a897c5`）。

---

## Quotoo 后续提交（2026-06-29 下午对话）

| Commit | 说明 |
|--------|------|
| `2929d25` | Desk / IAP / Calm Mark polish |
| `3049098` | Export History + Tier sheet 红屏修复 |

详见 **`1_项目/A-Crush/cursor-ios-batch/合包索引/Quotoo-20260626批次修复索引.md`**。

---

## Annioo B 面合包（2026-06-29 晚）

- 13 步 check：`10`/`13` 已修；`4–6` 域名待业务核对。
- 关键沉淀：`10-ATT` §6 主线程切页；Adjust `completionHandler:` 写法。
- 索引：**`1_项目/A-Crush/cursor-ios-batch/合包索引/Annioo-20260629-B面合包索引.md`**（Annioo 仓 `8c9c5c3` 已推 Codeup）。

---

## Slidoo B 面合包（2026-06-29）

- 13 步 check：`10`/`12`/`13` 已修；`4–6` 待核对 `peachrise.site` / `slidootto.onelink.me`。
- 关键沉淀：`ensureAttRequestedMeqed` + `whenAttFlowFinishedMeqed`；`applyMeqed` 须 `Array(lazy 链)`；#12 嵌套 case 重复 `包名` 标记。
- 通用文档：**`2_领域/iOS-Flutter-开发/iOS-KoAst-Swift-pitfalls.md`**
- 索引：**`1_项目/A-Crush/cursor-ios-batch/合包索引/Slidoo-20260629-B面合包索引.md`**（Slidoo 仓 `ce429ef`…`8094110`）。

---

## Quotoo B 面合包（2026-06-29）

- 13 步 check：`4–6` 已核对 `peakrisejuice.xyz` / `quotoojwx.onelink.me`；`9`/`10`/`12`/`13` 已修。
- 关键沉淀：加密域名用 `bb8d5ab` KoData git 基线；`flCloseSlowPresetTierYk` 无条件 ATT；`FlExportMemoState` frame==8 内层重复 `包名`。
- 索引：**`1_项目/A-Crush/cursor-ios-batch/合包索引/Quotoo-20260629-B面合包索引.md`**（Quotoo 仓 `9151cb7`…`c97405d`）。

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
