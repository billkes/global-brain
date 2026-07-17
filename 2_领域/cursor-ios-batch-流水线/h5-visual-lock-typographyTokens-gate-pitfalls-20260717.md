# h5-shell · 视觉锁 typographyTokens gate（pitfalls · 2026-07-17）

> 编组 L · `collect_h5_visual_lock_violations` · `verify_typography_lock`

## 现象

`h5-post` 报：

```text
visual: 视觉锁字体未在 H5 落地（global.css / index.html 缺 Inter 700 28px, …）
```

包已引入 Google Fonts（如 Peopio `index.html` 有 Lexend），gate 仍 FAIL。

## 根因

- 视觉锁 V2 的 `typographyTokens` 值为**完整字面串**（`Inter 700 28px`），非仅 family 名
- `verify_typography_lock` 在 `global.css` + `index.html` 拼接文本中查找这些子串
- 仅设 `--{prefix}-font-display: 'Lexend'` 或误用其他字体（Yeario 曾用 Calistoga/Space Mono）→ 不匹配

## 修复

1. 读 `本包视觉锁.json` → `typographyTokens`
2. 在 `h5/src/styles/global.css`（THEME 块外）增 `TYPO:lock` 注释块，**逐条写入 token 字面量**（如 `Inter 700 28px`）
3. 同步 CSS 变量：`--{prefix}-font-display` / `--{prefix}-font-body` 与锁 family 一致
4. `index.html` 引入对应 Google Fonts（勿在 THEME 块后 `@import`，易触发 PostCSS 顺序警告）
5. `npm run build:deploy` → 重跑 `./run.sh h5-post`

## 自检

```bash
jq '.typographyTokens' <工作区>/本包视觉锁.json
rg 'Inter 700 28px|Lexend 700 28px' <工作区>/h5/src/styles/global.css <工作区>/h5/index.html
PYTHONPATH=scripts python3 -c "
from pathlib import Path
from batch.h5_visual_lock_gate import collect_h5_visual_lock_violations
print(collect_h5_visual_lock_violations(Path('<工作区>')))
"
```

## 案例

- Yeario · Peopio TEST-0717：[[1_项目/h5-shell-pipeline/_sessions/_cross/h5-shell-pipeline-Yeario-Peopio-产包后加工DIEL-AHB-20260717]]

## 导航

- 上级：[[2_领域/cursor-ios-batch-流水线/MOC-cursor-ios-batch-流水线]]
- checklist：[[2_领域/App-Store-审核风控/h5-shell-加工checklist/编组L-视觉锁合规/SKILL]]
