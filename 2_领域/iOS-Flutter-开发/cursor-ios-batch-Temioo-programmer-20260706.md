# Temioo Programmer 实现沉淀

> 日期：2026-07-06 · 包：`Temioo-Flutter/Temioo`

## 结论

1. **MobX + MVC + single_lane**：`tciz_lane/` 承载全部 UI；`tciz_lane_dock` / `tciz_mesh_path` / `tciz_dock_strip` 分别为 model/view stub / store+IAP；俄罗斯人格大文件 `tciz_flows_ciz_bundle.dart` 可过 analyze。
2. **导出 WYSIWYG**：`TcizExportcizCard` 固定 1080×1350，预览仅 `FittedBox` + `RepaintBoundary`；`toImage(pixelRatio:3)` + `Gal.putImageBytes`；免费档/18 coins 仅在保存成功后扣。
3. **IAP**：Heat00–18 本地 catalog 兜底；query 错误条条件 `queryFailed && !storeAvailable`；`ModalBarrier` 遮罩，禁止 `.timeout`；wkwebview **3.17.0** override。
4. **SDK 3.5**：`Color.withValues` 不可用 → 用 `withOpacity`。
5. **asset 根**：`assets/img_ciz_lane_pg/`（mesh/export/empty + 维度锁 slot 占位 PNG）。

## 导航

- [[1_项目/A-Crush/cursor-ios-batch/_sessions/索引-Temioo]]
- [[2_领域/iOS-Flutter-开发/Flutter-widget-rasterize-export]]
- [[2_领域/iOS-Flutter-开发/Flutter-iap-storekit-pitfalls]]
