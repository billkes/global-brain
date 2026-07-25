# Stoioo：Welcome 卡片 checkbox 与文案垂直对齐（20260708）

> 包路径：`output/Stoioo-H5/Stoioo/` · S02 Welcome Gate · `rvszp_entry.htm`。

## 现象

Welcome 卡片底部 consent 行：checkbox 与右侧「I am 18 or older…」文案未垂直居中，checkbox 偏下/文案偏上。

## 根因

`.c-rvszp-welcome__check` 使用 `align-items: flex-start`，checkbox 另设 `margin-top: 1px`；文案为 label 内联文本节点，与 iOS WKWebView 原生 checkbox 基线不一致。

## 修复

| 项 | 变更 |
|----|------|
| `.c-rvszp-welcome__check` | `align-items: center`；加 `cursor: pointer` |
| checkbox | 去掉 `margin-top`；22×22 |
| HTML | 文案包 `<span class="c-rvszp-welcome__check-text">` |

## 验收

Welcome 页 consent 行：checkbox 与多行文案块垂直居中对齐。

## 反模式

- Welcome consent 用 `flex-start` + checkbox `margin-top` 微调（WKWebView 下仍错位）
- label 内联裸文本不设 span（flex 子项基线难控）

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Stoioo]]
- [[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
