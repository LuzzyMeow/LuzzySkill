# 可复用模式

## 模式 1：本地 HTTP API → 公网 HTTPS

**问题**：本地服务只监听 HTTP，远程客户端要求 HTTPS。

**做法**：创建 TCP 隧道，目标写局域网 IP 和端口；在面板开启自动 HTTPS 并绑定 `nyat.app` 子域；客户端访问 `https://<subdomain>.nyat.app:<remote-port>`。

**代价**：frpc 在公网侧终止 TLS，frpc 到本地服务之间仍是明文；本机防火墙和局域网必须可信。

## 模式 2：本地已是 HTTPS → TCP 直通

**问题**：本地服务本身有证书和 TLS。

**做法**：用 TCP 隧道直通，不要开自动 HTTPS；让客户端直接验证本地服务的证书。

**反模式**：TCP + 自动 HTTPS 会造成 TLS 套 TLS，Nginx 报 `The plain HTTP request was sent to HTTPS port`。

## 模式 3：Magpie 只给远程客户端开放业务 API

**问题**：需要远程调用 Magpie，但不能让任何人扫到端口就能用。

**做法**：
1. Magpie 设置 `lan: true`，记录 `lanKey` 但绝不外泄。
2. 给远程用途单独创建 gateway key：`access full`、`admin off`、限定 `models`/`accounts`/预算。
3. SakuraFrp 用 TCP 隧道指向 **局域网 IP:3425**（不是 `127.0.0.1`）。
4. 开启自动 HTTPS、绑定 `nyat.app` 子域。
5. 客户端用 `Authorization: Bearer <专用 key>` 调用 `/v1/...`。

**为什么不用回环地址**：frpc 和 Magpie 同机时，`127.0.0.1` 会让 Magpie 把请求当成可信本机请求，可能不校验 gateway key；局域网 IP 才会触发远程 key 校验。

## 模式 4：Windows 无人值守

**问题**：Windows 需要开机自启、无需用户登录。

**做法**：安装启动器时勾选 `安装为系统服务`；用 `SakuraFrpService.exe --install` 注册服务；远程管理用 Remote Management V2，不开放 WebUI。

**代价**：服务模式下的工作目录是 `%PROGRAMDATA%\SakuraFrpService`，证书和日志都在这里，排错不要找错目录。

## 模式 5：Linux/容器用 systemd

**问题**：无桌面环境，需要后台运行和自动重启。

**做法**：`frpc` 放到 `/usr/local/bin`；用 `frpc@.service` 模板，`ExecStart=/usr/local/bin/frpc -f %i`，`WorkingDirectory=/usr/local/etc/natfrp`；`systemctl enable --now frpc@<Token>:<ID>`。

**反模式**：systemd 已启动的隧道，再用 `frpc -f` 手动启动一次，造成重复隧道。

## 模式 6：多隧道、多节点

**问题**：一个 frpc 进程是否能同时跑多条隧道？

**做法**：`frpc -f Token:ID1,ID2` 可以连接同一节点上的多条隧道；跨节点要启动多个 frpc 进程（每个进程只连一个节点）。启动器则是一个隧道一个 frpc。

**注意**：`v0.42.0-sakura-5` 起支持跨节点多隧道；实际部署按官方版本说明确认。

## 模式 7：访问认证用于浏览器，不用于 API

**问题**：API 客户端收到 302 或登录页。

**做法**：关闭 SakuraFrp 访问认证，改用应用层 Bearer key；如果客户端 IP 固定，再加 `whitelist_ip`。若必须保留访问认证，先做浏览器授权，再让客户端复用同一 IP 的授权缓存；frpc 重启后缓存会清空。

## 模式 8：证书错误先分清是谁的证书

**问题**：浏览器报证书错误。

**判断**：
- 是 `nyat.app` 自带证书 → 检查域名是否绑定、自动 HTTPS 是否 `自动`、frpc 是否重启。
- 是自定义域名 → 检查 `<domain>.crt`/`<domain>.key` 是否在工作目录、是否匹配 SAN。
- 是本地服务自己的证书 → 不要开自动 HTTPS，改用 TCP 直通。

## 模式 9：OpenAPI 自动化先查再建

**问题**：脚本批量创建隧道。

**做法**：先 `GET /v4/tunnels` 查重；再 `POST /v4/tunnels` 创建；创建前确认应用类型和节点资格；收到 `important_warning_for_ai` 必须阅读。

**反模式**：不确认用途就批量创建公开游戏隧道；可能触发封号。

## 模式 10：密钥生命周期

**问题**：长期使用的 key 泄露后无法追踪。

**做法**：一个用途一个 key；设置名称、TTL、模型/账户限制和预算；定期 `list` 检查；泄露后 `rotate` 或 `remove`；不要复用 `lanKey` 作为公网客户端 key。
