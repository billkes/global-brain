# h5-shell 加工 checklist 编组 H · I 增补（20260713）

> 来源：h5-shell-pipeline 产包后加工 checklist 扩展会话。  
> 编排：20 步 · **9 编组**（原 8 编组 19 步）。

## 新增编组

| 编组 | # | 技能路径 | 要点 |
|------|---|----------|------|
| **H** | 19 | `20-编组H-图片体积/SKILL`（目录名 `19-编组H-图片体积`） | 单张 ≤300KB；编组 A 真图后必跑；超限询问用户是否代压 |
| **I** | 20 | `20-编组I-默认首发数据/SKILL` | 首次打开静默 bootstrap；主 Tab 1–3 条；vault 配图 GenerateImage；禁 Welcome/Hub demo 按钮 |

## 推荐顺序（更新）

```
产包兜底 → A → H → B → C → D → I → E → F → G
```

## 编组 I 与编组 D #17 分工

| 项 | #17 编组 D | #20 编组 I |
|----|------------|------------|
| Welcome | 禁 Load demo / Try sample 按钮 | 不在 Welcome 灌数 |
| Hub | 禁 Import Demo 类按钮 | `ensureBootstrapData` 在 continue 后静默写入 |
| 数据 | — | plans/runs 各 1–3 条；`uhfnf_bootstrap_v1` 仅首次 |
| 配图 | — | `h5/assets/{prefix}_vault/`；人像偏好欧洲年轻女性学术场景 |

## 编组 H 流水线配套

- `scripts/batch/image_compress.py` 扫描范围扩展 `h5/assets/**`
- 默认 `MAX_IMAGE_BYTES = 300 * 1024`

## 已更新图谱

- [[2_领域/App-Store-审核风控/h5-shell-加工checklist/SKILL]]
- [[2_领域/App-Store-审核风控/h5-shell-加工checklist/H5壳加工索引模版]]
- [[2_领域/App-Store-审核风控/MOC-App-Store-审核风控]]

## 导航

- 上级：[[1_项目/h5-shell-pipeline/_sessions/索引-流水线]]
- 默认数据 gate：[[2_领域/cursor-ios-batch-流水线/h5-default-seed-bootstrap未挂载-pitfalls-20260713]]
- vault dev 服务：[[_cross/h5-shell-pipeline-vite-bundled-vault配图dev服务-20260713]]
