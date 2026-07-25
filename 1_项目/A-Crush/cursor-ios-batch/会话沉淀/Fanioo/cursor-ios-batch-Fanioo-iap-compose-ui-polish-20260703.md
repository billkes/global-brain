# Fanioo Coin Store + Compose Look UI 美化（2026-07-03）

**Package:** Fanioo-Flutter · **Prefix:** `rtfam` · **架构:** MVP + setState

## 对话摘要

用户连续两次要求「美化」：先 Coin Store 内购页，再 Compose Look 创作页。均在不改业务逻辑前提下，对齐 Fanioo 视觉锁（navy + gold、hex frame、slab card、GlobalBackground 透明 Scaffold）。

---

## 1. Coin Store（`rtfam_coin_store_layer.dart`）

### 改动要点
- **Idolry Wallet 卡片：** 对角渐变 + primary 阴影；左六角钱包图标（gold stroke）；余额 `AnimatedSwitcher` 缩放；Free exports 金色 pill；背景装饰金币
- **区块标题：** 左 4pt 金色竖条 + ALL CAPS（STANDARD PACKS / LIMITED OFFERS）
- **标准包网格：** 微渐变卡片 + 阴影；金币图标随 tier 放大；1089 coins → `POPULAR`、14990 → `BEST VALUE`；渐变购买按钮 + 阴影
- **限时优惠：** 横滑 `clipBehavior: Clip.none`；轮替 `BIG DEAL` / `HOT OFFER` / `BEST VALUE`；原价删除线 + 火焰图标 + 金色边框
- **购买遮罩：** `ModalBarrier` 改 `colorScheme.onSurface.withOpacity(0.45)`，禁硬编码 `Colors.black`
- **刷新：** AppBar 六角 refresh 改 gold stroke

### 可复用私有组件模式
`_RtfamWalletCard`、`_RtfamSectionHeader`、`_RtfamStoreBadge`、`_RtfamPriceButton`、增强版 `_RtfamRegularCard` / `_RtfamPromoCard`

### 规范对齐
- `视觉蓝图.md` §Coin Store
- `Flutter UI规范.md` §8 IAP Page Polish（渐变余额卡、自定义商品卡、促销 badge、法律脚注）

---

## 2. Compose Look（`rtfam_compose_layer.dart`）

### 改动要点
- **分节：** STYLE LANE / DETAILS / MEDIA / STYLING NOTES / COUNTDOWN（同 Coin Store 金色竖条标题）
- **输入框：** 14pt 圆角 slab；前缀图标；focus 2pt primary 边框；`surfaceContainerHighest` 填充；团名校验错误输入时即时清除
- **媒体工具：** Gallery / Camera / Tone Pack 三栏卡片（图标+标签）；有 idol 图时 Tone Pack 金色边框高亮；已应用 preset 显示 gold pill
- **照片槽：** 调用增强版 `rtfamSoftPhotoPreview`，分 Idol Photo / Closet Photo 标签
- **倒计时：** 已链接 → 左 gold slab + hex timer 摘要卡；未链接 → 全宽 outlined
- **Save Look：** 底部 primary→primaryContainer 渐变 + 阴影（同 IAP 购买按钮）

### 可复用私有组件
`_RtfamComposeSectionHeader`、`_RtfamComposeToolButton`

---

## 3. 共享组件（`rtfam_shared_widgets.dart` → `rtfamSoftPhotoPreview`）

新增可选参数：
- `rtfamLabel` — 区块小标题（金色竖条 + ALL CAPS）
- `rtfamPlaceholderIcon` — 空态图标（默认 `add_photo_alternate_outlined`）

视觉：微渐变背景、14pt 圆角、有图时 secondary 边框、空态图标+文案、轻阴影。Lane Tone Studio 等大图预览仍可用（不传 label 即可）。

---

## 4. 批次内复用 checklist

| 模式 | 实现 |
|------|------|
| 区块标题 | 4×20 gold bar + `titleMedium` |
| CTA 渐变按钮 | `DecoratedBox` LinearGradient primary→primaryContainer + `InkWell` + primary 阴影 |
| 促销/状态 badge | secondary 渐变 pill + `RtfamThemeHub.rtfamOnAccent` 文字色 |
| 卡片深度 | `surface`→`surfaceContainerHighest` 渐变 + `onSurface` 低 opacity 阴影 |
| 主题色 | 禁 `Colors.black/white/grey` 作大面积或正文；遮罩用 `onSurface.withOpacity` |

---

## 5. 验证

```bash
cd Fanioo && dart analyze lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_coin_store_layer.dart
dart analyze lib/rtfam_fanioo/rtfam_open_port/rtfam_mod_open_port/rtfam_compose_layer.dart
dart analyze lib/rtfam_fanioo/rtfam_skin/rtfam_shared_widgets.dart
```

均未报 issue。IAP 购买流、Save Look 持久化、权限与导航逻辑未改。

---

## 6. 关联文档

- `Fanioo/视觉蓝图.md` — Look Composer §268、Coin Store §321
- `1_项目/A-Crush/cursor-ios-batch/会话沉淀/Fanioo/cursor-ios-batch-Fanioo-designer-visual-lock-20260703.md` — navy+gold 总锁
- `2_领域/iOS-Flutter-开发/Flutter-ui-layout-pitfalls.md` — 375pt Wrap、透明 Shell

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Fanioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
