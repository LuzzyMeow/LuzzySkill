# 第 3 章：frpc CLI 与配置

## Core Idea

frpc 有两种启动方式：**TUI**（适合新手）和**命令行/配置文件**（适合自动化）。自动化的核心命令只有一个：
```bash
frpc -f <访问密钥>:<隧道ID 1>[,隧道ID 2[,隧道ID 3...]]
```
frpc 会向 SakuraFrp 服务器拉取隧道配置，然后连接对应节点。

## Frameworks Introduced

### 启动方式选择

| 方式 | 触发条件 | 适用场景 |
| --- | --- | --- |
| TUI | 没有 `frpc.ini`，且不带参数运行 | 手工选隧道、首次配置 |
| `-f` 拉取配置 | 带 `-f Token:ID` | 脚本、systemd、Docker |
| 配置文件 | `frpc.ini` 存在，不带参数 | 固定多隧道/复杂配置 |
| `-w` 写配置 | `frpc -f ... -w` | 先拉取再离线修改 |

### 多隧道与多节点

- 同一节点：`frpc -f Token:ID1,ID2` 可以一个进程跑多条隧道。
- 跨节点：一个 frpc 进程只连接一个节点，需要多个进程。
- 启动器：一条隧道一个 frpc 进程。
- 旧版本限制：`v0.42.0-sakura-5` 之前多隧道必须同节点；新版本按官方 FAQ 支持跨节点，但仍是一进程一节点。

## Key Concepts

- **启动目标**：隧道 ID（`114514`）或节点 ID（`n233`）。
- **逗号分隔**：必须半角逗号 `,`，中间不能有空格或其他字符。
- **Windows 文件名**：如果没把 frpc 加到 PATH，命令要写实际文件名，如 `.\frpc_windows_amd64.exe`。
- **环境变量**：`NATFRP_TOKEN` + `NATFRP_TARGET` 可以替代 `-f`，适合容器和 CI。
- **配置模板**：配置文件会按 Go text/template 解析，可用 `{{ .Envs.VAR }}` 引用环境变量。

## Mental Models

1. **“`-f` 是从服务器拉配置，不是把配置写死。”** 改了面板隧道后，重启 frpc 就会重新拉取。
2. **“`-w` 是生成起点，不是生产终点。”** 先生成 `frpc.ini`，再按需加自动 HTTPS、访问认证、IP ACL。
3. **“一个进程一条节点连接。”** 多节点不是多开几条 ID 就行，要拆进程。

## Anti-patterns

- 写 `frpc -f Token:114514, 114515`（逗号后有空格）。
- 在 systemd 里用 `frpc -f`，又在命令行手动启动同一条隧道。
- 把 `frpc.ini` 里的 `token` 提交到 Git。
- 在容器里把配置写在镜像层，重启容器就丢失。

## Code Examples

### 单隧道
```bash
frpc -f "$NATFRP_TOKEN:$TUNNEL_ID"
```
### 多隧道
```bash
frpc -f "$NATFRP_TOKEN:$TUNNEL_ID_1,$TUNNEL_ID_2"
```
### 环境变量
```bash
export NATFRP_TOKEN='...'
export NATFRP_TARGET='12345,67890'
frpc
```
### 生成配置文件
```bash
frpc -f "$NATFRP_TOKEN:$TUNNEL_ID" -w
# 生成 ./frpc.ini，然后按需编辑
```
### systemd 模板
```ini
# /etc/systemd/system/frpc@.service
[Unit]
Description=SakuraFrp Service
After=network.target

[Service]
Type=idle
Restart=on-failure
RestartSec=60s
ExecStart=/usr/local/bin/frpc -f %i
WorkingDirectory=/usr/local/etc/natfrp

[Install]
WantedBy=multi-user.target
```
```bash
sudo systemctl daemon-reload
sudo systemctl enable --now 'frpc@<TOKEN>:<TUNNEL_ID>'
systemctl status 'frpc@<TOKEN>:<TUNNEL_ID>'
journalctl -u 'frpc@<TOKEN>:<TUNNEL_ID>' -f
```
> 绝对不要同时用 systemd 和 `frpc -f` 启动同一条隧道。

## Reference Tables

| 参数/变量 | 作用 |
| --- | --- |
| `-f, --fetch_config` | 从服务器拉取配置并启动 |
| `-w, --write_config` | 拉取后写入 `./frpc.ini` |
| `-n, --no_check_update` | 启动时不检查更新 |
| `-V, --version_full` | 显示完整版本号 |
| `NATFRP_TOKEN` | 访问密钥 |
| `NATFRP_TARGET` | 逗号分隔的隧道 ID 列表 |
| `--log_level` | 覆盖日志等级 |
| `--proxy` | 覆盖节点连接代理（不影响 API 请求） |

## Worked Example

一台 Linux 小主机要跑两条同一节点隧道：
```bash
sudo mkdir -p /usr/local/etc/natfrp
sudo systemctl daemon-reload
sudo systemctl enable --now 'frpc@<TOKEN>:12345,67890'
sudo systemctl status 'frpc@<TOKEN>:12345,67890'
```
如果两条隧道在不同节点，则创建两个 unit 实例：
```bash
sudo systemctl enable --now 'frpc@<TOKEN>:12345'
sudo systemctl enable --now 'frpc@<TOKEN>:67890'
```
## Key Takeaways

- 自动化只用 `-f` 或环境变量，不要依赖 TUI。
- 多隧道用逗号，多节点用多进程。
- `-w` 适合生成配置起点。
- systemd 与手工启动不能并存。

## Connects To

- 安装 → [ch02](ch02-install-and-credentials.md)
- 隧道类型 → [ch05](ch05-tunnels-and-nodes.md)
- 自动 HTTPS/认证 → [ch06](ch06-https-domains-and-certificates.md)、[ch07](ch07-access-auth-and-security.md)
