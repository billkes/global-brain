# h5-shell-pipeline — Temioo 编组 A 加工与 UI 修复（2026-07-13）

## 包信息

| 项 | 值 |
|----|-----|
| 包名 | Temioo |
| 路径 | `output/Temioo-OC/Temioo/` |
| 前缀 | `uhfnf` |
| 壳型 | `h5_oc_shell` |
| 台账 | `task.csv` T00003 |

## 本会话交付

### 1. 编组 A — 启动品牌闪屏

- **AppIcon**：1024×1024 真图写入 `AppIcon.appiconset/AppIcon-1024.png`
- **Launch**：仅 Native `launch_placeholder.imageset`（1125×2436）；删除 `h5/assets/uhfnf_launch/`
- **登记**：`launchPlaceholderAsset` → `native:Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png`
- **资源计划.md**：Launch 真源标注 Native only
- **压图**：dimension-locked + pngquant，禁止缩放像素改尺寸

### 2. 顶部安全区

- H5：`safeArea.ts` + bridge 启动 `getDeviceInfo` / `applySafeArea`
- Native：`UhfnfHostController.m` · `viewDidLayoutSubviews` 推送 insets
- 流水线：`h5_layout_contract.py` — `constant()` 回退、顶栏 `align-items: end`（与 [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-fixed顶栏遮挡内容-20260713]] 同批契约）

### 3. H5 UI 美化

| 页面 | 修复 |
|------|------|
| Coin Store | `StoreView.vue` + logic；隐藏 SKU；返回钮 `c-uhfnf-action--ghost` |
| Settings | 分组菜单、钱包卡、对话框 |
| Insights WPM | 误用 `c-uhfnf-waveform__bar` 致橙色实心块 → 改 `c-uhfnf-insights-wpm` 柱状图 |

### 4. 流水线级（见 cross 会话）

Launch Native 单份真源、Gate、checklist 全仓同步 → [[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]]

## 验收命令

```bash
# Launch 仅 Native
find output/Temioo-OC/Temioo -path '*launch*imageset/launch_placeholder.png' ! -path '*/build/*'
test ! -d output/Temioo-OC/Temioo/h5/assets/uhfnf_launch

# 流水线测试
cd h5-shell-pipeline && PYTHONPATH=scripts python3 -m pytest \
  scripts/batch/tests/test_h5_shell_placeholders.py \
  scripts/batch/tests/test_native_shell_apply.py -q

# Vite dev
cd output/Temioo-OC/Temioo/h5 && npm run dev  # :5174
```

## 待续（未在本会话 commit）

- Temioo 工作区大量未提交改动（H5 UI + Native 图 + 登记 JSON）
- 编组 E 去风味、编组 H 压 vault 图等待后续加工

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 流水线：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Launch-Native单份真源-20260713]]
- 顶栏契约：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-fixed顶栏遮挡内容-20260713]]
