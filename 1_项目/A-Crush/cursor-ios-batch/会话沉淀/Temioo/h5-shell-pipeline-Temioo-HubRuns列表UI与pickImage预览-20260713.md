# h5-shell-pipeline — Temioo Hub/Runs 列表 UI 与 pickImage 预览（20260713）

> 工作区：`h5-shell-pipeline/output/Temioo-OC/Temioo/`  
> 对话范围：草稿卡 Ready 徽章裁切 · Runs 圆环布局 · Wizard Step 4 相册选图不显示。

## 现象

| 页面 | 问题 |
|------|------|
| Hub · Your Drafts | 长标题把右侧 **Ready** 徽章挤出卡片 |
| Runs · Recent Sessions | **129 WPM** 圆环被裁切；stats/chevron 栅格错位 |
| Wizard · Step 4 | 选图后仅绿勾 + `pose_*` 标签，**无缩略图** |

## 根因

### 1. 草稿卡（draft-card）

- flex 子项缺 `min-width: 0`，长无空格字符串撑开行宽
- 标题未 `line-clamp` / `overflow-wrap`

### 2. Runs 卡（run-card）

- `grid` 四子项未明确定位，chevron 漂到错误格
- `pace-mini` 仅 36×36px 却渲染整段 `129 WPM` 文本

### 3. pickImage 预览

- `pickImage` 回传 Documents 相对路径 `poses/pose_{ts}.jpg`
- `slidePreviewUrl()` 只处理 `assets/` bundled 路径，原生路径返回 `''` → 走绿勾占位
- **正确显示**：`uhfnfasset://local/{rel}`（OC `UhfnfLaneVault` + `setURLSchemeHandler`）

## 修复

| 文件 | 改动 |
|------|------|
| `global.css` · `draft-list.css.frag` · `page-scaffold.css.tpl` | `draft-card__head` flex + 标题 2 行截断 |
| `global.css` · `list-body.css.frag` | `run-card` 改两行 flex；`pace-mini` 52px + 数字/WPM 分行 |
| `RunsView.vue` · `list-body.vue.frag` · `RunsView.logic.ts` | 模板结构 `__top`/`__bottom`；`wpm` 纯数字 |
| `lib/vaultAsset.ts` | `resolveVaultAssetUrl` 支持 `uhfnfasset://local/` |
| `WizardView.logic.ts` | `slidePreviewUrl` 统一走 `resolveVaultAssetUrl` |
| `WizardView.vue` | 缩略图 + img error 回退 |

## 验证

- **Hub**：超长标题草稿 → Ready 完整可见
- **Runs**：圆环内 `129` + `WPM` 两行，chevron 与 pills 同一底行
- **Wizard（模拟器）**：选相册图 → 右侧 56×72 缩略图（非仅绿勾）
- **dev 浏览器**：`uhfnfasset://` 无效，预期回退勾；seed 图走 `/assets/uhfnf_vault/` HTTP

## 与 checklist 关系

- 编组 **I** 默认 seed 配图：bundled `assets/uhfnf_vault/`
- 编组 **H** 用户 pick 后若超 300KB 再压
- 编组 **D** #17：仍禁 Welcome demo 按钮；Hub 无 Import Demo

## 导航

- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]

- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Temioo]]
- 加工索引：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/Temioo/H5壳加工索引-20260713]]
- vault dev：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-vite-bundled-vault配图dev服务-20260713]]
- 编组 H/I：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-加工checklist编组H-I-20260713]]
