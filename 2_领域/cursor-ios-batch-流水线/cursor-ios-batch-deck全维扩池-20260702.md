# cursor-ios-batch · deck 全维扩池与牌面优化（2026-07-02）

> 真源：`A-Crush/cursor-ios-batch/data/decks/pm-deck.json`、`designer-deck.json`  
> 索引：`1_项目/A-Crush/cursor-ios-batch/cursor-ios-batch项目地图.md` §decks

---

## 牌池规模（v2 内容扩池，代际仍为 `"version": "2"`）

| Deck | 维度 | 条数 |
|------|------|------|
| **pm-deck** | primaryUserGoal、inputModality、mainListLayout、monetizationHook、signatureFeature | 各 **30** |
| **pm-deck** | emptyStateTone | **20** |
| **designer-deck** | 七维（colorTemperature … iconStyle） | 各 **30** |

**批次上限**：单批次 App 数 ≤ `emptyStateTone` 池（20）；其余 PM/Designer 维 ≤ 30，否则 `task fill` 批内唯一分配失败。

---

## 2026-07-02 牌面优化（审核后替换）

### pm-deck

| 维度 | 原牌 | 优化后 |
|------|------|--------|
| monetizationHook | Unlock smart auto-fill presets | Unlock preset auto-fill rules |
| monetizationHook | Unlock premium toolbar icon pack | Custom toolbar layout free quota exhausted |
| monetizationHook | Unlock animated transition effects | Premium transition pack free quota exhausted |
| signatureFeature | Drag-and-drop reorder for pinned strip items | Tap-hold reorder for pinned strip items |
| signatureFeature | Monthly entry trend line graph … | Entry velocity sparkline (computed locally) |
| signatureFeature | Monthly streak milestone summary card | Seasonal recap summary card (computed locally) |
| signatureFeature | Monthly entry count stats card … | Longest streak badge strip (computed locally) |
| emptyStateTone | Supportive progress cue | Warm milestone whisper |
| emptyStateTone | Subtle surprise cue | Gentle discovery moment |

### designer-deck

| 维度 | 原牌 | 优化后 |
|------|------|--------|
| shapeLanguage | Grid tessellated tiles (2pt gutter) | Stepped z-layer panels (4pt offset stack) |
| heroVisualMotif | Halftone photo treatment | Sepia tone photo treatment |
| interactionFlavor | Stagger slide + light haptic | Snap flip card transition (220ms) |
| interactionFlavor | Slide shift on tab switch | Scale fade tab switch only |
| interactionFlavor | Bottom-up slide for modal popup | Scale-in modal popup reveal |
| iconStyle | Double offset line (1px stroke) | Knockout line icons with fill gap |

**动机摘要**：去 smart/AI 歧义、去 Monthly* 扎堆、去 tessellation/halftone/slide 族重复、signatureFeature 对齐 fast-to-ship。

---

## 测试

`scripts/batch/tests/test_decks.py`：

- `test_pm_deck_v2_has_expanded_pools`：主维 ≥30、`emptyStateTone` ≥20  
- `test_designer_deck_v2_has_expanded_pools`：七维各 ≥30  

---

## 维护 checklist

1. 改 `data/decks/*.json` → JSON 校验 + 维内无 exact duplicate  
2. `pytest scripts/batch/tests/test_decks.py -q`  
3. 已有 `task.csv` 行只引用旧牌仍合法；新批次 `task fill` 用新池  
4. 扩池后更新本文件或 `cursor-ios-batch-designer-deck-colorTemperature扩充-20260702.md` 交叉链接

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
