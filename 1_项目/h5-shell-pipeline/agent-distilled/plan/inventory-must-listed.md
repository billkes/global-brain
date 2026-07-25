# Screen Inventory：列出即 MUST

## Must

- H5 路由以 `功能文档.md` **Screen Inventory** 为唯一清单；表内路由全部实现。
- Splash / Welcome / Legal / Plaza / Store 等：**仅当 Inventory 列出**才 MUST；无流水线默认固定页。
- 视觉蓝图 / 专项章节（Welcome Gate、IAP Store Layout 等）仅在 Inventory 含对应路由时要求。
- Inventory 条目禁止写成 optional / may；写了就是硬交付。

## Never

- 发明「每包默认必有」路由清单覆盖 PM Inventory。
- Inventory 未列却实现大段 Legal/Plaza 抛光，或漏做已列路由。
- 用本包 `功能文档.md` Screen Inventory 以外的清单覆盖路由交付范围。

## Check

- 功能文档 Inventory 路由数 = 实现路由数（无多余、无缺失）。
- plan.gate / 专项 gate 仅对 Inventory 命中项生效。
