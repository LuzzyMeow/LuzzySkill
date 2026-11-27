# 第 5 章：隧道类型与节点选择

## Core Idea

隧道类型决定“节点如何理解流量”，节点决定“从哪里进入公网”。选错类型会出现协议不匹配、域名不生效或备案问题；选错节点会出现无法访问、速度差或封号风险。

## Frameworks Introduced

### 隧道类型表

| 类型 | 默认远程端口 | 是否需要域名 | 适用 |
| --- | ---: | --- | --- |
| `TCP` | 自定义 | 否 | HTTP/HTTPS、SSH、RDP、游戏、任意 TCP |
| `UDP` | 自定义 | 否 | 游戏、DNS、任意 UDP |
| `HTTP` | 80（备用 8080/8880） | 是 | 本地 HTTP Web/API |
| `HTTPS` | 443（备用 8443） | 是 | 本地 HTTPS Web/API |
| `WOL` | 无 | 否 | 网络唤醒 |
| `ETCP` / `EUDP` | 自定义 | 否 | 加密/特殊场景，按面板说明 |

### 选择流程
```text
本地服务是 HTTP？
  ├─ 是 → 域名已备案/使用海外节点？ → HTTP 隧道（或 TCP + 自动 HTTPS）
  └─ 否 → 本地是 HTTPS？
        ├─ 是 → TCP 直通
        └─ 否 → TCP（游戏/RDP/SSH）或 TCP + auto_https_mode=passthrough
```
## Key Concepts

- **HTTP(S) 隧道**：节点按 HTTP(S) 协议处理，必须绑定域名；本地协议必须匹配。
- **TCP 隧道**：节点只转发字节流；可以承载 HTTP，但需要自己处理 TLS。
- **大陆节点限制**：HTTP over TCP 在大陆节点被禁止，必须用非大陆节点；HTTP(S) 隧道在大陆节点要求 ICP 备案域名。
- **域名数量**：HTTP(S) 隧道最多 3 个域名，不支持通配符。
- **HTTP + HTTPS 同节点**：同一域名的 HTTP 和 HTTPS 隧道必须在同一节点，否则重定向/证书可能异常。
- **Cloudflare**：代理 SSL 模式必须与隧道类型匹配，否则 502/503。

## Mental Models

1. **“HTTP 隧道是节点帮你看 HTTP；TCP 隧道是节点只搬字节。”**
2. **“域名不是装饰，是 HTTP(S) 隧道的入口地址。”**
3. **“大陆节点不是万能入口。”** 没有备案的域名不要选大陆 HTTP(S)。
4. **“游戏服务器先看节点资格。”** 公开游戏只能用专用节点。

## Anti-patterns

- 本地是 HTTPS，却创建 HTTP 隧道：协议不匹配。
- 本地是 HTTP，却创建 HTTPS 隧道：节点期待 TLS，本地不会说 TLS。
- 公开游戏服务器用普通节点：可能封号且不退款。
- 给 HTTP(S) 隧道配一个未备案的大陆域名：访问会被阻断。

## Code Examples

### 查看节点
```bash
curl -sS https://api.natfrp.com/v4/nodes \
  -H "Authorization: Bearer $NATFRP_TOKEN"
```
### 创建 TCP 隧道（OpenAPI）
```bash
curl -sS -X POST https://api.natfrp.com/v4/tunnels \
  -H "Authorization: Bearer $NATFRP_TOKEN" \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode 'name=magpie-public' \
  --data-urlencode 'type=tcp' \
  --data-urlencode 'node=<NODE_ID>' \
  --data-urlencode 'local_ip=<LAN_IP>' \
  --data-urlencode 'local_port=3425' \
  --data-urlencode 'remote=<REMOTE_PORT>'
```
### 创建 HTTP 隧道（需域名）
```bash
curl -sS -X POST https://api.natfrp.com/v4/tunnels \
  -H "Authorization: Bearer $NATFRP_TOKEN" \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode 'name=my-web' \
  --data-urlencode 'type=http' \
  --data-urlencode 'node=<NODE_ID>' \
  --data-urlencode 'local_ip=<LAN_IP>' \
  --data-urlencode 'local_port=8080' \
  --data-urlencode 'remote=<SUBDOMAIN>.nyat.app'
```
## Reference Tables

| 场景 | 隧道类型 | 自动 HTTPS | 备注 |
| --- | --- | --- | --- |
| 本地 HTTP Web | TCP 或 HTTP | TCP 时开；HTTP 类型按面板 | 海外节点更简单 |
| 本地 HTTPS Web | TCP 或 HTTPS | 关 | 不要 TLS 套 TLS |
| SSH | TCP | 关 | 用端口访问 |
| RDP | TCP | 关 | 不建议公开暴露 |
| 游戏（非公开） | TCP/UDP | 关 | 按游戏协议 |
| 公开游戏服务器 | TCP/UDP | 关 | 必须专用节点 |
| Magpie API | TCP | 开 | 目标用局域网 IP |

## Worked Example

本地 Magpie 是 HTTP，监听 `3425`，需要公网 HTTPS：

1. 选择 **TCP** 隧道。
2. 节点选非大陆（HTTP over TCP 限制）。
3. 本地 IP 填局域网 IP，不是 `127.0.0.1`。
4. 远程端口填一个可用端口。
5. 开启自动 HTTPS，绑定 `nyat.app` 子域。
6. 客户端访问 `https://<subdomain>.nyat.app:<remote-port>/v1`。

## Key Takeaways

- 先看本地协议，再选隧道类型。
- HTTP(S) 隧道必须域名；TCP 只需端口。
- 大陆节点有 ICP 和 HTTP-over-TCP 限制。
- 公开游戏服务器只能用专用节点。

## Connects To

- 自动 HTTPS → [ch06](ch06-https-domains-and-certificates.md)
- Magpie 实操 → [ch08](ch08-magpie-public-api.md)
- OpenAPI 创建隧道 → [ch09](ch09-openapi-automation.md)
