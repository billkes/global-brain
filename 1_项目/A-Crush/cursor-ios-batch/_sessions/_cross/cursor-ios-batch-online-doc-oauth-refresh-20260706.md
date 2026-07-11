# cursor-ios-batch · online-doc OAuth 刷新失效与自动重授（2026-07-06）

> **触发**：Paiooi 批次发布隐私/用户协议到 Google Docs（`publish.sh`）。  
> **仓库**：`/Users/ios-dev/Desktop/projects/online-doc`（白名单，与 A-Crush 流水线衔接）。

## 现象

```text
invalid_grant: Token has been expired or revoked.
google.auth.exceptions.RefreshError
```

堆栈：`auth_oauth.py` → `creds.refresh(Request())` 在 access token 过期、用 refresh token 换新时被 Google 拒绝，发布直接失败。

## 根因

| 项 | 说明 |
|----|------|
| **直接原因** | 本地 `oauth-token.json` 中的 refresh token 已失效 |
| **常见触发** | GCP OAuth 测试应用 refresh token **约 7 天过期**；授权被撤销；团队共用 token 时他人重新授权导致旧 token 作废 |
| **代码缺口（已修）** | 刷新失败未捕获异常，无法自动回退浏览器授权 |

## 人工验证（有效）

1. 删除 `online-doc/oauth-token.json`
2. 重跑 `./publish.sh <协议.md>` → 浏览器授权 → 成功

**Paiooi 产出链接（2026-07-06）**：

| 文档 | link |
|------|------|
| Privacy Agreement | https://docs.google.com/document/d/1q1DrWEJmAEKbYCMR4ihvjBN4jFnRDBqVaBcAxzFgZQk/view |
| User Agreement | https://docs.google.com/document/d/1uD0FrxazhTupK742ihzRI3wjxiceXk-2q7Q64EL-Icg/view |

第二次发布（User Agreement）凭据仍有效，无需再次浏览器登录。

## 代码修复（2026-07-06）

**文件**：`online-doc/auth_oauth.py`

| 改动 | 说明 |
|------|------|
| 捕获 `RefreshError` | refresh 失败不再整段崩溃 |
| 终端提示 | 说明 7 天过期 / 撤销 / 他人重授等原因 |
| 自动删失效 token | `token_file.unlink(missing_ok=True)` |
| 自动浏览器重授 | 抽取 `_run_browser_oauth()`，与首次授权共用 |

**预期行为**：token 过期且 refresh 失败时，无需手动删 `oauth-token.json`，脚本提示后自动打开 Google 登录页。

## 运维建议

- 测试阶段：开工前由**一人**用团队 Gmail 统一授权，避免多人同时触发重授
- `oauth-token.json` 放团队可读共享位置；任何人重授会刷新该文件
- GCP OAuth 同意屏幕须将团队 Gmail 加入**测试用户**

## 关联

- [[4_归档/online-doc/项目总览]] §7 常见问题
- A-Crush `docs/法律协议规范.md` → 协议 MD → `publish.sh` → App 填 link

## 导航

- 上级：[[4_归档/online-doc/索引-online-doc]]
- 批次：[[1_项目/A-Crush/cursor-ios-batch/MOC-cursor-ios-batch]]
