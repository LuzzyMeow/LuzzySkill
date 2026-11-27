# 第 10 章：故障排查

## Core Idea

按层排查，不要一上来改配置。顺序是：**控制面 → 进程 → 传输 → TLS/域名 → 应用认证**。每层都有可观察证据，找到第一处断点再动手。

## Frameworks Introduced

### 分层排查表

| 层 | 问题 | 证据 | 处理 |
| --- | --- | --- | --- |
| 控制面 | 隧道不存在/被锁/节点不对 | 面板/`GET /v4/tunnels` | 修正隧道或解锁 |
| 进程 | frpc 没跑/重复跑 | `systemctl status`、进程列表、日志 | 启动或停掉重复实例 |
| 传输 | 502/连接超时 | frpc 日志、`curl` 局域网地址 | 修本地 IP/端口/防火墙 |
| TLS/域名 | 证书错误、域名不生效 | `curl -vI`、面板域名状态 | 修自动 HTTPS/证书/绑定 |
| 应用认证 | 401/403/登录页 | 响应 body/状态码 | 修 gateway key 或访问认证 |

## Key Concepts

- **401 不一定是隧道坏了**：Magpie 的 401 可能说明请求已经到达应用，只是缺 key。
- **502 通常是 frpc 到本地服务失败**：本地服务没监听、IP 错、端口错、防火墙。
- **证书错误要看证书 CN/SAN**：访问域名必须与证书匹配。
- **HSTS 不能绕过**：`nyat.app` 已预加载，必须用 HTTPS。
- **重复隧道会产生随机故障**：systemd 和手工命令同时跑同一 ID。

## Mental Models

1. **“先证明链路通，再证明认证对。”** 先看 502/连接，再看 401/403。
2. **“401 是朋友，502 是敌人。”** 401 说明应用活着；502 说明没到应用。
3. **“日志比猜测快。”** frpc 日志通常直接给出连接失败原因。
4. **“一次只改一个变量。”** 同时改域名、证书、端口，无法定位。

## Anti-patterns

- 看到 401 就重启 frpc，实际是 Magpie key 问题。
- 看到证书错误就关闭自动 HTTPS，可能是本地服务本来就是 HTTPS。
- 在多个终端启动同一隧道，然后怪节点不稳定。
- 把 `curl -k` 当成生产方案；它只适合临时排查自签名证书。

## Code Examples

### 本机到局域网
```bash
curl -v "http://<LAN_IP>:3425/api/hello"
```
### 公网 TLS
```bash
curl -vI "https://<subdomain>.nyat.app:<remote-port>/" 2>&1 | \
  grep -E 'HTTP/|subject:|issuer:|SSL certificate|error'
```
### frpc 日志
```bash
journalctl -u 'frpc@<TOKEN>:<TUNNEL_ID>' -n 100 --no-pager
```
Windows：
```powershell
Get-Content "$env:PROGRAMDATA\SakuraFrpService\Logs\*.log" -Tail 100
```
### 检查重复隧道
```bash
systemctl list-units 'frpc@*'
ps aux | grep '[f]rpc'
```
## Reference Tables

| 现象 | 最可能原因 | 处理 |
| --- | --- | --- |
| `401 no API key was sent` | 请求来自非回环，但没带 key | 加 `Authorization: Bearer` |
| `401` key 无效 | key 未启用/过期/复制错 | `magpie gateway-key list`，重新 issue |
| `403` | IP ACL/访问认证拒绝 | 检查 `whitelist_ip`、访问认证 |
| `502 Bad Gateway` | frpc 到本地服务失败 | 查本地 IP/端口、服务监听、防火墙 |
| `504` | 本地服务超时 | 查服务负载/上游超时 |
| 证书不受信任 | 自签名/域名不匹配 | 配置正式证书或绑定 `nyat.app` |
| `The plain HTTP request was sent to HTTPS port` | 本地 HTTPS + 自动 HTTPS | 关闭自动 HTTPS |
| `503` Cloudflare | SSL 模式与隧道类型不匹配 | 改 Cloudflare SSL 模式 |
| 域名打不开 | 绑定未生效/端口错/HSTS | 用 `https://`，查面板绑定 |
| 隧道频繁断 | 重复实例/网络抖动 | 停重复实例，查日志 |

## Worked Example

公网 Magpie 返回 502：

1. `curl http://<LAN_IP>:3425/api/hello`：如果失败，问题在本机/防火墙，不在 SakuraFrp。
2. 如果局域网成功，`curl https://<subdomain>.nyat.app:<port>/api/hello`：如果 502，问题在 frpc→本地这一段。
3. 看 frpc 日志：`connect refused` 说明端口错；`timeout` 说明防火墙/路由；`no route` 说明 IP 错。
4. 修正后重启 frpc，重新测试 401/200。

## 安全事件处理

如果怀疑 key 泄露：

1. SakuraFrp 访问密钥：面板重置，重启所有 frpc。
2. Magpie gateway key：`magpie gateway-key list` 找到 ID，`rotate <id>` 或 `remove <id>`。
3. 检查 Magpie Usage/Requests 是否有异常调用。
4. 检查 frpc/系统日志是否有陌生 IP。
5. 不要只改密码而不撤销旧 key。

## Key Takeaways

- 先分层，再看状态码。
- 401 说明应用可达；502 说明链路断。
- 日志是第一证据。
- 密钥泄露要撤销，不只是改密码。

## Connects To

- Magpie 实操 → [ch08](ch08-magpie-public-api.md)
- HTTPS/证书 → [ch06](ch06-https-domains-and-certificates.md)
- 访问认证 → [ch07](ch07-access-auth-and-security.md)
