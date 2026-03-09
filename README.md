# 药械行数智化部署全攻略：火山引擎 x 飞书 x OpenClaw

本指南为“药博士”及药械行后续多机部署、维护量身打造，涵盖配置、模型对接、技能开发与调试的核心知识。

---

## 1. 火山引擎 (Volcengine Ark) 对接与优化

### 核心概念
*   **API Key**：访问火山引擎 Ark 平台的凭证。
*   **Endpoint ID (接入点)**：在 Ark 控制台部署模型后生成的唯一标识（格式如 `ep-2026...`）。
*   **模型选择**：
    *   **推理/代码**：推荐 `doubao-seed-2.0-pro`（强推理）或 `doubao-seed-2.0-code`（代码/逻辑）。
    *   **生图**：`doubao-seedream`（即 `high_aes_general_v20_l`），需确保 `size` 参数为字符串（如 `"2048x2048"`）。

### 最佳实践
*   **Base URL**：`https://ark.cn-beijing.volces.com/api/v3`
*   **SDK 升级**：务必使用 `volcengine-python-sdk >= 4.0.43` 以获得可靠的请求重试机制。
*   **配置路径**：在 OpenClaw 中，推荐将密钥配置在 `models.providers.ark` 下，而非根目录。

---

## 2. 飞书 (Feishu) 机器人集成

### 连接模式：WebSocket (推荐)
*   **优势**：无需公网 IP 或域名，可穿透防火墙/内网，实时性高。
*   **配置项**：在 Feishu 开发者后台启用“使用长连接接收事件”。

### 权限与作用域
*   **核心权限 (必选)**：
    *   `im:message` (发送消息)
    *   `im:message.p2p_msg:readonly` (接收私聊消息)
    *   `im:message.group_at_msg:readonly` (接收群聊 @ 消息)
*   **文件与云文档**：
    *   机器人默认没有“我的空间”，必须先由用户将文件夹/文档**共享**给机器人。
    *   Wiki 访问需将机器人加入对应的知识库空间，仅有 API 权限是不够的。

---

## 3. OpenClaw 架构与配置

### 配置文件优先级
1.  `~/.openclaw/openclaw.json` (核心 JSON 配置)
2.  `~/.openclaw/.env` (环境变量，适合存放敏感 Key)
3.  `~/.openclaw/workspace/env.sh` (Shell 环境，适合原生技能调用)

### 技能 (Skills) 运行机制
*   **技能定义**：一个包含 `SKILL.md` 的文件夹即为一个技能。
*   **语义发现**：OpenClaw 会根据用户提问的语义，动态选择匹配的技能注入上下文。
*   **技能热加载**：默认监听 `SKILL.md` 变化。若手动新增技能建议执行：
    `systemctl --user restart openclaw-gateway`

---

## 4. 调试与排查 (Troubleshooting)

### Agent “不知道”技能怎么办？
1.  **检查描述**：`SKILL.md` 的 `description` 是否包含提问关键词？
2.  **检查加载**：日志中是否有 `[gateway] Registered ... tool`？
3.  **检查路径**：确保 `node`、`python3` 在系统路径中（建议在 `/usr/local/bin` 创建软链接）。
4.  **Trace 日志**：通过 `journalctl --user -u openclaw-gateway -f` 观察 System Prompt 是否包含了技能定义。

### 常见错误修复
*   **Cannot find module**：通常是 `pnpm` 隔离机制导致，需在技能目录下或全局手动补全依赖。
*   **XDG_RUNTIME_DIR**：在 root 下运行 systemctl 命令前必须执行 `export XDG_RUNTIME_DIR=/run/user/0`。

---

## 5. 药械行专用部署清单 (Checklist)
- [ ] 安装 `volcengine-python-sdk` 及其生图相关扩展。
- [ ] 在 `openclaw.json` 中配置 `nativeSkills: true`。
- [ ] 配置 `TAVILY_API_KEY` 以启用实时联网搜索。
- [ ] 配置飞书 `appId` 和 `appSecret` 并确认权限。
- [ ] 确保 `/usr/local/bin/node` 软链接存在，以支持 `agent-browser`。

---
*整理日期：2026-03-09*
*适用环境：OpenCloudOS / Ubuntu / Debian*
