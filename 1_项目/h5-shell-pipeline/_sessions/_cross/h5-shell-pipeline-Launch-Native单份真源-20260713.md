# h5-shell-pipeline — Launch Native 单份真源（2026-07-13）

## 背景

Temioo（`h5_oc_shell`）编组 A 加工时发现 Launch 占位图在 **Native imageset** 与 **`h5/assets/{prefix}_launch/`** 各存一份，登记 URI 仍指向 H5 路径。冷启动实际只读 App 包内 `launch_placeholder.imageset`，H5 副本为历史冗余且易 drift。

用户决策：**只保留 Native 一份**；同步修 Temioo、流水线 Gate、checklist 与规范。

## 结论（canonical）

| 项 | 规则 |
|----|------|
| 真源 | `<native>/Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png` |
| 尺寸 | **1125×2436**（dimension-locked 压图，禁止缩放像素） |
| 登记 | `launchPlaceholderAsset`: `native:Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png` |
| 禁止 | `h5/assets/{prefix}_launch/` 任何副本 |
| 用途 | LaunchScreen · LaunchVeil · 冷启动 Veil 同图 |

## 流水线改动（h5-shell-pipeline）

| 模块 | 变更 |
|------|------|
| `h5_site_paths.py` | `LAUNCH_PLACEHOLDER_ASSET_URI` 常量；登记默认值 Native URI |
| `h5_shell_placeholders.py` | 不再 copy 到 H5；`remove_legacy_h5_launch_assets()`；Gate 报冗余副本 / 旧 H5 URI |
| `image_compress.py` | Launch 仅锁 imageset 路径 |
| OC 模板 | `register.json` · `本包登记信息.json` |
| `contentpack-registry.json` | uhfnf 项同步 |
| `docs/H5壳启动闪屏规范.md` | 明确禁止 H5 副本 |
| `prompts/h5_shell/phase_h5_shell_block.txt` | Programmer 段注明 Native only |

测试：`pytest test_h5_shell_placeholders.py test_native_shell_apply.py` → **8 passed**

## Checklist 改动（global-brain）

| 文件 | 变更 |
|------|------|
| `h5-shell-加工checklist/SKILL.md` | #2「Launch 三端」→「Launch Native」 |
| `H5壳加工索引模版.md` | 登记 URI 行；删 Launch H5 行 |
| `编组A-启动品牌闪屏一体/SKILL.md` | 检测脚本、验收、视觉说明 |
| `编组H-图片体积/SKILL.md` | 压图后复验 Native 尺寸；h5/assets 不含 launch |

## Temioo 即时状态

```bash
# Native 真源存在
find output/Temioo-OC/Temioo -path '*launch*imageset/launch_placeholder.png'

# H5 冗余已删
test ! -f output/Temioo-OC/Temioo/h5/assets/uhfnf_launch/launch_placeholder.png

# 登记
jq -r '.launchPlaceholderAsset' output/Temioo-OC/Temioo/本包登记信息.json
# → native:Assets.xcassets/launch_placeholder.imageset/launch_placeholder.png
```

## 防复发

- [ ] `h5-post --fix` 自动清理遗留 `h5/assets/{prefix}_launch/`
- [ ] 编组 A Gate：`launchPlaceholderAsset` 须 `native:` 前缀
- [ ] 编组 H 压图后只复验 Native imageset 1125×2436
- [ ] 新包勿再 copy Launch 到 H5 vault 树

## 导航

- 上级：[[索引-流水线]]
- 案例包：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 提纯：[[2_领域/cursor-ios-batch-流水线/h5-shell-pipeline-壳配图与AppIcon-agent生成-pitfalls-20260713]]
- Checklist：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组A-启动品牌闪屏一体/SKILL]]
