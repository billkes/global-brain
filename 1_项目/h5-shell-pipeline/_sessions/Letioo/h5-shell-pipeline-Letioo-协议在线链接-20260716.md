# Letioo — 协议改为 Google Docs 在线链接

> 日期：2026-07-16  
> 包：`output/Letioo-Swift/Letioo` · Welcome / Settings 法律协议弹窗

## 背景

内嵌 `gcurc_legal_bundled.ts` 全文弹窗体积大、更新需重新打包。用户要求改为 Google Docs 在线链接，弹窗内不展示 URL 明文。

## 方案

| 项 | 实现 |
|----|------|
| URL 真源 | `h5/src/legal/gcurc_legal_urls.ts` |
| 打开逻辑 | `openLegalLink()` → Bridge `openLegal` `{ doc, url }`；失败则 `window.open` |
| 弹窗 UI | `LegalOverlay`：说明 + **Open online document** 按钮；**不显示链接** |
| 原生壳 | `rf_web_bridge_handler_lg.swift` `handleOpenLegal` → `UIApplication.shared.open` |
| 产品文档 | `Letioo - Velvet & Spell.md` 填入两条 Docs URL |

## 链接

- 隐私：[Letioo Privacy Agreement](https://docs.google.com/document/d/1FkX6gavvbVnTI5dHaPUpvp_Q__1kZRffiwDc6JNHYD4/edit?usp=sharing)
- 用户：[Letioo User Agreement](https://docs.google.com/document/d/1jkXZEGremiBOusJvLaaRiGWSM8_WZd0AY1OXHJcBeO8/edit?usp=sharing)

## 涉及文件

```
h5/src/legal/gcurc_legal_urls.ts
h5/src/lib/openLegalLink.ts
h5/src/components/LegalOverlay.vue
h5/src/styles/global.css          # .c-gcurc-legal-link
ios/.../rf_web_bridge_handler_lg.swift
Letioo - Velvet & Spell.md
h5_site/letioo/index.html         # npm run build 后同步
```

## 构建

```bash
cd output/Letioo-Swift/Letioo/h5 && npm run build
cp dist/index.html ../h5_site/letioo/index.html
```

## 导航

- 包索引：[[1_项目/h5-shell-pipeline/_sessions/索引-Letioo]]
- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- Book UI 同批：[[Letioo/h5-shell-pipeline-Letioo-Book配方卡与H5预览对齐-20260716]]
