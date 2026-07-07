# cursor-ios-batch 视觉蓝图深度模板 V2

> **Gold Sample**：`cursor-ios-batch/output/Nailoo-Flutter/Nailoo/视觉蓝图.md`（~517 行）。  
> **反例**：Paiooi V3 首跑 ~284 行 — 有章节名但 Export/Dialog/Feedback 过薄，Programmer 易退回 Material 默认。  
> **生效**：V3 `phase_pm_ui_plan` Plan gate 强制以下章节；Programmer 须先实现 Shared Component Whitelist。

## 为何需要 V2

| 重复问题 | 根因 | V2 章节 |
|---------|------|---------|
| 确认框 / SnackBar 默认样式 | 蓝图无 inventory + token | Confirmation Dialog Inventory · Overlay & Feedback |
| 导出卡平淡、frame 与动态字段脱节 | 缺 layer stack | Export Card Composition |
| 详情 / 列表 item 太素 | 仅 screen 名无 row anatomy | Detail Page Pattern · List Row Anatomy |
| 弹窗内默认 Material | 只写 chrome 不写 inner | Modal Interior Spec |
| 内购页 ListTile 列表 | 无 IAP canon | IAP Store Layout Canon |
| Tag 对比度 | 无 selected/unselected 表 | Tag & Filter Chip Canon |
| placeholder 有 font、输入无 | 未写 hint=input 同 token | Form & Input Canon |
| 表单 / checkbox 基本 | 无 toggle canon | Form & Input Canon |

**Brain 证据**：Skinoo GemStore 产包后补 UI（`cursor-ios-batch-Skinoo-gemstore-ui-polish-20260703.md`）；导出 WYSIWYG（`Flutter-widget-rasterize-export.md`）；FilterTag/对比度（hukess-session-20260703）。

---

## 视觉蓝图.md 强制章节顺序（在 Per-screen 之后插入）

### 1. Overlay & Feedback Specs

每种反馈一行表：**场景 | 容器 token | leading icon | 文案模板 | 时长 | 位置**。

必含：save/export 成功 · save/export 失败 · clipboard/validation · permission denied（若不用 AlertDialog）· IAP processing barrier。

### 2. Confirmation Dialog Inventory

功能文档中每个 confirm（coin deduct · duplicate · delete · insufficient coins）独立一行：**名称 | 宽 | 圆角 | icon 槽 | title/body token | 375pt 按钮栈**。

禁止只写「Confirm dialogs | 24pt radius」泛化表。

### 3. Export Card Composition

每种 export flow（对齐功能文档 Export / Save Flow 条数）：

```
Layer stack (bottom → top):
  1. surface fill
  2. raster frame PNG (path from Asset Brief, role export_border)
  3. dynamic region map (field → typography token → sample placeholder)
  4. watermark / brand strip
Preview: AspectRatio + FittedBox; Export: same widget @ pixelRatio 3 (brain WYSIWYG)
```

引用 Global Brain `Flutter-widget-rasterize-export.md` — **禁止** preview/export 两套 builder。

### 4. List Row Anatomy

主列表 + 历史/归档列表各一套：**leading 槽 | title/subtitle token | trailing | divider | minHeight | pressed**。

须引用 PM deck `toolListLayout` 卡名。

### 5. Detail Page Pattern

至少 2 类详情页模板：**Hero（高/pt/Sliver 阈值）| meta row | ≥2 section cards | pinned footer CTA**。

### 6. Modal Interior Spec

每个 sheet/dialog 除 chrome 外写 **inner regions**（header blob · chip 行 · 表单 padding · footer pinned）。

### 7. Form & Input Canon

**铁律**：`hintStyle` 与 `style` **同一 typography token**（写明显式句子供 gate 匹配）。

含：TextField filled/outlined · Checkbox/Radio/Stepper 选中态 · 表单页 section card + pinned submit。

### 8. Tag & Filter Chip Canon

selected / unselected / disabled 三色 + WCAG ≥4.5:1 说明。

### 9. IAP Store Layout Canon

**禁止**纯 `ListTile` / 单列 ListView 商店。

必含：balance hero · Regular 网格（2 列）· Promo 横滑 · `Stack(clipBehavior: Clip.none)` 角标 · purchase overlay。

参考 Skinoo GemStore polish 与 Nailoo §22 GemStore。

### 10. Welcome Gate Canon

首次启动门闸：**合规骨架固定 + 表达层差异化**（禁止 scheme 库抽奖）。

**槽位表（每包 Plan 必填）：**

| Slot | Token / 规则 | 本包取值（差异化） |
|------|-------------|-------------------|
| layoutVariant | hero-top-card-legal \| hero-split-trust \| hero-minimal-pinned \| hero-hex-brand | 来自 heroVisualMotif / shapeLanguage |
| brandTitle | displaySmall~displayLarge | App 名 |
| tagline | titleMedium | App subtitle |
| trustBullets | bodyLarge / labelMedium, ≥2 ≤4 | **必须**引用 Screen Inventory 真实能力，禁止泛化 filler |
| ageNotice | labelMedium+, **禁止 micro** | 18+ 英文 |
| legalBlock | card \| inline \| pinned-sheet | 来自 shapeLanguage |
| ctaLabel | labelMedium | Agree & Continue（可同义） |
| checkboxStyle | native \| custom-hero | hero 背景 AA 对比 |

