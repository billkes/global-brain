# Skinoo GemStore 内购页 UI 强化（2026-07-03）

| 项 | 结论 |
|----|------|
| **对齐** | `视觉蓝图.md` §GemStore · `本包视觉锁.json` ocean+blob · `Flutter UI规范.md` §8 |
| **余额卡** | mirror Profile：`iksHardShadow` + `coins · Free exports: N` + `AnimatedSwitcher` |
| **Regular** | 2 列 blob 网格；**单行** `N coins` + 28px 图标槽 + 32pt Buy pill；1089→Top pick、14990→Best value 角标（卡内 `top:4 right:4`，勿负偏移）；`LayoutBuilder` 自适应 `aspectRatio`（`<340`→1.26，否则 1.34）；网格/单元 `padding` 预留 blob 阴影裁切区 |
| **Promo** | **横滑 ListView** 高 **172**（勿低于内容 intrinsic 高度）；248×172 渐变横卡 + 左 5px 色条 + `Save %` + 卡内 Deal 角标 + **`OutlinedButton`「Get deal ·」**（与 Regular `FilledButton` 区分） |
| **分区** | `IkbsySectionIksHeaderby` 支持 `iksSubtitleKp`；标题 **`Expanded` + `ellipsis`**（`Limited-time offers` 在 343pt 会撑破 Row ~54px） |
| **测试** | `test/flows/gem_store_test.dart` — init + **320/375/390 无 overflow** + 滚至 Promo/脚注 |
| **勿改** | IAP lazy init / buyConsumable / loader guard |
| **文件** | `ikbsy_gem_iks_store_kp.dart` · `ikbsy_shared_iks_widgets_me.dart` |

## 踩坑速记

1. **促销固定高度 < 内容** → `BOTTOM OVERFLOWED`（曾 168 vs 内容 ~195）；改 ListView 定高 172 + 卡内 `Spacer` 或抬高高度。
2. **横滑 `SingleChildScrollView` + `IntrinsicHeight` + 内层 `Row(stretch)`** → `BoxConstraints forces infinite height`；促销区用 **`SizedBox(height:) + ListView.horizontal`**。
3. **GridView 裁切 blob 阴影** → 单元 `Padding(top:6, right:6)` + `grid padding`。
4. **分区标题 Row 无 Expanded** → Slab 标题长文案右侧溢出。

**项目路径**：`cursor-ios-batch/output/Skinoo-Flutter/Skinoo`

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Skinoo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
