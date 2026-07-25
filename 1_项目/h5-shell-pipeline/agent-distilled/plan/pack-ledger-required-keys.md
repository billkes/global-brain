# 登记 / 视觉锁：必填摘要

## Must

- `本包登记信息.json` 至少对齐：`themeAngle`、`appSlug`、`shellRuntime`、`h5EntryUrl` / `h5EntryUrlDev` / `h5EntryUrlProd`、`h5SourceRoot`、`h5SiteRoot` / `h5SiteEntry`、`bridgeDeckSelections`、`bridgeCapabilities`、`kitDeckSelections`、`codeAntiCorrelation`（含命名元数据）。
- `本包视觉锁.json` 至少对齐：`designerDeckSelections`、`colorTokens`、`componentSelection`、`ambientCanvas`（含 `motifKey` + `scenes`）、`welcomeSpec`、`exportCards`（若 Inventory 有导出）。
- 字段值来自本包 CSV / `本包代码组合.json` / skill-adapt，**勿**编造与锁文件冲突的牌面。

## Never

- 缺 `h5EntryUrl*` 或 Prod 路径与 `appSlug` 不一致。
- 视觉锁写空 `ambientCanvas` / 空 `welcomeSpec` 凑数。
- 改 `功能文档.md` 或重写 Legal MD 来「修」登记 JSON。

## Check

- plan.gate / 登记校验：上述键非空且与维度锁、IAP 入口码一致。
- Bridge 通道名 = `{appSlug}Bridge`，与登记 `bridgeChannel` 一致。
