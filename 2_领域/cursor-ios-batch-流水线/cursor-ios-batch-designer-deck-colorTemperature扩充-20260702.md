# cursor-ios-batch · designer-deck colorTemperature 扩充（2026-07-02）

> 来源：A-Crush 对话 — mob 页面色彩规范卡组池子扩容  
> 真源：`A-Crush/cursor-ios-batch/data/decks/designer-deck.json`  
> 已提炼索引 → `1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` §decks

---

## 变更摘要

| 项 | 变更前 | 变更后 |
|----|--------|--------|
| 维度 | `colorTemperature`（色温/情绪基调） | 同左 |
| 牌池规模 | 16 张 | **30 张**（原 16 + 新增 14） |
| 其余 6 维 | 各 16 张 | 未动（shapeLanguage、typographyPersonality 等） |
| deck version | `"2"` | 未改 |

**目的**：`batch task fill` 写 Designer 七维进 `task.csv` 时，色温维碰撞更少；Phase 2 只读 CSV，不再 hash 抽卡。

---

## 卡牌句式规范（mob 色彩）

两种模板，与现有 deck 一致：

1. **`氛围色 + 基底色`** — 例：`Warm amber + clay`
2. **`氛围色 + XX accent`** — 例：`Deep navy + gold accent`

扩充约束（后续加牌复用）：

- 三大色系均匀覆盖：**冷调清冷**、**中性柔和**、**暖调复古**
- 情绪调性区分：科技冷感、治愈柔和、复古大地、高饱和霓虹、低饱和莫兰迪、极简单色、轻奢撞色
- 整句不与牌池已有组合重复；核心色彩词尽量不撞（基底色 `cream` 等少量复用可接受，但组合须唯一）
- 英文双词组 + ` + ` 连接；accent 条目标注 ` accent` 后缀

---

## 新增 14 张（2026-07-02）

### 冷调清冷 ×5

| 卡牌 | 调性 |
|------|------|
| Glacial teal + ash | 冰川清冷 |
| Cyber violet + obsidian accent | 科技霓虹 |
| Arctic frost + pewter | 极地金属 |
| Prussian blue + chrome accent | 深蓝轻奢 |
| Mist aqua + graphite | 雾感科技 |

### 中性柔和 ×5

| 卡牌 | 调性 |
|------|------|
| Oat milk + taupe | 莫兰迪治愈 |
| Cloud lilac + dove gray | 低饱和紫灰 |
| Muted jade + bone | 极简自然 |
| Blush haze + linen | 柔雾粉 |
| Foggy pearl + ecru accent | 珍珠轻奢 |

### 暖调复古 ×4

| 卡牌 | 调性 |
|------|------|
| Burnt sienna + wheat | 复古大地 |
| Brass glow + mahogany accent | 黄铜深色 |
| Cinnamon dust + parchment | 香料纸感 |
| Rust orange + buckskin | 锈橙皮革 |

---

## 与流水线关系

```
task fill  →  designer_deck_ledger.pick_cards_for_dimension()
           →  批内唯一 + 跨批冷却（dimension-combos-ledger.json）
Phase 2    →  只读 task.csv 七列 Designer 牌，不再 assign_deck()
csv_tasks  →  _designer_deck_cards() 校验 fill 值 ∈ 牌池 frozenset
```

- 扩池 **不** 影响已写入 `task.csv` 的历史行（旧 16 张仍合法）。
- 新批次 fill 时色温维可选空间变大，降低与近 60 天批次撞牌概率。
- 若继续扩其他维度：保持每维 ≥16（`test_decks.py::test_pm_deck_v2_has_expanded_pools` 对 PM deck 有下限；Designer 无硬编码 30，但建议同步文档）。

---

## 维护 checklist

1. 改 `data/decks/designer-deck.json` → `colorTemperature.cards`
2. `python3 -c "import json; ..."` 或 `json.load` 校验 JSON
3. 跑 `python3 -m pytest scripts/batch/tests/test_decks.py -q`（Designer 路径 smoke）
4. 若有已 fill 批次在跑：不必回填 CSV；下一批 `task fill` 自动用新池
5. 跨维撞组合仍由 `task audit` + ledger 冷却约束，非单维池子能完全消除

---

## 完整 30 张（真源快照）

原 16 + 上表 14，顺序见 `designer-deck.json`；末 14 条起为新增段。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
