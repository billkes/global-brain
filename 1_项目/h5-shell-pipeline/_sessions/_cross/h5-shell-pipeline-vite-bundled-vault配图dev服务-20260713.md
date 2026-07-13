# h5_vite bundled vault 配图 dev 服务 — pitfalls（20260713）

> 来源：Temioo `npm run dev` 时 seed 幻灯片图 500；可复用于所有 `h5_vite` + `defaultSeed` vault 路径包。

## 现象

- `defaultSeed.ts` 引用 `assets/{prefix}_vault/seed_slide_*.jpg`
- 浏览器请求 `http://localhost:5174/assets/{prefix}_vault/*.jpg` → **500**
- 终端：`Dynamic require of "node:fs" is not supported`（`vite.config.ts` 自定义中间件）
- UI：`<img @error>` →「Preview unavailable」

## 根因

在 `vite.config.ts` 用 `configureServer` + `fs.createReadStream` 挂 `/assets` 时，Vite 6 将配置打成 ESM 临时包，部分环境下 `require('node:fs')` 形态会炸；且与 Vite 自带静态资源管线重复。

## 修复（canonical）

1. **删除** `serveBundledAssets()` 插件及 `import fs from 'node:fs'`（若仅为此服务）
2. **建立**符号链接：
   ```
   h5/public/assets/{prefix}_vault → ../../assets/{prefix}_vault
   ```
3. **`vaultAsset.ts`**：bundled 路径用 `window.location.origin + pageBasePath() + rel`，兼容 `h5_site/{slug}/index.html`
4. **scaffold**：`h5_vite_scaffold.ensure_public_vault_symlink(h5_dir, prefix)` 在 `ensure_h5_vite_scaffold` 时自动执行
5. **生产**：`copy-to-h5-site.mjs` 继续把 `h5/assets/{prefix}_vault/` 复制到 `h5_site/{slug}/assets/`

## 禁止

- 在 `defaultSeed.ts` 用 `import seed from '...jpg'` 内联进 singlefile HTML（编组 I 门禁会拦，且 CDN 缺独立文件）
- 在 vite 中间件里 `require('node:fs')` — 用 `import fs from 'node:fs'` 也不如 `public/` 简单

## 自检

```bash
curl -sI http://localhost:5174/assets/{prefix}_vault/seed_slide_cs101.jpg  # 须 200 image/jpeg
ls h5/public/assets/{prefix}_vault  # 须指向 h5/assets/{prefix}_vault
```

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 案例：[[Temioo/h5-shell-pipeline-Temioo-H5加工UI与vault配图-20260713]]
