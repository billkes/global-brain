# Pawioo Journal 空态插图水平居中（20260707）

## 会话摘要

| 项 | 内容 |
|----|------|
| 包名 | Pawioo（`h5_shell` · `task.csv` 在列） |
| 产出路径 | `output/Pawioo-Flutter/Pawioo/assets/paaow_vault/` |
| 触发 | Journal 空态页截图：虚线 card 内插图偏左，用户反馈「没居中」 |
| 结论 | **真实诉求是 card 内 PNG 水平居中**，非整卡垂直居中；根因是 Journal 专用 CSS 覆盖了通用 `margin: 0 auto` |

## 1. 需求澄清（重要）

| 轮次 | 理解 | 用户反馈 |
|------|------|----------|
| 初判 | 空态 **card 在页面内未垂直居中** | 截图 card 偏上 |
| 二轮 | 改 `#paaow-root` flex、空态 `absolute inset`、简化 `paaow_render.js` DOM | 仍不对 |
| 终判 | **card 内 `paaow_panel_empty_journal_soft.png` 未水平居中** | 用户明确：「图片没水平居中，而不是空状态所在的卡片」 |

**Agent 教训**：空态「居中」须先问清是 **页面级 / card 级 / 插图级**；H5 空态常见三层容器（page → card → img-wrap）。

## 2. 根因 ✅

通用规则（`paaow_baseline.css`）：

```css
.c-paaow-empty-img-wrap {
  width: 200px;
  max-width: 80%;
  margin: 0 auto var(--paaow-space-md);  /* 水平居中 */
}
```

Journal 专用覆盖（更高优先级、同文件靠后）曾写成：

```css
.c-paaow-journal-empty-card .c-paaow-empty-img-wrap {
  margin: 0 0 var(--paaow-space-md);  /* 仅 bottom，丢失 auto */
}
```

card 虽有 `align-items: center`，但在 WKWebView 下 img-wrap 仍表现为偏左；恢复 `margin: 0 auto` 为正确修复。

## 3. 修复 ✅

**文件**：`assets/paaow_vault/paaow_baseline.css`

```css
.c-paaow-journal-empty-card .c-paaow-empty-img-wrap {
  width: 200px;
  max-width: 100%;
  margin: 0 auto var(--paaow-space-md);
  align-self: center;
}
.c-paaow-journal-empty-card .c-paaow-empty-img-wrap .c-paaow-empty-img {
  width: 100%;
  display: block;
  margin: 0 auto;
  object-fit: contain;
  object-position: center;
}
```

**HTML**（`paaow_render.js`，空态 block 不变）：

```html
<div class="c-paaow-journal-empty-card">
  <div class="c-paaow-empty-img-wrap">
    <img class="c-paaow-empty-img" src="paaow_panels/paaow_panel_empty_journal_soft.png" …>
  </div>
  …
</div>
```

## 4. 同会话附带改动（非用户终诉求）

为排查「card 垂直居中」曾改：

| 文件 | 改动 |
|------|------|
| `paaow_render.js` | 空态去掉 scroll 嵌套，加 `c-paaow-page--journal-empty` |
| `paaow_baseline.css` | `#paaow-root:has(> .c-paaow-tab-bar)` flex；空态页 absolute 铺满 |

保留无害，但 **插图居中不依赖上述改动**。

## 5. 验证

- 热重启 App（WebView 重载 assets）
- Journal 无条目 → 虚线 card 内插图相对 card 水平居中

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Pawioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
