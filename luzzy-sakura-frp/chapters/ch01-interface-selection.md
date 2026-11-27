# 第 1 章：接口选择——frpc、启动器与 OpenAPI

## Core Idea

SakuraFrp 不是“一个客户端干所有事”的产品，而是三层接口：

- **控制面**：面板网页和 OpenAPI v4，负责账户、隧道、域名、证书和流量。
- **数据面**：`frpc` 进程，负责把公网节点流量转发到本地服务。
- **进程管理面**：Windows/macOS/Linux 启动器，负责安装、开机自启、日志和远程管理。

选型的关键不是“哪个最新”，而是**你现在要改的是控制面、数据面，还是进程管理面**。

## Frameworks Introduced

### 三层接口矩阵

| 接口 | 能做什么 | 不能做什么 | 适合谁 |
| --- | --- | --- | --- |
| `frpc` CLI | 启动隧道、拉取配置、写配置文件、跑多隧道/多节点 | 创建隧道、改域名、管理账户 | Linux 服务器、容器、Agent、CI |
| Windows 启动器 | 安装服务、开机自启、管理隧道、查看日志、Remote V2 | 替代 OpenAPI 做批量账户操作 | Windows 桌面、无人值守 Windows |
| OpenAPI v4 | 创建/编辑/删除隧道、查节点/流量/域名/证书/计算机 | 直接承载业务流量 | 自动化脚本、运维平台、Agent 工具 |

### 数据流
```text
远程客户端
  → https://<subdomain>.nyat.app:<remote-port>
  → SakuraFrp 节点（frps）
  → frpc（用户侧）
  → 本地/局域网服务（如 192.168.x.x:3425）
```
控制面只负责“告诉 frpc 该连哪条隧道”；真正的业务流量不经过面板。

## Key Concepts

- **访问密钥（Token）**：frpc 的登录密码，不是账户密码。
- **隧道 ID**：控制面创建后分配，frpc 用它拉取配置。
- **启动目标**：`-f Token:目标` 中的目标，可以是隧道 ID 或节点 ID。
- **节点**：数据面的公网入口，决定地区、线路和限制。
- **启动器**：本机守护进程，不代表隧道本身；它最终仍会启动 frpc。

## Mental Models

1. **“面板是数据库，frpc 是执行器。”** 在面板改完隧道后，通常要重启 frpc 才生效。
2. **“启动器是保姆，不是协议。”** 启动器帮你装服务、拉配置、看日志；协议仍是 frpc 与节点之间的连接。
3. **“OpenAPI 是遥控器。”** 它适合批量创建/查询，不替代本机 frpc 进程。
4. **“一个 frpc 进程只连一个节点。”** 跨节点要多进程；启动器则一条隧道一个 frpc。

## Anti-patterns

- 以为装了启动器就不用管 frpc：启动器失败时，隧道仍然不通。
- 在 Linux 服务器上装 GUI 启动器只为“方便”：无桌面环境应优先 frpc + systemd。
- 用 OpenAPI 创建隧道后忘记在本机启动 frpc：控制面有记录，数据面没有进程。
- 把启动器 WebUI 当成远程管理方案：官方明确禁止公网暴露。

## Code Examples

判断本机是否已有 frpc：
```bash
command -v frpc && frpc -v
```
查看启动器核心服务：
```powershell
Get-Service SakuraFrpService
& "$env:ProgramFiles\SakuraFrp\SakuraFrpService.exe" --version
```
用 OpenAPI 列出隧道：
```bash
curl -sS https://api.natfrp.com/v4/tunnels \
  -H "Authorization: Bearer $NATFRP_TOKEN"
```
## Reference Tables

| 需求 | 首选 | 原因 |
| --- | --- | --- |
| 一次性临时隧道 | 启动器 GUI | 配置直观，日志可见 |
| Windows 开机自启 | 启动器系统服务 | 不依赖用户登录 |
| Linux 守护进程 | frpc + systemd | 轻量、可脚本化 |
| 批量创建隧道 | OpenAPI v4 | 有结构化返回和鉴权 |
| 远程管理 Windows 启动器 | Remote Management V2 | 端到端加密，不暴露 WebUI |

## Worked Example

目标：在一台 Windows 机器上长期运行 Magpie，并让外部 Agent 调用。

1. 控制面：在面板创建一个 TCP 隧道，记录隧道 ID。
2. 进程管理：安装启动器并勾选“安装为系统服务”。
3. 数据面：启动器启动 frpc，连接该隧道。
4. 远程管理：启用 Remote Management V2，不在路由器上映射 WebUI。
5. 以后改隧道：面板改完后重启对应 frpc；或用 OpenAPI 修改，再重启。

## Key Takeaways

- 先判断你要动的是控制面、数据面还是进程管理面。
- CLI 适合自动化，启动器适合 Windows 托管，OpenAPI 适合控制面自动化。
- 三者可以组合，但不能互相替代。

## Connects To

- 安装与凭据 → [ch02](ch02-install-and-credentials.md)
- frpc 命令 → [ch03](ch03-frpc-cli-and-config.md)
- Windows 启动器 → [ch04](ch04-windows-launcher-and-remote.md)
- OpenAPI → [ch09](ch09-openapi-automation.md)
