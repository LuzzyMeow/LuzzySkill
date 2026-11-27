# 第 6 章：HTTPS、域名与证书

## Core Idea

自动 HTTPS 的本质是：**frpc 在公网侧终止 TLS，再以明文 HTTP 访问本地服务**。它解决的是“本地只有 HTTP，但公网客户端要求 HTTPS”的问题，不是给所有隧道无脑加一层 TLS。

## Frameworks Introduced

### 是否启用自动 HTTPS

| 本地服务 | 建议 | 原因 |
| --- | --- | --- |
| 普通 HTTP Web/API（国内节点） | 必须启用 | 浏览器/客户端要求 HTTPS |
| 普通 HTTP Web/API（海外节点） | 按需 | 没有强制 HTTPS 时可不开 |
| 已经是 HTTPS 的 Web | 不要启用 | 会变成 TLS 套 TLS |
| 游戏联机 | 不要启用 | 非 HTTP 流量，可能破坏协议 |
| 远程桌面 | 不要启用 | RDP 自己处理加密 |
| 非 HTTP 但需要 TLS 包裹 | 启用 + `auto_https_mode=passthrough` | 只套 TLS，不改数据包 |

### 域名与证书来源
```text
自动 HTTPS + 绑定 nyat.app 子域
  → frpc 从 SakuraFrp 服务端加载该子域的证书
  → 客户端看到受信任的 HTTPS

自动 HTTPS + 自定义域名
  → frpc 在工作目录查找 <domain>.crt / <domain>.key
  → 找不到则生成自签名证书（客户端会报错）
```
## Key Concepts

- **`auto_https = auto`**：frpc 使用节点域名或已绑定子域的证书。
- **`auto_https = <域名列表>`**：frpc 尝试加载工作目录下对应 `<domain>.crt` / `<domain>.key`。
- **`auto_https_mode`**：`http`（HTTP 反代）、`passthrough`（TCP over TLS）、`https`（HTTPS 反代，较新版本）。
- **工作目录**：Windows 启动器是 `%PROGRAMDATA%\SakuraFrpService\FrpcWorkingDirectory`；Linux systemd 示例是 `/usr/local/etc/natfrp`；Docker 默认 `/run/frpc`。
- **HSTS**：`nyat.app` 已加入 HSTS Preload，浏览器会强制 HTTPS；不要试图让用户“点继续访问 HTTP”。

## Mental Models

1. **“自动 HTTPS 是反向代理，不是证书自动续期服务。”** 证书来源仍是 SakuraFrp 或你提供的文件。
2. **“证书只认域名。”** 文件必须匹配访问域名；用 IP 访问会证书不匹配。
3. **“TLS 套 TLS 一定出问题。”** 本地 HTTPS 再加自动 HTTPS，Nginx/Apache 会报明文请求打到 HTTPS 端口。
4. **“域名绑定后要重启 frpc。”** 只改面板不重启，frpc 仍用旧配置。

## Anti-patterns

- 本地服务已是 HTTPS，还在面板开自动 HTTPS。
- 自定义证书文件名写成 `server.crt`，但访问域名是 `api.example.com`，frpc 找不到。
- 把证书放在启动器安装目录，而不是 `FrpcWorkingDirectory`。
- 刚绑定 `nyat.app` 就断言失败；证书签发可能需要几分钟。

## Code Examples

### 绑定 `nyat.app` 子域

1. 打开 `https://www.natfrp.com/tunnel/domain`。
2. 申请一个免费 `nyat.app` 子域（二级部分不可自定义）。
3. 在隧道编辑页把子域绑定到 HTTP/HTTPS 或带自动 HTTPS 的 TCP 隧道。
4. 自动 HTTPS 选择 `自动`。
5. 重启 frpc。
6. 用 `https://<subdomain>.nyat.app:<remote-port>` 访问。

### 验证证书
```bash
curl -vI 'https://<subdomain>.nyat.app:<remote-port>/' 2>&1 | grep -E 'subject:|issuer:|SSL certificate'
```
### 自定义证书
```text
工作目录/
  api.example.com.crt
  api.example.com.key
```
证书必须是 nginx 格式，`.crt` 可包含完整链；把中间 CA 追加到 `.crt`，中间空一行。改完后停止隧道、替换文件、重启 frpc。

## Reference Tables

| 现象 | 含义 | 处理 |
| --- | --- | --- |
| `Nyat APP SSL 证书签发中, 请稍后重试` | 证书还没签发完 | 等几分钟再试 |
| 浏览器证书不受信任 | 用了自签名证书 | 配置匹配域名的正式证书 |
| `The plain HTTP request was sent to HTTPS port` | 本地服务已是 HTTPS | 关闭自动 HTTPS，改 TCP 直通 |
| `ssl_error_no_cypher_overlap` | TLS 版本/加密套件不匹配 | 检查本地服务与客户端 TLS 配置 |
| 域名解析到节点但 502 | 域名/隧道/本地服务不匹配 | 查隧道绑定和本地端口 |

## Worked Example

本地 Magpie 是 HTTP，监听 `3425`：

1. 创建 TCP 隧道，本地 IP 填 `<LAN_IP>`，本地端口 `3425`。
2. 自动 HTTPS 选 `自动`。
3. 绑定 `magpie-<random>.nyat.app`。
4. 重启 frpc。
5. 访问 `https://magpie-<random>.nyat.app:<remote-port>/v1/models`，不带 key 应返回 Magpie 的 401，说明 TLS 已通、应用层鉴权也在工作。

## Key Takeaways

- 自动 HTTPS 只适用于“本地 HTTP、公网 HTTPS”。
- `nyat.app` 免费、带 HSTS，必须用 HTTPS。
- 自定义证书放 frpc 工作目录，文件名匹配域名。
- 域名绑定后必须重启 frpc。

## Connects To

- 隧道类型 → [ch05](ch05-tunnels-and-nodes.md)
- 访问认证 → [ch07](ch07-access-auth-and-security.md)
- Magpie 实操 → [ch08](ch08-magpie-public-api.md)
- 官方快照 → [09-frpc-ssl.md](../references/sources/09-frpc-ssl.md)、[14-auto-https.md](../references/sources/14-auto-https.md)
