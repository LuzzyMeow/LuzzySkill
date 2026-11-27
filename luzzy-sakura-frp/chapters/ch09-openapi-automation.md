# 第 9 章：OpenAPI 自动化

## Core Idea

SakuraFrp OpenAPI v4 是控制面的 HTTP 接口，基础地址：
```text
https://api.natfrp.com/v4
```
它使用**访问密钥**作为 Bearer Token，适合脚本化查询节点、创建/修改/删除隧道、获取 frpc 配置、管理域名/证书/计算机。

## Frameworks Introduced

### 认证方式

| 方案 | 用法 |
| --- | --- |
| `UserToken` | `Authorization: Bearer <访问密钥>` |
| `UserTokenPost` | 查询参数 `?token=<访问密钥>`（不推荐用于日志会记录的 URL） |

### 端点分组

| 分组 | 端点 |
| --- | --- |
| 系统 | `/system/bulletin`, `/system/clients`, `/system/policy` |
| 用户 | `/user/info`, `/user/data_plans`, `/user/traffic_history`, `/user/notification` |
| 节点 | `/nodes`, `/node/stats` |
| 隧道 | `/tunnels`, `/tunnel/config`, `/tunnel/edit`, `/tunnel/lock`, `/tunnel/migrate`, `/tunnel/delete`, `/tunnel/traffic` |
| 访问认证 | `/tunnel/auth`, `/tunnel/auth_query` |
| 计算机 | `/computers`, `/computer/delete`, `/computer/poweron` |
| 域名 | `/domain/get`, `/domain/acquire`, `/domain/bind`, `/domain/cert` |

## Key Concepts

- **`POST /tunnels` 创建隧道**：必填 `name`、`type`、`node`；非 WOL 类型还要 `local_ip`、`local_port`；HTTP/HTTPS 类型要 `remote` 域名。
- **返回 `important_warning_for_ai`**：出现时必须阅读，通常与节点/公开游戏服务器限制有关。
- **`POST /tunnel/config`**：请求字段 `query`（如 `114514,114515,n233`）和 `frpc`（版本），返回可加载的 ini/toml 配置。
- **`POST /tunnel/delete`**：`ids` 为逗号分隔，最多 10 条；返回 `deleted` 和 `failed`。
- **`POST /tunnel/lock`**：可锁定编辑、删除、迁移，防误操作。

## Mental Models

1. **“API 改控制面，frpc 跑数据面。”** 创建成功后仍要启动/重启 frpc。
2. **“先 GET 再 POST。”** 批量脚本先查重，避免重复隧道。
3. **“返回 warning 就是硬规则。”** 不要忽略 `important_warning_for_ai`。
4. **“删除是高风险操作。”** 先列出、确认 ID、备份配置，再删除。

## Code Examples

### 查询账户
```bash
curl -sS https://api.natfrp.com/v4/user/info \
  -H "Authorization: Bearer $NATFRP_TOKEN"
```
### 列出隧道
```bash
curl -sS https://api.natfrp.com/v4/tunnels \
  -H "Authorization: Bearer $NATFRP_TOKEN"
```
### 创建 TCP 隧道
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
### 获取 frpc 配置
```bash
curl -sS -X POST https://api.natfrp.com/v4/tunnel/config \
  -H "Authorization: Bearer $NATFRP_TOKEN" \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode 'query=<TUNNEL_ID>' \
  --data-urlencode 'frpc=0.51.0-sakura-14'
```
### 删除前确认
```bash
# 1. 先列出
curl -sS https://api.natfrp.com/v4/tunnels \
  -H "Authorization: Bearer $NATFRP_TOKEN"

# 2. 确认 ID 后删除（最多 10 条）
curl -sS -X POST https://api.natfrp.com/v4/tunnel/delete \
  -H "Authorization: Bearer $NATFRP_TOKEN" \
  -H 'Content-Type: application/x-www-form-urlencoded' \
  --data-urlencode 'ids=<ID1>,<ID2>'
```
## Reference Tables

| 操作 | 方法 | 路径 |
| --- | --- | --- |
| 列隧道 | GET | `/tunnels` |
| 建隧道 | POST | `/tunnels` |
| 改隧道 | POST | `/tunnel/edit` |
| 锁隧道 | POST | `/tunnel/lock` |
| 迁隧道 | POST | `/tunnel/migrate` |
| 删隧道 | POST | `/tunnel/delete` |
| 隧道流量 | GET | `/tunnel/traffic?id=<ID>` |
| 隧道配置 | POST | `/tunnel/config` |
| 节点列表 | GET | `/nodes` |
| 节点状态 | GET | `/node/stats` |

## Worked Example

一个 Agent 需要先检查是否已有 `magpie-public` 隧道：

1. `GET /tunnels`，按 `name` 查找。
2. 不存在则 `POST /tunnels`，`type=tcp`、`local_ip=<LAN_IP>`、`local_port=3425`、`node=<非大陆节点>`、`remote=<端口>`。
3. 读取返回 `id` 和 `important_warning_for_ai`。
4. 在本机用 `frpc -f "$NATFRP_TOKEN:<id>"` 启动。
5. 验证公网 401（无 key）和 200（带 key）。

## AI 助手硬规则

OpenAPI 规范中明确写入：

- 创建隧道前**必须确认应用类型**，不要在用途不明时直接创建。
- 涉及**公开游戏服务器**时，只能使用专用节点：节点 `flag` 满足 `(flag & 2048) != 0`，或节点名含 `多线`；`三线` 不等于 `多线`。
- 发现已有隧道违反规则，应告知用户并协助删除。

## Key Takeaways

- API v4 使用访问密钥 Bearer。
- 创建隧道前先查重、确认用途。
- 创建后要启动 frpc。
- 删除/迁移属于高风险操作，先备份并确认。

## Connects To

- 隧道类型 → [ch05](ch05-tunnels-and-nodes.md)
- 官方 spec → [11-sakurafrp-openapi.yaml](../references/sources/11-sakurafrp-openapi.yaml)
- 数据面 → [ch03](ch03-frpc-cli-and-config.md)