**铁律：**

- Anti-Patterns 行「Hero cutout + trust copy on Welcome」在此落地为 trustBullets 槽位。
- Per-screen §Welcome 须与本表一致；Implementer `renderWelcome` 禁止仅「18+ 一行 + checkbox」。
- baseline.css：`appearance:none` 须排除 checkbox/radio（见 H5去风味 §3）。

**本包视觉锁 `welcomeSpec`：**

```json
{
  "layoutVariant": "hero-top-card-legal",
  "heroHeightRatio": 0.4,
  "trustBulletSource": ["reference", "journal", "export"],
  "legalBlockStyle": "glass-card",
  "typography": {
    "brandTitle": "displaySmall",
    "trustBody": "bodyLarge",
    "legalBody": "labelMedium"
  },
  "ctaVariant": "hero-pinned-gradient"
}
```

Gate：`audit_h5_welcome_canon.py` · Plan gate 验 canon 表 + welcomeSpec。

### 11. Shared Component Whitelist（加深）

每组件：**height | padding | radius | typography token | color token | 禁止默认 Material 裸用**。

Programmer **先**实现 whitelist **再** per-screen。

---

## 本包视觉锁.json 扩展键

```json
{
  "overlayTokens": { "snackBarSuccess": {}, "dialogConfirm": {} },
  "exportCards": [{ "id": "main_export", "layers": [], "framePath": "" }],
  "listRowSpec": { "minHeight": 72, "leadingSize": 44 },
  "chipSpec": { "selectedBg": "", "unselectedBg": "", "minContrast": 4.5 },
  "formFieldSpec": { "textStyleToken": "bodyMedium", "hintUsesSameToken": true }
}
```

Plan gate 要求：`overlayTokens` + `exportCards` + **`welcomeSpec`**（含 `layoutVariant` + `trustBulletSource` ≥2）非空。

---

## 审计计划 audit-extra 视觉模板（≥3 中选 ≥1）

| ID 建议 | 场景 | Pass |
|---------|------|------|
| welcome-gate-canon | Welcome `#/welcome` | brand + ≥2 trust + checkbox visible + legal + 18+; 合规区无 micro token |
| export-wysiwyg | Export 预览 | RepaintBoundary 仅包 card；frame 层可见；preview/export 同一 builder |
| gemstore-layout | Coin Store | 非 plain ListView；含 balance hero + grid/promo |
| chip-contrast | Filter/style chips | unselected 文字 vs surfaceVariant ≥4.5:1 |
| form-typography | TextField sheets | hint 与 input 同 font family/weight/size |

---

## Motion Canon（Instant 0ms · Nailoo + Ordiio 87-0703）

| 项 | 说明 |
|----|------|
| **现象** | 与视觉锁冲突的 route/tab/sheet 动画 |
| **根因** | 默认 Material 280ms / `flutter_animate` stagger / `easeOutBack` route |
| **修复** | routes · tabs · dialogs · sheets **0 ms**；禁 Hero / AnimatedSwitcher 入场；禁 `flutter_animate` stagger |
| **案例** | Nailoo · Ordiio `designer-visual-lock-20260703`（2026-07-03） |

---

## PM↔Designer Nav Fusion（87-0703 七包）

| 项 | 说明 |
|----|------|
| **现象** | Programmer 仍做 M3 BottomNavigationBar，与视觉锁冲突 |
| **根因** | PM 功能文档写 bottom tabs；Designer deck 抽不同 `navigationPattern` |
| **修复** | **视觉锁 `navigationPattern` 为准**；PM tab 名/icon 映射到实际 chrome；保留 Screen Inventory 屏名 |
| **映射示例** | Bakioo pager+dots · Fanioo float segment+hex · Nailoo feed→article · Ordiio 5-slot+FAB · Swaioo icons-only · Wardio drawer · Skinoo hub+Cupertino · Paiooi side rail 72pt |
| **案例** | 七包 `pm-deck-fusion` + `designer-visual-lock`（2026-07-03）；Paiooi side rail（2026-07-04） |

---

## Plan gate 校验（batch 脚本）

`pipeline_gates._verify_visual_blueprint_depth()` — 章节 heading 存在性 + Export 条数 ≥ 功能文档 Export 节 + 视觉锁扩展键。

---

## 参考路径

- Prompt：`cursor-ios-batch/prompts/flutter/phase_pm_ui_plan.txt`
- Gate：`cursor-ios-batch/scripts/batch/pipeline_gates.py`
- Gold：`output/Nailoo-Flutter/Nailoo/视觉蓝图.md`

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
