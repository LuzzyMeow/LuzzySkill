# 术语表

| 术语 | 说明 |
| --- | --- |
| 内网穿透 | 通过公网中继节点，把外部连接转发到本地或局域网服务的技术。 |
| SakuraFrp / 樱花内网穿透 | 本项目使用的内网穿透服务，面板域名 `natfrp.com`，文档 `doc.natfrp.com`。 |
| frpc | 运行在用户侧的客户端进程，连接 SakuraFrp 节点并把流量转发到本地服务。 |
| frps | 运行在节点侧的服务端进程；用户通常只接触 frpc 和面板。 |
| 节点（node） | 提供公网入口的中继服务器。节点有地区、线路、带宽和用途限制。 |
| 隧道（tunnel） | 一条“公网入口 → 本地服务”的映射配置，有唯一隧道 ID。 |
| 访问密钥（Token） | 面板用户页中的客户端登录密钥，用于 frpc 认证；不是账户密码。 |
| 隧道 ID | 面板创建隧道后分配的数字 ID，用于 `frpc -f Token:ID`。 |
| 启动目标 | `-f` 中冒号后的部分，可以是隧道 ID（如 `114514`）或带 `n` 前缀的节点 ID（如 `n233`）。 |
| TCP 隧道 | 原样转发 TCP 流量，可承载 HTTP/HTTPS/SSH/RDP/游戏等；需要自定义远程端口。 |
| HTTP / HTTPS 隧道 | 由 SakuraFrp 按 HTTP(S) 协议处理的隧道，通常需要绑定域名；HTTP(S) 类型要求本地协议匹配。 |
| 自动 HTTPS | frpc 在公网侧终止 TLS，再以明文 HTTP 访问本地服务；适合“本地只有 HTTP、公网需要 HTTPS”的 Web/API。 |
| `auto_https_mode` | 自动 HTTPS 的工作模式：`http`、`passthrough`、`https`；非 HTTP 流量常用 `passthrough`。 |
| 子域绑定 | 把 SakuraFrp 提供的免费 `nyat.app` 子域绑定到 HTTP/HTTPS 隧道。 |
| `nyat.app` | SakuraFrp 提供的免费二级域名后缀，已启用 HSTS Preloading，必须用 HTTPS。 |
| HSTS | HTTP Strict Transport Security；浏览器强制使用 HTTPS，不能靠忽略证书错误绕过。 |
| 访问认证 | SakuraFrp 的浏览器侧访问保护，支持密码、TOTP 或面板授权，不是 API Bearer Token。 |
| TOTP | 基于时间的一次性密码，常用于访问认证的第二因素。 |
| Remote Management V2 | 启动器 3.0+ 的远程管理协议，端到端加密，替代把 WebUI 暴露到公网。 |
| 启动器 WebUI | 启动器的本地管理网页；官方明确禁止公网暴露或通过 frp 转发。 |
| OpenAPI v4 | SakuraFrp 的 HTTP API，基础地址 `https://api.natfrp.com/v4`，使用访问密钥作 Bearer Token。 |
| `UserToken` | OpenAPI 的 HTTP Bearer 认证方案。 |
| `UserTokenPost` | OpenAPI 的查询参数认证方案，参数名 `token`。 |
| Magpie | 本地 LLM 网关，统一代理 OpenAI、Anthropic、Gemini 等模型提供方。 |
| Magpie Gateway | Magpie 的本地 HTTP 网关，默认 `127.0.0.1:3425`，端口可在 `settings.json` 的 `port` 修改。 |
| Gateway key | 从其他电脑访问 Magpie 时使用的用户网关密钥；与 SakuraFrp 访问密钥完全不同。 |
| `lanKey` | Magpie `settings.json` 中局域网共享使用的密钥；属于敏感信息，不应输出或提交。 |
| `lan: true` | Magpie 的“在局域网共享”开关；关闭时局域网 IP 不会接受连接。 |
| OpenAI 兼容接口 | Magpie 暴露的 `/v1/chat/completions`、`/v1/responses`、`/v1/models` 等接口。 |
| 路由组（routing group） | Magpie 内把多个模型/提供方组合成一个模型名的配置；`/v1/models` 会返回组名。 |
| 只读 key | Magpie `access <id> read-only` 的 key，只能读配额/用量，不能调用模型或 MCP；推理端点不能用只读 key。 |
| `admin off` | Magpie key 的管理权限关闭，避免 key 访问 `/v1/magpie/admin/`。 |
| 预算/配额 | Magpie key 可按 tokens、费用、时间窗口限制用量，适合对外暴露的专用 key。 |
| ICP 备案 | 中国大陆网站的备案要求；大陆节点的 HTTP(S) 隧道通常要求已备案域名。 |
| 专用节点 | 允许公开游戏服务器的节点，判断条件为 `(flag & 2048) != 0` 或名称含 `多线`。 |
