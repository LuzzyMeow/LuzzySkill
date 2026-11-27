---
name: luzzy-sakura-frp
description: SakuraFrp（樱花内网穿透）实操技能：选择 frpc CLI、Windows 启动器或 OpenAPI，配置 TCP/HTTP(S) 隧道、nyat.app 免费域名与自动 HTTPS、访问认证、systemd 服务，并把本地 Magpie 网关安全暴露为公网 API。适用于 natfrp、frpc、SakuraFrp、内网穿透、端口映射、远程访问本地服务等任务。
version: 1.0.0
---

# SakuraFrp 内网穿透与 Magpie 公网 API

## 适用范围

用于以下任务：

- 判断该用 **frpc CLI**、**Windows 启动器**，还是 **SakuraFrp OpenAPI v4**。
- 在 Windows、Linux、macOS、Docker 或 OpenWrt 上安装并运行 SakuraFrp。
- 创建 TCP/HTTP/HTTPS 隧道，绑定免费 `nyat.app` 域名并启用自动 HTTPS。
- 配置访问认证、IP 白名单、多个隧道、多个节点和 systemd 开机自启。
- 把本机或局域网中的 HTTP API（尤其是 Magpie 的 OpenAI 兼容网关）安全地提供给远程客户端。
- 排查 401、403、502、证书错误、域名未生效、隧道重复启动等问题。

## 前置条件

| 依赖 | 必需 | 用途 | 缺失时的表现 |
| --- | --- | --- | --- |
| `frpc`（SakuraFrp 分发版） | 是 | 启动隧道 | `frpc: command not found` |
| SakuraFrp 账户与访问密钥 | 是 | 登录节点 | `frpc` 报认证失败 |
| Magpie（仅 Magpie 章节） | 否 | 本地 LLM 网关 | `curl 127.0.0.1:3425/api/hello` 失败 |
| `curl` | 是 | 验证 HTTP/HTTPS | 无法执行示例检查 |
| `systemctl`（Linux） | 否 | 守护进程 | 仅影响 systemd 章节 |
| PowerShell 5+（Windows） | 否 | 启动器/服务检查 | 仅影响 Windows 示例 |

## 先判三件事

1. **接口形态**：SakuraFrp 没有单独的 “Agent CLI” 产品。可自动化的是 `frpc` 命令行、启动器核心服务命令，以及 OpenAPI v4 HTTP 接口。它们的分工见 [ch01](chapters/ch01-interface-selection.md)。
2. **流量形态**：本地服务是普通 HTTP、已经是 HTTPS，还是非 HTTP（游戏、RDP、SSH）？这决定用 TCP 还是 HTTP(S) 隧道，以及是否应开启自动 HTTPS。
3. **认证位置**：SakuraFrp 的 `访问认证` 是浏览器密码/TOTP/IP 授权，不是 API Bearer Token。API 客户端通常应在应用层认证（如 Magpie gateway key），必要时再加 IP 白名单。

## 快速决策

| 场景 | 推荐路径 | 入口 |
| --- | --- | --- |
| Windows 上人工安装、点点鼠标 | 启动器 GUI | [ch04](chapters/ch04-windows-launcher-and-remote.md) |
| Windows 无登录自启、远程管理 | 启动器系统服务 + Remote Management V2 | [ch04](chapters/ch04-windows-launcher-and-remote.md) |
| Linux 服务器、容器、CI/Agent | `frpc` + systemd 或前台进程 | [ch03](chapters/ch03-frpc-cli-and-config.md) |
| 程序化创建/修改/删除隧道 | OpenAPI v4 | [ch09](chapters/ch09-openapi-automation.md) |
| 本地普通 HTTP API 需要公网 HTTPS | TCP 隧道 + 自动 HTTPS + 绑定域名 | [ch06](chapters/ch06-https-domains-and-certificates.md) |
| 本地服务本身已是 HTTPS | TCP 直通；不要开自动 HTTPS | [ch06](chapters/ch06-https-domains-and-certificates.md) |
| 把 Magpie 暴露给远程客户端 | TCP → 局域网 IP + 自动 HTTPS + 专用 gateway key | [ch08](chapters/ch08-magpie-public-api.md) |

## 标准工作流

1. 在面板取得**访问密钥**（`Token`）和目标**隧道 ID**；不要把密钥写进技能文件、仓库或日志。
2. 按运行平台选择 frpc 或启动器，并确认版本；官方建议 SakuraFrp 分发的 `0.51.0-sakura-14` 或更新版本。
3. 在面板创建隧道：确定类型、节点、本地 IP、本地端口和远程端口/域名。
4. 若是普通 HTTP 服务：选择 TCP 隧道，目标指向局域网 IP，开启自动 HTTPS，绑定免费 `nyat.app` 子域。
5. 启动 frpc：`frpc -f "$NATFRP_TOKEN:$TUNNEL_ID"`；或由启动器/系统服务启动。
6. 按“本机 → 局域网 → 公网”的顺序验证；每一步都检查认证是否按预期生效。
7. 对外只暴露业务 API；管理界面、调试端口、启动器 WebUI 一律不公开。

## 不可违反的安全规则

