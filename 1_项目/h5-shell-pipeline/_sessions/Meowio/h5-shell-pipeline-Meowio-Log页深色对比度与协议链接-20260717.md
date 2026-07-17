# Meowio — Log 页 · 深色对比度 · 协议链接轮换

> 日期：2026-07-17  
> 包：`output/Meowio-Swift/Meowio` · batch TEST-0714 · `h5_swift_shell`

## 背景

Meowio H5 游戏风 UI 在 `prefers-color-scheme: dark` 下多处 badge/label 仍沿用浅色模式的深字色，叠在 `--nwmkh-card` 变暗后的背景上对比度不足。另用户要求再次轮换 Privacy / User Agreement 的 Google Docs 在线链接。

## 完成项

### 1. Profile / Log Tab 改造

| 项 | 实现 |
|----|------|
| Tab 名 | **Log**（`TabBar.vue`） |
| 主体 | 按日期分组时间线，无卡片壳 |
| 圆环 | 等级 + XP（Today 用 `hud.xpPct`），~52px，径向渐变填充 |
| 布局 | 文案左右分列避中轴；`gap` 写在 `.tab-layout.cat-diary-page .tab-layout__body` |

**文件**：`ProfileView.vue`、`game.css`

### 2. Sanctuary → Studio 拍照静态图

- `stageSnapshot.ts`：Canvas 导出路径
- `SanctuaryView.vue` / `StudioView.vue`：stage 快照传递
- `exportSnapStatusCard.ts`：导出预览 **硬编码浅色**（`snap-status-export-light`），WYSIWYG 与 JPEG 一致

### 3. 深色模式对比度（`game.css`）

两处 `@media (prefers-color-scheme: dark)`：

| 区域 | 处理 |
|------|------|
| `:root` 变量 | `--nwmkh-muted-fg`、`--nwmkh-tab-inactive` 等提亮 |
| Store | snack/cosmetic/vip/pack 卡片深色底 + 亮字 |
| Journal | quest / streak / achievements |
| Studio Photo Wall | dock、预览贴纸/日期（相纸仍浅色 aesthetic） |
| TabBar | 未选中 `#d1c0b3`，选中 `#fdba74` |
| Sanctuary action-tile | Feed/Bath/Pet/Groom 四格 |
| **HUD strip** | `.hud-stage--kitten/youth/adult` 改亮字 + `--nwmkh-muted` 底；`.hud-xp` 轨道加深；`.hud-growth` / `.combo-badge` 提亮 |

**HUD 根因**：阶段 badge 如 `.hud-stage--kitten` 用 `color: #92400e` + `color-mix(..., var(--nwmkh-card))`；dark 下 card 为 `#2A221C`，字底皆深，Kitten 等标签几乎不可读。

**修复示例**：

```css
.hud-stage--kitten {
  background: color-mix(in srgb, #fcd34d 24%, var(--nwmkh-muted));
  color: #fde68a;
}
```

Profile / Log 若共用 `.hud-stage` 类名一并生效。

### 4. 协议在线链接轮换

| 类型 | URL |
|------|-----|
| 隐私 | https://docs.google.com/document/d/1AdwnCWotcutCq68v45iDU20gV4VmmvfvNwYMGgho0OU/edit?usp=sharing |
| 用户 | https://docs.google.com/document/d/1IpyZzbhNSOKr1lD8uQC5oIL1S0KuoA4jKgcMiBYNO7I/edit?usp=sharing |

**真源**：`h5/src/legal/nwmkh_legal_urls.ts` → `openLegalLink.ts` → Bridge `openLegal` / `LegalOverlay`「Open online document」。

Welcome / Settings 弹层内嵌正文仍来自 `nwmkh_legal_bundled.ts`（本地 MD 同步），与 Letioo 同架构。

## 涉及文件

```
h5/src/styles/game.css
h5/src/views/ProfileView.vue
h5/src/views/SanctuaryView.vue
h5/src/views/StudioView.vue
h5/src/components/SnapStatusCard.vue
h5/src/components/TabBar.vue
h5/src/legal/nwmkh_legal_urls.ts
h5/src/lib/stageSnapshot.ts
h5/src/lib/exportSnapStatusCard.ts
```

## 验证

```bash
cd output/Meowio-Swift/Meowio/h5 && npm run build
```

H5 改动需 **重启 iOS 壳** 才能在 WKWebView 看到效果。

## 备注

- 未 git commit（用户未要求）
- `Meowio - Purr & Paws.md` 当前无 Docs URL 字段；若 PM 文档需对齐可参照 Letioo 产品文档写法补链
- Snap 导出 / Photo Wall 预览 intentionally 锁定浅色，不受 dark mode 影响

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Meowio]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 对照（协议架构）：[[Letioo/h5-shell-pipeline-Letioo-协议在线链接-20260716]]
- 对照（深色对比度批内经验）：[[Seriyy/h5-shell-pipeline-Seriyy-H5对比度与滚动收尾-20260716]]
