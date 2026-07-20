# Peopio — H5 打包 · WebView URL · 广场入口

## 结论

上线前准备：**移除** Settings 广场入口 → **清理并打包 H5** → **WebView 切生产 URL**；随后为本地验 Bridge **恢复广场入口**，并 **临时切回 LAN Vite**。

## 1. 移除 / 恢复广场入口

| 阶段 | 改动 |
|------|------|
| 移除 | Settings 删 `Dev: Bridge Plaza` 按钮、版本号长按 3s、`/plaza` 路由 |
| 恢复 | 三处全部加回（验 Bridge Plaza 用） |

落点：`SettingsView.vue` · `SettingsView.logic.ts` · `router/index.ts`（`PlazaView` 文件保留）。

## 2. H5 清理与打包

```bash
cd output/Peopio-Swift/Peopio
rm -rf h5/dist
# cleanup_stale_h5_site_sources（本包无 legacy 残留）
cd h5 && H5_APP_SLUG=peopio npm run build:deploy
```

| 项 | 值 |
|----|-----|
| 产物 | `h5_site/peopio/index.html`（~500 KB monolith） |
| Git | `h5_site/` 在 `.gitignore`，须 **人工上传 CDN** |

## 3. WebView URL 切换

| 文件 | 生产 | 本地（临时） |
|------|------|--------------|
| `afd_bridge_shell_fh/uq_shell_config_us.swift` → `fkdh5EntryUrlMz` | `https://test.darin.beauty/peopio/` | `http://192.168.11.74:5174/` |
| `本包登记信息.json` → `h5EntryUrl` | 同上 | 同上 |
| `h5EntryUrlProd` | 始终 `https://test.darin.beauty/peopio/` | 不变 |

刷新 LAN IP：`sync_h5_dev_entry_urls(project, force=True)`（流水线 `h5_site_paths.py`）。

## 4. Git 提交（Peopio-Swift · `feature/ios_1.0.0内购`）

1. `feat(h5): 移除 Settings 广场页入口与 /plaza 路由`
2. `chore(release): WebView 切换为生产 h5EntryUrl`
3. `chore(h5): 打包刷新 legal bundled 生成戳`

（恢复广场 + 切本地 URL 为后续工作区改动，未单独 commit。）

## 验证口诀

| 场景 | 动作 |
|------|------|
| 生产 H5 | 上传 `h5_site/peopio/` → 壳 URL 指 prod → **重编 iOS** |
| 本地 H5 | `cd h5 && npm run dev` → 壳 URL 指 LAN → **重编 iOS** |
| Bridge 新 action（如 shareImage） | 必须重编 Native，H5 热更新不够 |

## 关联

- Export shareImage：[[Peopio/h5-shell-pipeline-Peopio-Export节奏卡分享-20260717]]

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-Peopio]]
