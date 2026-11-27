# 第 2 章：凭据、下载与安装

## Core Idea

SakuraFrp 的“访问密钥”是客户端专用密码，不是账户登录密码。安装方式的选择顺序是：**桌面环境用启动器，服务器/容器用 frpc，Windows 无人值守用启动器系统服务**。

## Frameworks Introduced

### 凭据分层

| 凭据 | 用途 | 在哪里 | 泄露后的动作 |
| --- | --- | --- | --- |
| 账户密码 | 登录 `natfrp.com` 面板 | 用户中心 | 改密码、开二次验证 |
| 访问密钥（Token） | frpc/启动器登录节点 | 面板“查看访问密钥” | 立即重置，重启所有客户端 |
| 隧道 ID | 指定要启动的隧道 | 隧道列表 | 不是秘密，但不能配错 |
| Magpie gateway key | 远程调用 Magpie | `magpie gateway-key` | rotate/remove |
| Magpie `lanKey` | 局域网共享 | `settings.json` | 更换并重启 Magpie |

> 访问密钥示例在官方文档中是 `wdnmdtoken6666666`；实际使用时必须替换，绝不要提交到仓库。

## Key Concepts

- **Token 不是账户密码**：重置 Token 不会改账户密码，但会让旧 frpc 全部掉线。
- **架构要匹配**：Windows 的 `x86` 对应 i386，`x64` 对应 amd64，`ARM64` 对应 ARM64。
- **官方构建优先**：SakuraFrp 分发的 frpc 与上游版本有差异，部分上游配置项可能不支持。
- **版本检查**：`frpc -v` 看短版本，`frpc -V` 看完整版本。

## Mental Models

1. **“先装对，再谈配置。”** 架构错、被 SmartScreen 拦截、macOS  quarantine，都会表现成“命令跑不起来”。
2. **“启动器优先于裸 frpc。”** 官方在 Windows/macOS/Linux 都推荐启动器；裸 frpc 用于特殊场景。
3. **“服务模式的工作目录不是用户目录。”** Windows 服务的工作目录是 `%PROGRAMDATA%\SakuraFrpService`。

## Anti-patterns

- 把访问密钥写进 `README`、脚本参数或聊天记录。
- 在 Windows 直接双击一个来路不明的 `frpc.exe`，不核对下载来源。
- 在 macOS 用浏览器下载后直接运行，遇到 quarantine 就以为文件损坏。
- 在 Linux 用 `&` 临时后台运行，机器重启后隧道消失。

## Code Examples

### Linux 安装 frpc
```bash
mkdir -p -m 755 /usr/local/bin
cd /usr/local/bin
curl -Lo frpc '<从面板复制的下载链接>'
chmod 755 frpc
frpc -v
```
### macOS 安装 frpc
```bash
sudo -s
mkdir -p -m 755 /usr/local/bin
cd /usr/local/bin
curl -Lo frpc '<从面板复制的下载链接>'
chmod 755 frpc
frpc -v
```
### Windows 安装启动器

1. 从面板“软件下载”下载 Windows 启动器。
2. 如果 Windows Defender 拦截，按官方 FAQ 的 PowerShell 解除锁定方式处理，不要关闭整个杀毒软件。
3. 安装时勾选 **安装为系统服务**；这样无需用户登录即可自启。
4. 服务路径通常是 `%ProgramFiles%\SakuraFrp\SakuraFrpService.exe`，工作目录是 `%PROGRAMDATA%\SakuraFrpService`。

### Linux 一键安装启动器
```bash
sudo bash -c ". <(curl -sSL https://doc.natfrp.com/launcher.sh)"
```
或者：
```bash
wget -O- https://doc.natfrp.com/launcher.sh | sudo bash
```
安装后服务配置在 `/etc/natfrp/`（Docker 默认工作目录是 `/run`，持久化卷建议 `/etc/natfrp:/run`）。远程管理密钥用：
```bash
./natfrp-service remote-kdf '<你的 E2E 密码>'
```
### Docker

可用镜像：
```text
natfrp/frpc
ghcr.io/natfrp/frpc
registry.cn-hongkong.aliyuncs.com/natfrp/frpc
```
启动时把 `-f Token:ID` 作为容器命令参数；具体端口和挂载按镜像说明配置。启动器 Docker 的 WebUI 端口从 `4101` 改为 `7102`（3.1.3 起）。

## Reference Tables

| 平台 | 推荐方式 | 备注 |
| --- | --- | --- |
| Windows 桌面 | 启动器 GUI | 可安装为服务 |
| Windows 无人值守 | 启动器系统服务 | 不依赖登录 |
| Linux 服务器 | 启动器或 frpc + systemd | 官方推荐启动器 |
| macOS | 启动器 | 裸 frpc 不推荐 |
| Docker | `natfrp/frpc` | 注意工作目录和卷 |
| OpenWrt | 启动器 | 需要 `luci-compat`，约 10–30 MiB 磁盘、30 MiB RAM/隧道 |

## Worked Example

一台 64 位 Windows 小主机，要求开机自启、无显示器：

1. 下载 Windows amd64 启动器。
2. 安装时选择“安装为系统服务”。
3. 在启动器里登录 Token，勾选要启动的隧道。
4. 打开 Remote Management V2，设置 E2E 密码。
5. 重启机器，确认 `Get-Service SakuraFrpService` 为 Running，且日志出现 `远程管理连接成功`。

## Key Takeaways

- 访问密钥是客户端密码，必须可轮换。
- 先确认架构和版本，再排查网络。
- Windows 服务模式与用户模式的工作目录不同。
- 生产环境优先系统服务，不用 `&`。

## Connects To

- 接口选择 → [ch01](ch01-interface-selection.md)
- frpc 命令 → [ch03](ch03-frpc-cli-and-config.md)
- Windows 启动器 → [ch04](ch04-windows-launcher-and-remote.md)
- systemd → [ch03](ch03-frpc-cli-and-config.md)
