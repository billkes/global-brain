# Bakioo Tab1/Tab2 配方详情差异化（2026-07-03）

**触发**：Heatshelf 与 Crumbvault 列表均进同一 `KaibuRecipeKabDetailLayeriu`

## 拆分

| 入口 | 页面 | 重点 |
|------|------|------|
| Tab1 Heatshelf | `KaibuHeatshelfRecipeKabDetailLayeriu` | 烘焙工作流：快捷操作（Log/Prep/Daily Line）+ 可编辑 Prep + Daily Line + Sessions |
| Tab2 Crumbvault | `KaibuCrumbvaultRecipeKabDetailLayeriu` | 库管档案：Vault Profile 标签 + Reference Clip + Library Snapshot 只读统计 + Session History 时间线 + Archive/Restore |

## 路由

- `kabPushHeatshelfRecipeDetail`
- `kabPushCrumbvaultRecipeDetail`
- `kabPushRecipeDetail` → 别名到 Heatshelf（兼容）

## 删除

- `kaibu_recipe_kab_detail.dart`（原合一详情）

## 测试

`main_tool_flow_test`：Prep / Log Session 改点快捷操作文案

## 导航
- 上级：[[1_项目/A-Crush/cursor-ios-batch/会话沉淀/索引-Bakioo]]
- 上级：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
