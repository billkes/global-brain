# h5_oc_shell · Welcome canon 与 monolith 软警告（20260709）

## Welcome hard audit

- 必须匹配字面 `function renderWelcome() {`；`U.renderWelcome = function ()` **不通过**。
- trust bullets：`welcome-trust` 后紧跟 `<li`，或正文含 ≥2 个裸 `<li>`（带 class 的 `<li class=…>` 时 `plain_li` 计数为 0，易误报）。
- 建议：`function renderWelcome()` + `<ul class="welcome-trust">` + 裸 `<li>…</li>`。

## monolith + legal_bundled

- `h5VaultPattern=h5_monolith` 时 entry + `*_legal_bundled.js` 会触发「vault 含 2 个文件」**软警告**，不阻塞。
- Legal 仍须 `sync_h5_legal_bundled.py`；entry 在 core 前加载 bundled。

## OC 壳

- 冷启动 `loadRequest(h5EntryUrl)`；LaunchVeil 同占位图直至 `shellReady`。
- Bridge：`messageHandlers.{prefix}` + `app-callback://` query flatten + numeric codes。

## 导航

- [[MOC-cursor-ios-batch-流水线]]
- [[1_项目/A-Crush/cursor-ios-batch/_sessions/Hathoo/cursor-ios-batch-Hathoo-OC-build-agent-20260709]]
