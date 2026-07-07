## Pawioo iron-4 复核记录

- 现象：`programming-style.mdc` 资产根写为 `assets/paaew/panels|icons`，但 `本包维度锁.json` 的 `programmingStyle.assetRoots` 为 `assets/panel_ae_raster_bt/`、`assets/icon_ae_raster_ve/`。
- 处理：审计修复按维度锁执行，已将 `pubspec.yaml` 与占位资源目录对齐到维度锁资产根，并移除旧根下占位文件。
- 待确认：后续批次应统一“规则文档 vs 维度锁”的单一真源，避免 iron-4 审计口径分叉。

## 导航
- 上级：[[MOC-全局大脑]]
