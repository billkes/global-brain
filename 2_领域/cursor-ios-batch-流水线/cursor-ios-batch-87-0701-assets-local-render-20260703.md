# 87-0701 六包 assets 本地渲染补齐（2026-07-03）

## 背景
Swaioo 已合格；Nailoo/Ordiio/Bakioo/Skinoo/Wardio 运行时 PNG 为 stub 或 Wardio IDAT 损坏。Cursor Agent `generate-assets` 可能因账单/断连不可用。

## 做法
串行执行（勿并行多包 Agent）：

```bash
python3 cursor-ios-batch/scripts/render_image_prompts_local.py \
  output/{App}-Flutter/{App}
```

顺序：Wardio → Nailoo → Ordiio → Bakioo → Skinoo（Swaioo 跳过）。

## 验收
- `batch.phase9_asset_gate.phase9_asset_gate_passes` 六包 PASS
- lib 引用路径 PIL 可解码、非单色 stub

## 注意
- 本地渲染为程序化渐变/纹理，非 Midjourney 成品；上架前可用 `generate-assets` 再换高保真图。
- Nailoo 必须覆盖 `nauji_skin/*`（lib 引用），勿只补根目录 slot 图。

## 导航
- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
