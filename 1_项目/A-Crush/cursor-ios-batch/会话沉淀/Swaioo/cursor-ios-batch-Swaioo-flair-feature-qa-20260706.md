# Swaioo Customize Flair 功能 Q&A

**日期**: 2026-07-06 · **包**: Swaioo · **类型**: 产品/实现说明（Ask，无代码改动）

## Q1：Customize Flair 有什么作用？

**入口**：FlairHall Tab → **Customize Flair** → `SwuvaFlairuvUnlockLayer`（标题 Customize flair）。

| 能力 | 说明 |
|------|------|
| 解锁徽章 | 5 枚（Bronze Stepper … Rhythm Legend），Flow coins 解锁；单枚 15–20，全套 **40 coins** |
| 装备 profile | 解锁后可 Equip 一枚到 FlairHall **Profile flair** 槽 |
| 导出 premium | 解锁 **Full Flair Set** 后出现 **Export with Flair**（8 coins/次），清单卡多一条徽章 strip |
| 与 IAP 关系 | IAP（`SwuvaIapuvCatalog`）买 **Flow coins** → Flair 花币解锁，非直接 IAP 买徽章 |

**数据键**：`flair_unlocked_ids_v1`（数组）、`flair_set_unlocked_v1`（bool）、`equipped_flair_id_v1`（string）。

## Q2：为什么徽章只能装备其中一个？

**产品定义**：`monetizationHook` 为 **profile badge slot（单槽）**——可解锁多枚，**同时只展示一枚**（类似称号/头像框）。

**实现**：

- `SwuvaWalletuvGate.swuvaEquippeduvFlairId` 为 **单个 `String?`**，prefs 键 `equipped_flair_id_v1`
- `swuvaEquipuvFlair` 写入时**覆盖**上一枚
- UI：FlairHall 一个 `CircleAvatar`；导出卡一条 flair chip；routine `equippedFlairId` 单字段

**解锁 vs 装备**：最多解锁 5 枚；已装备始终 ≤1。多枚叠加需改模型（`List<String>`）+ UI/导出排版，属新需求。

## 关键代码锚点

- 目录：`SwuvaFlairuvCatalog` · `SwuvaFlairuvUnlockLayer` · `SwuvaFlairuvHallTab`
- 钱包：`swuva_wallet_uv_gate.dart` → `swuvaEquipuvFlair` / `swuvaUnlockuvFlair`
- 导出：`swuva_export_uv_preview_layer.dart`（`Export with Flair` 需 `swuvaFlairuvSetUnlocked`）

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Swaioo]]
- 项目：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 同日复核：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Swaioo/cursor-ios-batch-Swaioo-assets-align-gen-20260706]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
