# 第 7 章：访问认证与安全

## Core Idea

SakuraFrp 的“访问认证”是**浏览器侧**的访问保护：用户第一次访问时看到密码/TOTP 页面，授权后按 IP 缓存。它适合人访问的 Web 页面，不适合作为 API 的 Bearer Token。

## Frameworks Introduced

### 认证层次

| 层次 | 机制 | 适合 | 不适合 |
| --- | --- | --- | --- |
| 网络层 | SakuraFrp 节点/端口 | 所有隧道 | 精细用户权限 |
| SakuraFrp 访问认证 | 密码 / TOTP / 面板授权 | 浏览器访问 Web UI | 非浏览器 API 客户端 |
| IP ACL | `blacklist_ip` / `whitelist_ip` | 固定出口 IP 的运维访问 | 移动/动态 IP 用户 |
| 应用层 | Magpie gateway key、OAuth、JWT | API、Agent | 纯静态网页 |

### 认证模式

| `auth_mode` | 行为 |
| --- | --- |
| `online`（默认） | 密码认证，或通过 SakuraFrp 面板授权 |
| `standalone` | 只接受密码，忽略面板授权 |
| `server` | 不启用密码，只能通过面板授权 |

## Key Concepts

- **授权缓存按客户端 IP**：同一 IP 授权一次后，后续请求免认证；frpc 重启会清空。
- **密码 + TOTP 可组合**：用于 2FA。
- **`auth_time` 默认 `2h`**：未勾选“记住”时的授权有效期。
- **`auth_bypass_intranet`**：允许内网 IP 绕过认证，适合“内网访问”场景。
- **访问认证不是 API key**：API 客户端不会自动完成 HTML 登录流程。

## Mental Models

1. **“访问认证是门卫，不是 API 网关。”** 门卫会给浏览器发登录页，不会给 `curl` 发 Bearer Token。
2. **“IP 缓存是双刃剑。”** 方便，但 NAT/代理后面的所有客户端共享同一授权。
3. **“应用层 key 才是最小权限。”** 能限制模型、账户、预算和 MCP 工具。

## Anti-patterns

- 给 API 开启访问认证，然后奇怪为什么 SDK 收到 302/HTML。
- 把访问认证密码当成 Magpie gateway key。
- 用 `whitelist_ip` 限制一个动态公网 IP，导致自己经常被锁。
- 只开访问认证，不限制应用层 key，导致任何能过门卫的人都能无限调用。

## Code Examples

### 浏览器授权（自动化）
```bash
curl -k -X POST \
  -d 'persist_auth=on' \
  -d 'pw=<认证密码>' \
  -d 'totp=<TOTP 代码，如果需要>' \
  'https://<隧道地址>'
```
`persist_auth=on` 会尽量保持授权；frpc 重启后缓存仍会清空。

### IP ACL（frpc 配置项）
```text
blacklist_ip = 1.2.3.4,10.0.0.0/8
whitelist_ip = 203.0.113.0/24
```
黑名单优先于白名单；设置白名单后，不在名单内的 IP 无法访问。

### Magpie 应用层 key
```bash
curl -fsS 'https://<subdomain>.nyat.app:<remote-port>/v1/models' \
  -H "Authorization: Bearer $MAGPIE_PUBLIC_KEY"
```
## Reference Tables

| 需求 | 推荐 |
| --- | --- |
| 人类浏览器访问管理页 | 访问认证 + 强密码 + TOTP |
| 固定 IP 的运维 API | IP 白名单 + 应用层 key |
| 公开 API 给任意 Agent | 关闭访问认证，使用应用层 key + 预算/模型限制 |
| 需要 2FA 的 Web | `auth_pass` + `auth_totp` |
| 内网免认证 | `auth_bypass_intranet = true`（确认内网可信） |

## Worked Example

Magpie 公网 API 的安全组合：

1. 不在 SakuraFrp 层开访问认证（否则 SDK 无法登录）。
2. Magpie 设置 `lan: true`，确保局域网请求必须带 gateway key。
3. 为远程用途创建专用 key：`access full`、`admin off`、限定模型、设置预算。
4. 如果远程客户端出口 IP 固定，再加 `whitelist_ip`。
5. 在 Magpie 侧监控用量，发现异常先 `rotate` key。

## Key Takeaways

- 访问认证面向浏览器，不面向 API。
- IP ACL 是补充，不是身份系统。
- 应用层 key 才能做到最小权限。
- 任何认证都不能替代“不暴露管理端”。

## Connects To

- 自动 HTTPS → [ch06](ch06-https-domains-and-certificates.md)
- Magpie key → [ch08](ch08-magpie-public-api.md)
- 官方快照 → [08-frpc-auth.md](../references/sources/08-frpc-auth.md)
