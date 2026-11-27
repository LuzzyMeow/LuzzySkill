# 实操样例：把 Magpie 安全暴露为公网 API

> 目标：远程 Agent 通过 `https://<subdomain>.nyat.app:<remote-port>/v1` 调用本机 Magpie，且必须携带专用 gateway key。
>
> 本样例不包含真实密钥、真实域名或真实 IP。执行时替换所有 `<...>` 占位符。

## 0. 前置条件

| 条件 | 检查方式 |
| --- | --- |
| SakuraFrp 账户与访问密钥 | 登录 `https://www.natfrp.com/user/`，查看访问密钥 |
| 已安装 frpc 或启动器 | `frpc -v` 或 `Get-Service SakuraFrpService` |
| Magpie 正在运行 | `curl http://127.0.0.1:3425/api/hello` |
| Magpie 已开启局域网共享 | `settings.json` 中 `lan: true` |
| 有一个可用 `nyat.app` 子域 | 面板 `https://www.natfrp.com/tunnel/domain` |
| 一个非大陆节点 | 本地 HTTP over TCP 的限制 |

## 1. 识别 Magpie
```bash
curl -s http://127.0.0.1:3425/api/hello
```
期望：
```json
{"name":"magpie","version":"..."}
```
如果端口不是 `3425`，查看：
```text
%USERPROFILE%\.config\magpie\settings.json
```
只读取 `port` 和 `lan`，不要把整个文件内容贴出来。

## 2. 创建专用 gateway key

先列出已有 key：
```bash
magpie gateway-key list
```
创建一个只用于公网 Agent 的 key：
```bash
magpie gateway-key issue \
  --ttl 30d \
  --name sakura-agent-public \
  --models '<provider>/<model>' \
  --tokens 1000000 \
  --cost 10 \
  --json
```
如果 CLI 返回的是 `id` 和 `key`，把 `key` 存入密码管理器；后续命令用 `id`。

补充限制：
```bash
magpie gateway-key access <id> full
magpie gateway-key admin <id> off
magpie gateway-key models <id> '<provider>/<model>'
```
> `access read-only` 只能读配额/用量，不能调用模型；推理端点必须 `full`。
>
> `admin off` 防止这个 key 访问 `/v1/magpie/admin/`。

可选：给 key 设置账户限制和配额：
```bash
magpie gateway-key accounts <id> '<provider>/<account>'
magpie gateway-key quotas <id> on
```
## 3. 确认局域网访问

Windows 查看 IPv4：
```powershell
Get-NetIPAddress -AddressFamily IPv4 |
  Where-Object { $_.IPAddress -notlike '127.*' -and $_.PrefixOrigin -ne 'WellKnown' } |
  Select-Object IPAddress, InterfaceAlias
```
Linux：
```bash
ip -4 addr show scope global
```
假设得到 `<LAN_IP>`，先验证：
```bash
# 无 key：应 401
curl -i "http://<LAN_IP>:3425/v1/models"

# 带专用 key：应 200
curl -i "http://<LAN_IP>:3425/v1/models" \
  -H "Authorization: Bearer $MAGPIE_PUBLIC_KEY"
```
如果无 key 也 200，说明 Magpie 仍把它当本机请求，检查 `lan` 和访问地址。

## 4. 创建 SakuraFrp 隧道

在面板创建：

| 字段 | 值 |
| --- | --- |
| 隧道名 | `magpie-public` |
| 类型 | `TCP` |
| 节点 | 非大陆节点 |
| 本地 IP | `<LAN_IP>` |
| 本地端口 | `3425` |
| 远程端口 | `<REMOTE_PORT>`（面板分配） |
| 自动 HTTPS | `自动` |
| 域名 | `<SUBDOMAIN>.nyat.app` |

如果用 OpenAPI：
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
记录返回的 `id`；如果返回 `important_warning_for_ai`，先阅读。

## 5. 启动 frpc
```bash
frpc -f "$NATFRP_TOKEN:$TUNNEL_ID"
```
Windows：
```powershell
.\frpc_windows_amd64.exe -f "$env:NATFRP_TOKEN:$env:TUNNEL_ID"
```
如果使用启动器，在 GUI 中勾选该隧道并启动即可。不要同时手动运行同一条隧道。

## 6. 验证矩阵

| 测试 | 命令 | 期望 |
| --- | --- | --- |
| 本机回环 | `curl -i http://127.0.0.1:3425/v1/models` | 200 |
| 局域网无 key | `curl -i http://<LAN_IP>:3425/v1/models` | 401 |
| 局域网带 key | `curl -i http://<LAN_IP>:3425/v1/models -H "Authorization: Bearer $MAGPIE_PUBLIC_KEY"` | 200 |
| 公网无 key | `curl -i https://<SUBDOMAIN>.nyat.app:<REMOTE_PORT>/v1/models` | 401 |
| 公网带 key | `curl -fsS https://<SUBDOMAIN>.nyat.app:<REMOTE_PORT>/v1/models -H "Authorization: Bearer $MAGPIE_PUBLIC_KEY"` | 200 |
| 聊天 | 见下方 | 200，返回 JSON |

聊天：
```bash
curl -fsS "https://<SUBDOMAIN>.nyat.app:<REMOTE_PORT>/v1/chat/completions" \
  -H "Authorization: Bearer $MAGPIE_PUBLIC_KEY" \
  -H 'Content-Type: application/json' \
  -d '{
    "model": "<provider>/<model>",
    "messages": [{"role":"user","content":"ping"}],
    "max_tokens": 16
  }'
```
## 7. 远程 Agent 配置

OpenAI 兼容客户端：
```text
Base URL: https://<SUBDOMAIN>.nyat.app:<REMOTE_PORT>/v1
API Key:  <MAGPIE_PUBLIC_KEY>
Model:    <provider>/<model>
```
Anthropic 兼容客户端：
```text
Base URL: https://<SUBDOMAIN>.nyat.app:<REMOTE_PORT>
```
（Anthropic/Gemini 使用根地址，不是 `/v1`。）

## 8. 安全清单

- [ ] 隧道目标是 `<LAN_IP>:3425`，不是 `127.0.0.1:3425`。
- [ ] Magpie `lan: true`。
- [ ] 专用 key 设置了 `access full` 和 `admin off`。
- [ ] key 有 TTL、模型限制、预算/配额。
- [ ] 没有把 `lanKey` 或 SakuraFrp Token 写进客户端配置。
- [ ] 启动器 WebUI 没有公网端口映射。
- [ ] 公网无 key 请求返回 401，而不是 200。
- [ ] 日志不记录 `Authorization` 头。

## 9. 回滚

1. 停止 frpc 或删除隧道。
2. `magpie gateway-key remove <id>` 撤销专用 key。
3. 如果 key 泄露，先 `rotate` 再删除。
4. 关闭 Magpie 的 `lan`（如果不再需要局域网共享）。
5. 删除 `nyat.app` 子域绑定（如不再使用）。

## 10. 本样例的 NOT_RUN 声明

本文件是配置指南，不表示已在你的网络实际执行过以下动作：

- 未创建真实 SakuraFrp 隧道；
- 未修改路由器/防火墙；
- 未验证你的 `nyat.app` 证书链；
- 未实际调用你的 Magpie key。

在目标机器上执行后，把每一步的实际输出记录下来。
