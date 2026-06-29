# online-doc 项目总览

> **定位**：白名单项目，为马甲包批量产出提供「隐私协议 / 用户协议」的**公开只读在线文档链接**。  
> **与 A-Crush 关系**：A 面产出协议正文（见 `cursor-ios-batch/docs/法律协议规范.md`）→ 本工具发布在线版 → App 内填链接。  
> **源码与凭证**：全部保留在项目本地，全局大脑只作索引与结论。

---

## 1. 基本信息

| 项 | 值 |
|----|-----|
| 本地路径 | `/Users/ios-dev/Desktop/projects/online-doc` |
| 代码仓库 | https://codeup.aliyun.com/6366640f0cd435624679b545/online-doc.git |
| 飞书说明 | https://uag96dwdynp.feishu.cn/wiki/QfJjwPWQXizIXikSElbc5KYBn9f |
| 运行入口 | `./publish.sh <file.md>`（Google Docs 主流程）；`./run.sh`（全平台交互验证） |
| 平台切换 | `config.yaml` → `provider: google_docs \| tencent_docs \| kingsoft_docs` |

---

## 2. 核心流程

```
Markdown 文件（.md）
    → ./publish.sh file.md
    → MD 转 HTML → Drive 导入为 Google Doc
    → 设置公开只读分享
    → 终端输出 link: <URL>
```

旧流程（纯文本 / 交互菜单）仍可用：`./run.sh` → `verify.py`。

**业务约定**：每个包需 2 份在线文档（隐私协议 + 用户协议）。`publish.sh` 默认标题取 MD 第一个 `# 一级标题`；可用 `--title` 覆盖。

### 运行命令

```bash
cd /Users/ios-dev/Desktop/projects/online-doc

# 推荐：自动使用 .venv
./publish.sh path/to/协议.md
./publish.sh path/to/协议.md --title "包名-隐私协议"

# 或激活虚拟环境后
source .venv/bin/activate
python3 publish.py content.example.md
```

**注意**：勿直接用系统 `python3 publish.py`（缺依赖）；首次运行 `./publish.sh` 会自动建 venv 并 `pip install`。

---

## 3. 平台接入状态（2026-06-29）

| 平台 | provider 值 | 状态 | 账号 | 阻塞 / 备注 |
|------|---------------|------|------|-------------|
| Google Docs | `google_docs` | **已通** | 团队共用个人 Gmail | 推荐 `auth_mode: oauth`；服务账号会 `storageQuotaExceeded` |
| 腾讯文档 | `tencent_docs` | **已通** | 个人 | OpenAPI `publicRead` 公开只读 |
| 金山文档 | `kingsoft_docs` | **未通** | 企业 WPS 365 | 租户未开通「云文档」模块；代码与 WPS 365 方案尚未对齐（见 §6） |
| Microsoft OneDrive | — | **未实现** | 团队 | Azure 注册需信用卡 1 美元验证 |

**实测链接**（见项目 `方案说明.md`）：

- Google Docs：https://docs.google.com/document/d/1CQYDckHa2jBglhyfStvONpnJFQBlceIBNTzzNLo4wr8
- 腾讯文档：https://docs.qq.com/doc/DWHJpSEhkRUNRTFNs

---

## 4. 代码结构（项目本地，不迁入全局大脑）

| 文件 | 职责 |
|------|------|
| `google_doc.py` | Google Docs：MD → HTML 导入、只读分享 |
| `publish.py` / `publish.sh` | **主入口**：`./publish.sh file.md` → 输出 link |
| `verify.py` | 交互菜单、Google 纯文本 / 腾讯 / 金山 |
| `auth_oauth.py` | Google OAuth Desktop 授权与 token 刷新 |
| `tencent_doc.py` | 腾讯文档 OpenAPI（`docs.qq.com`）：创建 → V3 batchUpdate 写入 → permission 公开 |
| `kingsoft_doc.py` | 金山 KDocs 个人 API（`developer.kdocs.cn`）：OAuth → 上传 docx → 分享链接 |
| `run_logger.py` | 控制台 + 文件双写日志 |
| `run.sh` | venv 初始化与启动脚本 |
| `config.yaml` | 全局 provider 与各平台参数 |
| `requirements.txt` | `google-api-python-client`、`markdown`、`PyYAML`、`requests` 等 |
| `content.example.md` | MD 发布示例（标题 `# 隐私政策`） |

**交互菜单**：`[1]` 示例内容 / `[2]` 读文件 / `[3]` 手动输入 / `[4]` 查看配置 / `[0]` 退出。

---

## 5. 配置与凭证（项目本地）

### 5.1 config.yaml 关键项