- **绝不把启动器 WebUI 暴露到公网或通过 frp 转发**。官方手册明确要求使用 Remote Management V2。
- **不要把 `127.0.0.1` 当作“安全”的公网隧道目标**。frpc 与本地服务同机时，目标写回环地址会让服务把请求当成可信本机请求，可能绕过应用层鉴权。Magpie 场景应使用局域网 IP，并确认 `lan: true`。
- **不要把访问密钥、gateway key、`lanKey`、TOTP secret 写进技能、README、示例或命令历史**。示例统一使用环境变量或占位符。
- **本地服务已是 HTTPS 时不要开启自动 HTTPS**，否则会出现 TLS 套 TLS，典型报错是 `The plain HTTP request was sent to HTTPS port`。
- **公开游戏服务器只能使用专用节点**：节点 `flag` 满足 `(flag & 2048) != 0`，或节点名含 `多线`；`三线` 不算 `多线`。用途不明时不要替用户创建隧道。
- **不要在多个 systemd unit、多个 frpc 实例或启动器中重复启动同一隧道**，会造成不可预期的冲突。

## 章节目录

| 章节 | 主题 |
| --- | --- |
| [ch01 接口选择](chapters/ch01-interface-selection.md) | frpc、启动器、OpenAPI 的能力边界与选择 |
| [ch02 凭据与安装](chapters/ch02-install-and-credentials.md) | 访问密钥、Windows/Linux/macOS/Docker 安装 |
| [ch03 frpc CLI 与配置](chapters/ch03-frpc-cli-and-config.md) | `-f`、环境变量、配置文件、多隧道/多节点 |
| [ch04 Windows 启动器与远程管理](chapters/ch04-windows-launcher-and-remote.md) | 服务模式、CLI 开关、配置目录、Remote V2 |
| [ch05 隧道类型与节点](chapters/ch05-tunnels-and-nodes.md) | TCP/HTTP/HTTPS、端口、节点与大陆限制 |
| [ch06 HTTPS、域名与证书](chapters/ch06-https-domains-and-certificates.md) | `nyat.app`、自动 HTTPS、自定义证书、HSTS |
| [ch07 访问认证与安全](chapters/ch07-access-auth-and-security.md) | 密码/TOTP/IP 授权、IP ACL、密钥分离 |
| [ch08 Magpie 公网 API 实操](chapters/ch08-magpie-public-api.md) | 从 gateway key 到公网 URL 的完整样例 |
| [ch09 OpenAPI 自动化](chapters/ch09-openapi-automation.md) | API v4 认证、端点、创建隧道与 AI 规则 |
| [ch10 故障排查](chapters/ch10-troubleshooting.md) | 401/403/502、证书、域名、重复隧道 |

## 主题索引

| 关键词 | 去读 |
| --- | --- |
| 访问密钥、Token、忘记密码 | [ch02](chapters/ch02-install-and-credentials.md) |
| `frpc -f`、TUI、`frpc.ini`、环境变量 | [ch03](chapters/ch03-frpc-cli-and-config.md) |
| Windows 服务、`SakuraFrpService.exe`、`--install` | [ch04](chapters/ch04-windows-launcher-and-remote.md) |
| 远程管理、E2E、TOTP、WebUI | [ch04](chapters/ch04-windows-launcher-and-remote.md) |
| TCP、HTTP、HTTPS、ETCP、节点、大陆/海外 | [ch05](chapters/ch05-tunnels-and-nodes.md) |
| 自动 HTTPS、`auto_https_mode`、证书、`nyat.app`、HSTS | [ch06](chapters/ch06-https-domains-and-certificates.md) |
| 访问认证、`auth_pass`、`auth_totp`、IP 白名单 | [ch07](chapters/ch07-access-auth-and-security.md) |
| Magpie、gateway key、`/v1/models`、公网 API | [ch08](chapters/ch08-magpie-public-api.md) |
| OpenAPI、`/v4/tunnels`、Bearer、`important_warning_for_ai` | [ch09](chapters/ch09-openapi-automation.md) |
| 401、403、502、证书错误、域名未生效 | [ch10](chapters/ch10-troubleshooting.md) |

## 支持文件

- [glossary.md](glossary.md)：SakuraFrp 与 Magpie 术语表。
- [patterns.md](patterns.md)：可复用的配置与安全模式。
- [cheatsheet.md](cheatsheet.md)：常用命令与排错速查。
- [references/sources/00-source-index.md](references/sources/00-source-index.md)：官方文档快照索引。
- [references/practical/magpie-public-api-walkthrough.md](references/practical/magpie-public-api-walkthrough.md)：Magpie 公网 API 的完整实操样例。
- [notice-source.md](notice-source.md)：上游来源、版本、许可与本地变更说明。

## 验证与限制

- 官方文档快照抓取于 2026-11-25（Asia/Shanghai）；上游页面可能变化，执行前应再次核对链接。
- 本技能**没有**替用户实际创建公网隧道、没有改动路由器/防火墙、没有验证任何第三方证书链；相关验证应标记 `NOT_RUN`，直到在目标环境实际执行。
- 不要把本技能中的示例域名、端口、路径当作生产配置；它们都是占位符。
- 官方文档的版权与许可归 SakuraFrp / Magpie 各自权利人所有；本地快照仅用于检索与审计，详见 [notice-source.md](notice-source.md)。