| 块 | 关键字段 | 说明 |
|----|----------|------|
| 顶层 | `provider` | 当前默认 `google_docs` |
| `google_docs` | `auth_mode` | `oauth`（个人 Gmail）或 `service_account` |
| | `oauth_client_file` / `oauth_token_file` | Desktop OAuth JSON + 授权后 token |
| | `drive_folder_id` | 文档归档文件夹 |
| | `share.role` | 必须为 `reader`（只读） |
| `tencent_docs` | `credentials_file` | 默认 `腾讯开放账号.json` |
| | `share.external_access_policy` | 默认 `publicRead` |
| `kingsoft_docs` | `credentials_file` | 默认 `金山文档凭证.json` |
| | `redirect_uri` | 须与应用后台一致，如 `http://localhost:8080/callback` |
| `defaults` | `content_file` | 默认 `content.example.txt` |
| `output` | `link_prefix` | 终端输出前缀，默认 `link:` |

### 5.2 凭证文件对照

| 平台 | 运行时文件 | 示例模板 | 是否提交 Git |
|------|-----------|----------|--------------|
| Google OAuth | `client_secret_*.json`、`oauth-token.json` | `client_secret.example.json` | 否（本地/共享盘） |
| Google 服务账号 | `docs-verify-*.json` | — | 否 |
| 腾讯文档 | `腾讯开放账号.json` | `腾讯开放账号.example.json` | 否 |
| 金山 KDocs | `金山文档凭证.json` | `金山文档凭证.example.json` | 否 |
| 金山 WPS 365（规划） | `金山文档WPS开发平台应用.json` | — | 否 |

`.gitignore` 已忽略：`.venv/`、`logs/`、`__pycache__/`（凭证文件未忽略，靠人工不提交）。

---

## 6. 已知问题与待办

### 6.1 金山：文档方案 vs 代码实现不一致

| 维度 | 项目文档（README / 方案说明） | 当前代码（kingsoft_doc.py） |
|------|------------------------------|----------------------------|
| 目标平台 | WPS 365 企业云文档 | KDocs 个人开放平台 `developer.kdocs.cn` |
| 凭证文件 | `金山文档WPS开发平台应用.json` | `config.yaml` → `金山文档凭证.json` |
| 阻塞 | 企业租户未开通「云文档」模块 | OAuth 回调超时 / 个人 API 与企业方案未打通 |

**结论**：金山「未通」有两层原因——租户侧模块未开通，且 WPS 365 企业 API 尚未接入代码。后续需二选一或并行：升级租户后接 WPS 365 OpenAPI，或继续验证 KDocs 个人方案。

### 6.2 微软 OneDrive

仅有规划，无 `onedrive_doc.py`；阻塞为 Azure 信用卡验证。

### 6.3 流水线待接入（usage-estimate.md）

1. **文档命名**：传入 `doc_title_prefix`（如 `包名-隐私协议`），替代 `verify-时间戳`。
2. **Drive 文件夹**：按项目/日期归档，避免堆积。
3. **多人共享 OAuth**：10 人共用 1 个 Gmail 时，`oauth-token.json` 放共享位置，建议一人统一授权。
4. **API 配额**：Google 峰值约 960 次/每几天（240 链接 × 4 调用），配额充足；并发建议间隔 0.5~1 秒。

---

## 7. 常见问题速查

| 现象 | 处理 |
|------|------|
| `ModuleNotFoundError: googleapiclient` | 未激活 venv；用 `./publish.sh` 或 `source .venv/bin/activate` |
| `storageQuotaExceeded` | Google 个人账号改用 `auth_mode: oauth` |
| Google `403 access_denied` | OAuth 测试用户未加 Gmail |
| 金山 `403 interface_company_doc` | 企业租户未开通云文档或版本不支持接口集成 |
| 金山「授权超时，未收到回调 code」 | 检查 `redirect_uri` 与开放平台配置、本地 8080 端口 |
| 浏览器未弹出 | 手动复制终端授权 URL |

---

## 8. 与 A-Crush 流水线衔接

```
A-Crush Phase 产出
    → docs/法律协议规范.md 生成协议正文
    → online-doc `./publish.sh 协议.md`（MD 保留格式）
    → 输出 link: URL × 2（隐私 + 用户）
    → App Info.plist / 设置页填链接
```

**Agent 铁则**：处理 online-doc 任务时，先读本总览与 `03_inbox/项目功能对齐索引.md`，再读项目本地 `README.md` / `方案说明.md` / 相关 `.py`。任务结束若产生可跨项目复用的结论，回写 `01_tech_common/` 或 `03_inbox/`。

---

## 9. 全局大脑索引

| 文档 | 位置 | 说明 |
|------|------|------|
| 本总览 | `01_tech_common/online-doc项目总览.md` | 主入口 |
| 能力对齐表 | `03_inbox/项目功能对齐索引.md` | 文件级索引 |
| 用量估算 | 项目 `usage-estimate.md` | API 配额与多人共享 |
| 法律协议规范 | A-Crush `cursor-ios-batch/docs/法律协议规范.md` | 协议正文来源 |
